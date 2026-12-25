# Sozai Agent Intake

> 先填身份、范围、证据和门禁，再填制作执行单。制作执行单的结构已对齐只读参考表《K2_12519 弹幕突围》；示例中的兵种、画风和玩法内容不是跨项目默认值。

## 身份

- `task_ref`:
- `creative_spec_ref`（复用已冻概念、分镜、输入与反馈）:
- `project_key`: `K1 | K2`
- `sozai_project`: `KOA1 | KOA2`
- `github_branch`:
- `run_id`:
- `business_scope`:
- `source_of_truth`:

## 本轮目标

- `business_goal`:
- `audience`:
- `channel_role`:
- `creative_mode`: `social-trend | competitor-fusion`
- `desired_output`: `sources-only | plan-first | final-video`
- `success_criteria`:
- `stop_conditions`:

## 创意约束

| 维度 | 标签 | 权重 | 成熟可抄 / 拓荒跨界学 / 纯空白独占 | 证据引用 |
|---|---|---:|---|---|
| 画风 |  |  |  |  |
| 题材 |  |  |  |  |
| 战斗 |  |  |  |  |
| 玩法 |  |  |  |  |

- `weight_check`: 四维权重合计 `100% | 不适用（说明原因）`
- `mature_base`:
- `exploratory_or_unique_hook`:
- `must_keep`:
- `must_not_use`:
- `rights_and_brand_status`:
- `reference_asset_ids`:

## 给 Sozai 的制作执行单

### 方向与资产板

- `creative_direction`:
- `core_effect_or_mechanic`:
- `art_style_and_world`:
- `target_duration_seconds`:
- `product_truth_ref`: 可核验的玩法、角色、数值或资产来源；不能确认时标记 `待验证`
- `art_asset_guide_ref`:
- `reference_material_refs`: 使用稳定素材 ID、文件引用或来源链接；临时签名 URL 不入库
- `ending_or_cta`:

| 角色 / 资产槽位 | 视觉与功能要求 | 必须保持的产品事实 | 参考资产 ID / 来源 |
|---|---|---|---|
| 主角 / 操作单位 |  |  |  |
| 友方 / 成长单位 |  |  |  |
| 敌方 / 特殊单位 |  |  |  |
| Boss / 终局对象 |  |  |  |
| 场景 / 核心物料 |  |  |  |

槽位按项目增删；不得把参考表中的“主角小兵、高级兵、骷髅兵、BOSS”直接复制成其他项目设定。

### 分镜脚本

| 镜号 | 时间段 | 描述 | 要点 | 参考图 / 视频 ID |
|---:|---|---|---|---|
| 1 | `0-__s` |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |

- 每镜必须写清可执行动作、画面变化和必要反馈；不能只写抽象氛围词。
- 时间段应连续并与 `target_duration_seconds` 对齐；空镜、转场、失败/胜利和 CTA 也单独占镜。
- 参考图只证明视觉或动作参考，不证明方向有效、素材表现或产品内真实存在。

## 人工门禁

按本轮具体授权填写，未覆盖的动作不执行。

- `authorization_ref` / `authorized_object` / `currency` / `cost_limit`:

- [ ] 已确认创建 Sozai Agent
- [ ] 已确认上传或引用具体素材
- [ ] 已确认从方案推进成片
- [ ] 已确认编辑当前方案或成片
- [ ] 已确认提交反馈
- [ ] 已确认创意基因版本升级
- [ ] 已确认后续推送、投放、发布或产生费用的操作

## 提供方回执

- `agent_or_campaign_id`:
- `agent_url`:
- `search_task_ids`:
- `source_refs`:
- `plan_ids`:
- `delivery_ids`:
- `edit_task_ids`:
- `creative_gene_version_before`:
- `creative_gene_proposal_id`:
- `creative_gene_version_after`:

## 工作流映射

- `direction_id`:
- `concept_id`:
- `asset_ids`:
- `provider_file_refs`:
- `material_number`:
- `material_ids`:
- `human_qc`:
- `test_result_ref`:
- `personal_feedback_ref`:

## 验收结论

- `verified_facts`:
- `inferences`:
- `hypotheses`:
- `subjective_feedback`:
- `remaining_risks`:
- `next_action`:
