import { useEffect, useMemo, useRef, useState } from "react";
import { resolveTaskboardUrl } from "../api";
import { useTaskboardI18n } from "../i18n";
import "./SkillCatalog.css";

type SkillBackend = "desktop" | "worker-20x";
type SkillScope = "project" | "all";

interface CatalogSkill {
  id: string;
  name: string;
  description: string;
  path: string;
  scope: string;
  enabled: boolean;
  verification: "unknown";
}

interface SkillCatalogResponse {
  backend: SkillBackend;
  scope: SkillScope;
  availability: "available" | "unavailable";
  reason?: string;
  skills: CatalogSkill[];
  updatedAt: string;
}

interface SkillCatalogProps {
  projectId: string;
}

const BACKENDS: Array<{ id: SkillBackend; zh: string; en: string }> = [
  { id: "desktop", zh: "桌面环境", en: "Desktop" },
  { id: "worker-20x", zh: "20X Worker", en: "20X Worker" },
];

// Browsing categories only; never used for execution or capability routing.
const CATEGORIES = [
  { id: "insight", zh: "市场与研究", en: "Market & research", mark: "◎", hint: ["市场机会、竞品与专题研究", "Opportunities, competitors, and research"], names: /(?:adclaw-(?:aggclaw|sensortower|gameplay-analysis)|^(?:deep-research|research|defuddle))/i },
  { id: "data", zh: "数据与分析", en: "Data & analytics", mark: "▥", hint: ["数据查询、指标归因与表格处理", "Queries, metrics, and spreadsheets"], names: /(?:adclaw-(?:query-|funplus-data|mcp-gateway|metric-|campaign-)|datalens|spreadsheets|excel-live)/i },
  { id: "creative", zh: "素材与创意", en: "Creative & media", mark: "◇", hint: ["素材理解、制作与创意迭代", "Material understanding, production, and iteration"], names: /(?:adclaw-material-|^ignis|^imagegen$|^sora$|^appgrowing-material)/i },
  { id: "design", zh: "设计与文档", en: "Design & documents", mark: "▧", hint: ["设计、演示、文档与知识整理", "Designs, presentations, and knowledge"], names: /(?:figma|canva|documents|presentations|^pdf(?::|$)|^visualize|^obsidian|^json-canvas$)/i },
  { id: "development", zh: "开发与部署", en: "Development", mark: "⌘", hint: ["代码实现、检查与部署工具", "Implementation, checks, and deployment"], names: /^(?:agents-sdk|cloudflare|code-review|codebase-design|diagnosing-bugs|domain-modeling|durable-objects|git-guardrails|migrate-to-|nextjs-|ponytail-review|prototype|resolving-|sandbox-|scaffold-|setup-pre-commit|sites:|tdd$|turnstile-|web-perf|workers-|wrangler)/i },
  { id: "workflow", zh: "工作流与协作", en: "Workflow & collaboration", mark: "⇄", hint: ["任务编排、Skill 管理与协作", "Task orchestration, skills, and collaboration"], names: /^(?:personal-material-learning-loop|manage-taskboard|adclaw-game-basic-info|skill-|plugin-|openai-docs|writing-for-agents|template-creator|chronicle|ds-vision-skill|wizard)/i },
  { id: "other", zh: "其他工具", en: "Other tools", mark: "＋", hint: ["通用工具与尚未归类的能力", "General tools and uncategorized skills"], names: /.*/ },
] as const;
const categoryFor = (skill: CatalogSkill) => CATEGORIES.find((category) => category.names.test(skill.name))!;

