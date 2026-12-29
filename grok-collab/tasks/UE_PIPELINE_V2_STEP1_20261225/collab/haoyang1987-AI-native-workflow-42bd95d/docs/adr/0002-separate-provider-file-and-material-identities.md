---
status: accepted
---

# 分离提供方文件、企业文件与素材编号

生成服务返回的文件句柄只记录为 `provider_file_ref`，企业稳定文件另用 `file_id + checksum`，正式编号再区分作品容器 `material_number` 和可投放变体 `material_id`。这一模型增加了映射步骤，但避免把短期提供方 ID、文件名或作品编号误当跨系统主键，并保留从 Concept、生成、文件到投放结果的完整溯源。
