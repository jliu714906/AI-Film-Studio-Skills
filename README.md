# AI 影视工作室 · AI Film Studio Skills

**V2.3**　/　29 个技能　/　中文详细规程与英文执行摘要　/　Python 3.9+，仅用标准库

[下载 V2.3](./AI-Film-Studio-Skills-v2.3.zip?raw=true) · [普通聊天版](CHAT.md) · [全部技能](.agents/skills/) · [岗位目录](.agents/skills/ai-film-studio/references/roles.md) · [测试范围](TEST-REPORT.md)

从剧本、选角、分镜到对白同步、剪辑和质检。总控按任务选择岗位。生成画面、声音或分析真实素材需要另行提供工具与权限。

## V2.3 在原来 29 个技能上增加了什么

保留 1 个总控、22 个制作岗位、6 个手动学习岗位和 G0–G8 工作流程。每个制作岗位都补了具体判断、示例、返工条件和交接对象。问一个问题时只读相关岗位和专题。

| 工作中遇到的问题 | 可以直接翻到 |
| --- | --- |
| “演员怎么演出嘴上说没事、手却不肯松开？” | [剧本、导演、选角与表演](.agents/skills/ai-film-studio/references/story-craft.md) |
| “换了焦距，怎么还是前景的碗挡着脸？” | [美术、摄影、灯光、调色与特效](.agents/skills/ai-film-studio/references/visual-craft.md) |
| “首图已经固定了，动作指令还要写什么？” | [文生视频、图生视频与重试](.agents/skills/ai-film-studio/references/generation-craft.md) |
| “口型只有中间一个字错，怎么修？” | [剪辑、声音、连戏与字幕](.agents/skills/ai-film-studio/references/post-craft.md) |
| “试片能复用，正式制作的预算怎么算？” | [制片、花絮与宣发](.agents/skills/ai-film-studio/references/production-craft.md) |

[资料依据与边界](.agents/skills/ai-film-studio/references/learning-sources.md) · [实训题与参考判断](.agents/skills/ai-film-studio/references/practice.md) · [台账与升级注意事项](.agents/skills/ai-film-studio/references/manifest.md)

## 先试一个镜头

手机或普通聊天用户可以直接打开 [CHAT.md](CHAT.md)，复制内容到聊天框或上传该文件，再发送下面的要求。聊天版是精简岗位指南，只在当前对话中使用。

> 拍一段 15 秒的雨夜重逢。两个人隔着面馆玻璃，一个在门口收伞，一个刚把第二碗面推到对面。请给出三个镜头，写清时长、视线、伞的位置和声音衔接。只出分镜，不生成媒体。

[《雨夜面馆重逢》示例台账](.agents/skills/ai-film-studio/references/rain-noodles.json)把这个要求展开成 360 帧。第 2 镜的碗要先接触、再平推、停稳后松手。第 3 镜沿用第 1 镜的持伞手。示例还包含提示词和无障碍声音提示草稿。

**只想看效果**，解压 V2.3 后直接打开 examples/rain-noodles.html。也可以在发行包目录运行下面一行，从台账导出新分镜单。

```sh
python3 .agents/skills/ai-film-studio/scripts/studio.py board .agents/skills/ai-film-studio/references/rain-noodles.json -o my-board.html
```

[可选工具](.agents/skills/ai-film-studio/references/tools.md)还支持按帧建档、导出 SRT / WebVTT、对照本地成片。仅视频预检需另装 ffprobe。常规创作可以直接对话。

## 安装到电脑上的项目

下载并完整解压 V2.3，保留隐藏目录 `.agents`。选择另一个已存在的项目作为安装目标。若升级前手动复制过 V2.1，先将旧技能备份到项目以外，或在空项目试用。安装器拒绝接管同名目录。

- Windows 双击 `Setup.cmd`，确保命令行可运行 `python`。
- macOS / Linux 在解压目录运行 `sh Setup.command`。
- 输入项目路径，确认或选择平台。预检显示版本差异，回车采用建议的安装、更新或校验操作。核对写入路径后输入 y，安装和更新后会自动校验。完成后重新打开项目，要求助手读取 ai-film-studio 的岗位目录并列出导演、摄影和场记。

| 工具 | 参数 | 项目中的安装位置 |
| --- | --- | --- |
| Codex | codex | `.agents/skills/` |
| Claude Code | claude | `.claude/skills/` |
| Gemini CLI | gemini | `.gemini/skills/` |
| VS Code + Copilot | copilot | `.github/skills/` |
| Cursor | cursor | `.cursor/skills/` |

目录检测不检查软件是否安装。多个工具可能共同读取同一套技能，建议先装一份。各客户端实测状态见测试报告。

## 命令行

在发行包目录执行，替换示例项目路径。Windows 可将 python3 换成 python。plan 只检查，install 安装，verify 对照发行包校验。

```sh
python3 install.py plan --project "../film" --host codex
python3 install.py install --project "../film" --host codex
python3 install.py verify --project "../film" --host codex
```

使用 V2.2 安装器管理的旧项目可直接更新，先运行 plan 看差异。原有草稿示例仍有效。旧版后期台账若缺审批、误批镜头或仍引用旧版资产，新检查会报错。请保留原文件，按实际记录补齐或退回相应关卡，不要虚填批准。

更新时下载新版并从新版目录运行 update，安装器自动替换其管理的同一组技能。使用 Git 克隆的用户也可在干净的发行库中用下列第一行同步并更新。第二行仅在需要卸载时单独运行。

```sh
git pull --ff-only && python3 install.py update --project "../film" --host codex
```

```sh
python3 install.py uninstall --project "../film" --host codex
```

保留技能目录内的 `.ai-film-studio.json` 管理记录。更新和卸载遇到本地改动会停止，包括额外文件和 Python 缓存。请先备份并核对差异。不要并发运行安装器。没有后台自动更新。

**回退**时先备份项目。在单独解压的 [V2.2](./AI-Film-Studio-Skills-v2.2.zip?raw=true) 目录对同一项目和平台运行 update 与 verify。回退只替换安装器管理的技能。新版台账字段和分数帧率可能不被旧校验器识别，请另存原台账。

## English quick start

Download and extract [V2.3](./AI-Film-Studio-Skills-v2.3.zip?raw=true). Keep the hidden `.agents` folder. With Python 3.9+ available, run Setup.cmd on Windows or `sh Setup.command` on macOS/Linux. Choose a separate existing project. The installer infers a host from project folders or asks you to pick one. Confirm the destination, reopen the project and ask the assistant to use ai-film-studio for a three-shot scene. Each skill includes an English summary and detailed Chinese instructions.

The five new Chinese craft guides include worked examples and references. Open examples/rain-noodles.html in the downloaded package for a three-shot plan. Run verify to compare files. Run update from a newer distribution or uninstall to remove managed skills. Back up manual installations first. Local edits block replacement. The [chat guide](CHAT.md) works as a prompt without installation. Media generation requires separate tools. See [test scope](TEST-REPORT.md) for limitations.

[更新记录](CHANGELOG.md) · [V2.1 历史包与音频实训](./AI-Film-Studio-Skills-v2.1.zip?raw=true)