export function SkillCatalog({ projectId }: SkillCatalogProps) {
  const { text } = useTaskboardI18n();
  const [backend, setBackend] = useState<SkillBackend>("desktop");
  const [scope, setScope] = useState<SkillScope>("project");
  const [catalog, setCatalog] = useState<SkillCatalogResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [search, setSearch] = useState("");
  const [refreshRequest, setRefreshRequest] = useState(0);
  const [category, setCategory] = useState("all");
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const dialogRef = useRef<HTMLDialogElement>(null);
  const selectedSkill = catalog?.skills.find((skill) => skill.id === selectedId);

  useEffect(() => {
    if (selectedSkill && !dialogRef.current?.open) dialogRef.current?.showModal();
  }, [selectedSkill]);

  useEffect(() => {
    const controller = new AbortController();
    setLoading(true);
    setError(null);
    setCatalog(null);
    setSelectedId(null);

    const params = new URLSearchParams({ backend, scope });
    fetch(resolveTaskboardUrl(`/api/projects/${encodeURIComponent(projectId)}/skill-catalog?${params}`), {
      signal: controller.signal,
    })
      .then(async (response) => {
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        return response.json() as Promise<SkillCatalogResponse>;
      })
      .then((data) => {
        if (!controller.signal.aborted) setCatalog(data);
      })
      .catch((requestError: unknown) => {
        if (controller.signal.aborted) return;
        setError(requestError instanceof Error ? requestError.message : String(requestError));
      })
      .finally(() => {
        if (!controller.signal.aborted) setLoading(false);
      });

    return () => controller.abort();
  }, [backend, projectId, refreshRequest, scope]);

  const visibleSkills = useMemo(() => {
    const query = search.trim().toLocaleLowerCase();
    if (!query) return catalog?.skills ?? [];
    return (catalog?.skills ?? []).filter((skill) => (
      [skill.name, skill.id, skill.description, skill.path].some((value) => value.toLocaleLowerCase().includes(query))
    ));
  }, [catalog?.skills, search]);

  const groups = CATEGORIES.map((type) => ({
    ...type, skills: visibleSkills.filter((skill) => categoryFor(skill).id === type.id),
  })).filter((type) => type.skills.length > 0);
  const shownGroups = groups.filter((type) => category === "all" || category === type.id);

  return (
    <section className="skill-catalog" aria-label={text("技能目录", "Skill catalog")}>
      <header className="skill-catalog-heading">
        <div><p className="skill-catalog-eyebrow">SKILL LIBRARY</p><h2>{text("找到需要的能力", "Find the right skill")}</h2></div>
        <span className="skill-catalog-readonly">{text("只读目录", "Read-only catalog")}</span>
      </header>
      <div className="skill-catalog-controls">
        <div className="skill-catalog-group" role="group" aria-label={text("执行环境", "Execution environment")}>
          {BACKENDS.map((option) => (
            <button
              key={option.id}
              type="button"
              className={`skill-catalog-toggle${backend === option.id ? " active" : ""}`}
              aria-pressed={backend === option.id}
              onClick={() => setBackend(option.id)}
            >
              {text(option.zh, option.en)}
            </button>
          ))}
        </div>
        <div className="skill-catalog-group" role="group" aria-label={text("目录范围", "Catalog scope")}>
          <button type="button" className={`skill-catalog-toggle${scope === "project" ? " active" : ""}`} aria-pressed={scope === "project"} onClick={() => setScope("project")}>
            {text("当前项目", "This project")}
          </button>
          <button type="button" className={`skill-catalog-toggle${scope === "all" ? " active" : ""}`} aria-pressed={scope === "all"} onClick={() => setScope("all")}>
            {text("所有已登记项目", "All registered projects")}
          </button>
        </div>
        <input
          className="skill-catalog-search"
          type="search"
          value={search}
          onChange={(event) => setSearch(event.target.value)}
          placeholder={text("搜索技能、描述或路径", "Search skills, descriptions, or paths")}
          aria-label={text("搜索技能", "Search skills")}
        />
        <button
          type="button"
          className="button secondary skill-catalog-refresh"
          onClick={() => setRefreshRequest((current) => current + 1)}
          disabled={loading}
        >
          {text("刷新", "Refresh")}
        </button>
      </div>

      {loading ? <p className="skill-catalog-state">{text("正在加载技能目录…", "Loading skill catalog…")}</p>
        : error ? <p className="skill-catalog-state error" role="alert">{text("无法加载技能目录：", "Unable to load skill catalog: ")}{error}</p>
          : catalog?.availability === "unavailable" ? <p className="skill-catalog-state unavailable" role="status">
            {text("此执行环境不可用", "This execution environment is unavailable")}{catalog.reason ? `：${catalog.reason}` : ""}
          </p>
            : <>
              <nav className="skill-catalog-categories" aria-label={text("技能类型", "Skill types")}>
                <button type="button" className={category === "all" ? "active" : ""} aria-pressed={category === "all"} onClick={() => setCategory("all")}>
                  {text("全部", "All")} <span>{visibleSkills.length}</span>
                </button>
                {groups.map((type) => <button key={type.id} type="button" className={category === type.id ? "active" : ""} aria-pressed={category === type.id} onClick={() => setCategory(type.id)}>
                  {text(type.zh, type.en)} <span>{type.skills.length}</span>
                </button>)}
              </nav>
              <p className="skill-catalog-summary" role="status">
                {text(`显示 ${shownGroups.reduce((count, type) => count + type.skills.length, 0)} / ${catalog?.skills.length ?? 0} 个技能`, `Showing ${shownGroups.reduce((count, type) => count + type.skills.length, 0)} / ${catalog?.skills.length ?? 0} skills`)}
                <span>{text("点击卡片查看详情", "Select a card for details")}</span>
              </p>
              {shownGroups.length === 0 ? <div className="skill-catalog-empty">
                <p>{text("没有匹配的技能。", "No matching skills.")}</p>
                <button type="button" className="button secondary" onClick={() => { setSearch(""); setCategory("all"); }}>{text("清除筛选", "Clear filters")}</button>
              </div> : shownGroups.map((type) => <section key={type.id} className={`skill-type-section skill-type-${type.id}`} aria-label={text(type.zh, type.en)}>
                <header className="skill-type-heading"><span className="skill-type-symbol" aria-hidden="true">{type.mark}</span><div><h3>{text(type.zh, type.en)} <span>{type.skills.length}</span></h3><p>{text(type.hint[0], type.hint[1])}</p></div></header>
                <ul className="skill-catalog-list">
                  {type.skills.map((skill) => <li key={skill.id}>
                    <button type="button" className="skill-catalog-card" aria-label={text(`查看 ${skill.name} 详情`, `View ${skill.name} details`)} aria-haspopup="dialog" onClick={() => setSelectedId(skill.id)}>
                      <span className="skill-card-top"><span className="skill-card-icon" aria-hidden="true">{type.mark}</span><span className="skill-card-origin">{skill.scope}</span>{!skill.enabled && <span className="skill-catalog-badge">{text("未启用", "Disabled")}</span>}</span>
                      <span className="skill-catalog-name">{skill.name}</span>
                      <span className="skill-catalog-description">{skill.description || text("未提供描述。", "No description provided.")}</span>
                      <span className="skill-card-footer">{text("查看详情", "View details")}<span aria-hidden="true">↗</span></span>
                    </button>
                  </li>)}
                </ul>
              </section>)}
              <footer className="skill-catalog-note">
                <span>{text("按用途归类，仅用于浏览，不改变技能调度。", "Categories are for browsing only, not execution routing.")}</span>
                {catalog?.updatedAt && <span>{text("更新于 ", "Updated ")}{new Date(catalog.updatedAt).toLocaleString()}</span>}
              </footer>
            </>}
      {selectedSkill && <dialog ref={dialogRef} className={`skill-detail-dialog skill-type-${categoryFor(selectedSkill).id}`} aria-labelledby="skill-detail-title" onClose={() => setSelectedId(null)} onClick={(event) => { if (event.target === event.currentTarget) dialogRef.current?.close(); }}>
        <div className="skill-detail-shell">
          <header className="skill-detail-heading"><span className="skill-detail-category">{text(categoryFor(selectedSkill).zh, categoryFor(selectedSkill).en)}</span><button type="button" className="skill-detail-close" aria-label={text("关闭详情", "Close details")} onClick={() => dialogRef.current?.close()}>×</button></header>
          <span className="skill-card-icon skill-detail-icon" aria-hidden="true">{categoryFor(selectedSkill).mark}</span>
          <h2 id="skill-detail-title">{selectedSkill.name}</h2>
          <p className="skill-detail-description">{selectedSkill.description || text("未提供描述。", "No description provided.")}</p>
          <dl className="skill-detail-metadata">
            <div><dt>{text("执行环境", "Execution environment")}</dt><dd>{text(BACKENDS.find((item) => item.id === backend)!.zh, BACKENDS.find((item) => item.id === backend)!.en)}</dd></div>
            <div><dt>{text("启用状态", "Enabled status")}</dt><dd>{selectedSkill.enabled ? text("已启用（目录标记）", "Enabled in catalog") : text("未启用", "Disabled")}</dd></div>
            <div><dt>{text("目录范围", "Catalog scope")}</dt><dd>{selectedSkill.scope}</dd></div>
            <div><dt>{text("来源路径", "Source path")}</dt><dd>{selectedSkill.path}</dd></div>
            <div><dt>{text("技能标识", "Skill ID")}</dt><dd>{selectedSkill.id}</dd></div>
            <div><dt>{text("端到端验证", "End-to-end verification")}</dt><dd>{text("尚无端到端验证记录", "No end-to-end verification record")}</dd></div>
          </dl>
          <p className="skill-detail-note">{text("目录仅展示已发现的元数据；未触发技能执行。", "The catalog shows discovered metadata only; no skill has been executed.")}</p>
        </div>
      </dialog>}
    </section>
  );
}
