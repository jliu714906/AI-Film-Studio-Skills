# 可选工具

用对话写分镜、给修改意见或查资料，无需运行脚本。下面从已装技能的**项目根目录**或发行包根目录举例，使用 Python 3.9+。Windows 可将 python3 换成 python。其他平台将 .agents 换成对应宿主目录。输入、输出路径相对当前工作目录。生成的文件另存到技能目录外，重跑请换文件名。

## 把三镜台账变成分镜单

```sh
python3 .agents/skills/ai-film-studio/scripts/check_manifest.py .agents/skills/ai-film-studio/references/rain-noodles.json
python3 .agents/skills/ai-film-studio/scripts/studio.py board .agents/skills/ai-film-studio/references/rain-noodles.json -o rain-v1.html
```

分镜单可离线打开、按镜号跳转、展开单镜提示词和打印。已批数与阻断数来自台账。HTML 包含拍摄方案和可能的证据路径，分享前按项目要求检查。修改 JSON 后另存新版本的 HTML。

## 建自己的镜头表

```sh
python3 .agents/skills/ai-film-studio/scripts/studio.py init --project night --title "夜班" --episode E02 --fps 24 --frames 72 120 168 -o night-v1.json
python3 .agents/skills/ai-film-studio/scripts/check_manifest.py night-v1.json
python3 .agents/skills/ai-film-studio/scripts/studio.py board night-v1.json -o night-v1.html
```

每个整数表示一镜的**帧数**。可用 --fps 24000/1001。初稿从 G0 开始，仅有待填写的 L01 场景。先按[字段说明](manifest.md)补资产与版本表，写 brief 和逐镜 title、dramatic_goal、camera、initial_state、action_beats、end_state、sound、risk、generation_prompt。未经批准的版本保留 draft。场记的细节和拍摄记录仍按[模板](project-templates.md)保存。

## 从已校时的文本导出字幕

```sh
python3 .agents/skills/ai-film-studio/scripts/studio.py captions .agents/skills/ai-film-studio/references/rain-noodles.json -o rain-v1.srt
python3 .agents/skills/ai-film-studio/scripts/studio.py captions .agents/skills/ai-film-studio/references/rain-noodles.json -o rain-v1.vtt
```

输入是 captions 数组，纯文本、绝对帧。按扩展名选格式。脚本用精确时基换算毫秒，无转写、校音、翻译或排版功能。示例仅预排环境声。重叠时段会保留，按交付平台处理多说话人和显示冲突，回载核对。恒定时间线才能直接使用帧号，变帧率源先换算至剪辑时间线。

## 比对本地成片的技术规格

```sh
python3 .agents/skills/ai-film-studio/scripts/check_media.py night-v1.json night-v1.mp4
```

仅这个命令另需 PATH 中的 ffprobe。检查台账后读取本地单文件，常见封装包括 MP4、MOV、MKV、WebM、AVI、MXF、MPEG-TS、MPEG 和 FLV。排除封面图，读取视频帧数、平均帧率、编码宽高和音轨数。台账写明 width、height 后比较宽高，audio_required 为 true 时要求音轨。多正片视频流、读帧失败、缺工具或超过 120 秒均标未核实。

JSON 的 status 为 match 时退出 0，mismatch 退出 1，unverified 退出 2。match 仅指已指定的测量项相符。恒定帧率、旋转后的实际方向、音频内容与同步、黑帧、身份、演技、授权等仍需另验。参阅[验收规则](quality-gates.md)。
