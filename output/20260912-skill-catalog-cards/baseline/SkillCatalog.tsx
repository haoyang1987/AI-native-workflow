import { useEffect, useMemo, useState } from "react";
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

export function SkillCatalog({ projectId }: SkillCatalogProps) {
  const { text } = useTaskboardI18n();
  const [backend, setBackend] = useState<SkillBackend>("desktop");
  const [scope, setScope] = useState<SkillScope>("project");
  const [catalog, setCatalog] = useState<SkillCatalogResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [search, setSearch] = useState("");
  const [refreshRequest, setRefreshRequest] = useState(0);

  useEffect(() => {
    const controller = new AbortController();
    setLoading(true);
    setError(null);
    setCatalog(null);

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

  return (
    <section className="skill-catalog" aria-label={text("技能目录", "Skill catalog")}>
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

      <p className="skill-catalog-note">
        {text("目录仅展示已发现的元数据；未触发技能执行。", "The catalog shows discovered metadata only; no skill has been executed.")}
      </p>

      {loading ? <p className="skill-catalog-state">{text("正在加载技能目录…", "Loading skill catalog…")}</p>
        : error ? <p className="skill-catalog-state error" role="alert">{text("无法加载技能目录：", "Unable to load skill catalog: ")}{error}</p>
          : catalog?.availability === "unavailable" ? <p className="skill-catalog-state unavailable" role="status">
            {text("此执行环境不可用", "This execution environment is unavailable")}{catalog.reason ? `：${catalog.reason}` : ""}
          </p>
            : <>
              <p className="skill-catalog-summary">
                {text(`已发现 ${catalog?.skills.length ?? 0} 个技能。`, `${catalog?.skills.length ?? 0} skills discovered.`)}
                {catalog?.updatedAt ? ` ${text("目录更新时间：", "Catalog updated: ")}${new Date(catalog.updatedAt).toLocaleString()}` : ""}
              </p>
              {visibleSkills.length === 0 ? <p className="skill-catalog-state">{text("没有匹配的技能。", "No matching skills.")}</p>
                : <ul className="skill-catalog-list">
                  {visibleSkills.map((skill) => (
                    <li key={skill.id} className="skill-catalog-item">
                      <details>
                        <summary>
                          <span className="skill-catalog-name">{skill.name}</span>
                          <span className="skill-catalog-description">{skill.description || text("未提供描述。", "No description provided.")}</span>
                          {!skill.enabled && <span className="skill-catalog-badge">{text("未启用", "Disabled")}</span>}
                        </summary>
                        <p>{skill.description || text("未提供描述。", "No description provided.")}</p>
                        <dl>
                          <div><dt>{text("技能标识", "Skill ID")}</dt><dd>{skill.id}</dd></div>
                          <div><dt>{text("来源路径", "Source path")}</dt><dd>{skill.path}</dd></div>
                          <div><dt>{text("目录范围", "Catalog scope")}</dt><dd>{skill.scope}</dd></div>
                          <div><dt>{text("端到端验证", "End-to-end verification")}</dt><dd>{text("尚无端到端验证记录", "No end-to-end verification record")}</dd></div>
                        </dl>
                      </details>
                    </li>
                  ))}
                </ul>}
            </>}
    </section>
  );
}
