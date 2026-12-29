# 单集台账与关卡

在 `ai-film-studio` 技能目录运行下列命令。复制[最小台账](example-manifest.json)或[三镜示例](rain-noodles.json)到自己的项目再填，保留原始快照。两个示例都处于 G3 草拟阶段。

```sh
python3 scripts/check_manifest.py references/example-manifest.json
python3 scripts/check_manifest.py references/rain-noodles.json
```

**退出码 0 仅表示结构一致。** 若输出 `BLOCKED`，按缺陷号与镜号返工，禁止放行。退出码 1 表示字段或关卡冲突，2 表示用法、读取或 JSON 解析错误。校验器只读取台账，不打开证据链接，不判断实拍质量，也不会授权扣费或发布。

## 字段约定

每集一份 UTF-8 JSON 对象，可带 BOM。禁止重复键与非有限数值。ID、版本和证据用非空字符串。ID 在各自列表内唯一。可附加 [工作室模板](project-templates.md)中的创作、授权和技术字段。

| 字段 | 规则 |
| --- | --- |
| `project_id`、`episode_id` | 项目与单集标识。单支短片也给一个集号，如 `E01`。 |
| `fps`、`target_frames` | 帧率用正整数或精确比值字符串，如 `24`、`"24000/1001"`，不接受浮点近似。总帧数为正整数。 |
| `width`、`height`、`audio_required` | 可选。宽高按像素填写正整数，须成对提供。是否要求音轨用布尔值。 |
| `captions[]` | 可省略或暂留 `[]`。每条写整数 `start_frame`、`end_frame` 和非空 `text`。入点含、出点不含，时长大于 0 且位于全片内。按入点从早到晚排，可同起或重叠。多行之间不要插空行，禁用 NUL 字符。 |
| `stage`、`approval_evidence` | 当前工作关卡 G0 至 G8。审批对象以关卡为键，值填写可追溯到版本、批准人和日期的记录引用。草拟时可留 `{}`。 |
| `assets[]` | 每项有 `id`、`version` 和布尔值 `approved`。同一资产在本快照只保留当前版本。 |
| `shots[]` | 至少一镜。每镜含 `id`、`version`、`start_frame`、`end_frame`、`asset_ids`、`status`。从 0 帧起按顺序列出，入点含、出点不含，连续覆盖至 `target_frames`。 |
| `shots[].asset_ids`、`asset_versions` | 至少引用一个已登记资产，不重复。可选版本表须完整对应所有引用，与当前资产版本一致。 |
| `shots[].status` | `draft`、`ready`、`unverified`、`blocked` 或 `approved`。已批准镜头必须提供 `evidence`，且全部引用资产已冻结。 |
| `issues[]` | 无缺陷用 `[]`。每项有 `id`、已知的 `shot_id`、`severity`（P0、P1、P2）、`status`（open、closed）。关闭时附 `retest_evidence`。 |

未核实的证据不要填入审批记录，留在工作备注中。已批准镜头建议保存 `asset_versions`，例如 `{"C01":"v1","S01":"v1"}`。若 C01 改为 v2，先保留旧台账，再撤销受影响镜头及后续关卡的批准，核对相邻切点，重新建立版本引用并复检。省略版本表时无法自动检测旧版引用。

## 当前工作与放行

`stage` 写现在正在做的事。只有取得批准后才写相应 `approval_evidence`，从 G0 开始连续登记，不能提前登记未来关卡。开始 G4 及以后工作必须有全部前序关卡记录。

| 工作阶段 | 结构检查 |
| --- | --- |
| G0–G3 立项到分镜 | 可以先草拟镜头。登记 G2 批准时须冻结全部资产。尚无镜头时先用立项模板。 |
| G4 小样 | 需要 G0–G3 记录，允许小样返工。 |
| G5 批量 | 需要 G0–G4 记录，允许逐镜制作。签署 G5 时必须全镜批准。 |
| G6 后期、G7 总验收 | 分别需要 G0–G5、G0–G6 记录。全镜已批，当前新发现阻断缺陷的镜头按下文暂退。 |
| G8 宣发 | 需要 G0–G7 记录、全镜已批且无开放 P0/P1。实际发布须另有许可。 |

任意阶段有开放 P0/P1 时，受影响的镜头不能保持 `approved`，当前关卡不得签署。G5–G7 新发现的开放 P0/P1 须填写 `detected_stage`，值为当前关卡。G6、G7 暂退镜头须改为 `blocked`。旧问题回到原环节处理，不能把发现阶段改成新关卡来跳过复检。P2 按[验收规则](quality-gates.md)记录取舍。

例如在 G7 总验收发现第二镜道具悬空，保留 G0–G6 历史记录，将第二镜改为 `blocked`，新增以下缺陷，暂不填 G7 批准记录。

```json
{
  "id": "Q01",
  "shot_id": "E01-S002",
  "severity": "P1",
  "status": "open",
  "detected_stage": "G7",
  "observed": "第 126 帧碗底离开桌面",
  "owner": "film-continuity"
}
```

修复后复查该镜、前后切点与导出文件。确认后将问题改为 `closed` 并补 `retest_evidence`，更新镜头版本与审批证据。若返工改变了先前批准的基线，新建台账快照并回到受影响的最早关卡复审。
