# 三画幅原生导出

在本机的定稿工程上执行。先预演，检查每个画幅使用的相机、序列、分辨率和本机输出路径。

~~~text
ue-mat render sizes --project-dir <工程目录> --output-root <本机归档目录> --dry-run
ue-mat render sizes --project-dir <工程目录> --manifest <本机清单文件> --size 9x16=720x1280 --dry-run
~~~

`--project-dir` 可直接指向一个 .uproject。目录内有多个工程时必须指定文件。`--output-root`（别名 `--out-dir`）默认读 `output_root`。`--ue-editor` 默认读 `ue_editor_path`，正式执行时要指向与工程匹配的 UnrealEditor-Cmd 可执行文件。`--size` 可按画幅分别传，宽高比必须匹配，默认竖版 1080×1920、横版 1920×1080、方版 1080×1080。

## 工程约定

定稿关卡应已放好三个相机，分别在 World Outliner 的 `70_CAM` 文件夹下，Actor Label 唯一。每个画幅对应一条已保存的 Level Sequence。相机应直接绑定到主 Camera Cuts 轨道，用已放置的关卡相机完整覆盖播放范围。三条序列保持相同的起止帧和帧率。请使用可在编辑器打开时加载到的相机。当前不支持只在子序列中切换相机、动态生成相机或混合重叠的切点。

把清单保存在工程旁的 `ue_mat_cameras.json`，也可以通过 `--manifest` 传入工程外的文件。使用项目 Content 下的 UE 包名，省略扩展名与对象名。

~~~json
{
  "map": "/Game/Maps/Final",
  "cameras": {
    "70_CAM/CAM_9x16": "/Game/Sequences/Final_9x16",
    "70_CAM/CAM_16x9": "/Game/Sequences/Final_16x9",
    "70_CAM/CAM_1x1": "/Game/Sequences/Final_1x1"
  }
}
~~~

预演检查 .uproject、清单中的相机名、.umap 与 .uasset 文件是否存在且非空、分辨率和本机路径。预演不会解析二进制关卡、启动编辑器、保存工程或生成文件，不能证明关卡里有这些相机。清单缺项时会列出具体相机。没有配置编辑器时仅预览命令。

## 正式执行和验收

确认后去掉 `--dry-run`。本机 Python 只使用标准库。UE 端使用编辑器内置的 PythonScriptPlugin、SequencerScripting 与 MovieRenderPipeline。CLI 启动一个新编辑器进程，用 `-ExecutePythonScript` 运行随附脚本。它重新核对实际关卡、相机、绑定对象和时间范围，全部通过后向独立的 Movie Render Queue 提交三项原生渲染。脚本不创建相机、不调整镜头、不保存关卡或序列。编辑器正常运行仍可能产生本地缓存和日志。

归档目录为 `<output_root>/<工程名>/render_sizes/<本机时间戳>/`，其中包含以下文件。

- `plan.json` 记录计划，`mrq_result.json` 记录 UE 成功状态和实际相机绑定，或失败原因。
- `9x16/`、`16x9/`、`1x1/` 分别保存对应相机的原始 PNG 序列，文件名如 `CAM_9x16.0001.png`。本命令不裁切、不合成音轨、不编码视频。

退出码 0 表示预演通过，或正式渲染的进程和回执均成功，且各画幅的 PNG 数量和文件头尺寸符合计划。退出码 1 表示渲染、回执或输出核查失败。退出码 2 表示输入或环境不合格。正式导出后仍要看片确认构图、画质和内容。

## 编码最终视频后的检查

PNG 序列编码并加完声音、字幕等后期内容后，三个尺寸的最终视频每个都不得超过 **100,000,000 字节（100 MB）**。取号和交付前运行 `ue-mat qc size <9x16成片> <16x9成片> <1x1成片>`。超限时按报错建议压缩，再重新检查。

三尺寸出完后，把对应工程按现有 NAS 工程文件命名规则存入本机 `local.config.json` 配置的 `nas_writable_archive_root`，严禁写入 `nas_readonly_source`。校验归档完整后才能删除本地临时文件，见[终版收尾清单](SKILL.md#终版收尾清单)。之后按[上传三尺寸成片到 NAS 投放目录](SKILL.md#上传三尺寸成片到-nas-投放目录)，由制作人确认目标目录后执行 `ue-mat deliver upload`。选择路径时制作人也可以选择「不上传」，此时不复制到 NAS，保留本地最终成片，可选用 `ue-mat deliver skip` 记录，并直接写制作档案和使用记录。

## 正式文件名

最终成片已用 `ue-mat pool assign` 从正式号池取号后，可加 `--from-pool --asset-id <内部编号>`，导出结束（或预演结束）时列出这条素材已分配的正式编号和 KOA 正式文件名。没有已分配编号时会提示先取号，不会自动占号。旧任务如用 `pool assign --ledger` 指定了台账，请给 `render sizes --from-pool` 传相同的 `--ledger` 路径。
