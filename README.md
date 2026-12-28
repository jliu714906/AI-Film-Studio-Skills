# AI 影视工作室 · AI Film Studio Skills

**V2.2**　/　29 个技能　/　中文详细规程与英文执行摘要　/　Python 3.9+，仅用标准库

[下载 V2.2](./AI-Film-Studio-Skills-v2.2.zip?raw=true) · [普通聊天版](CHAT.md) · [全部技能](.agents/skills/) · [岗位目录](.agents/skills/ai-film-studio/references/roles.md) · [测试范围](TEST-REPORT.md)

从剧本、选角、分镜到对白同步、剪辑和质检。总控按任务选择岗位。生成画面、声音或分析真实素材需要另行提供工具与权限。

## 先试一个镜头

手机或普通聊天用户可以直接打开 [CHAT.md](CHAT.md)，复制内容到聊天框或上传该文件，再发送下面的要求。聊天版是精简岗位指南，只在当前对话中使用。

> 拍一段 15 秒的雨夜重逢。两个人隔着面馆玻璃，一个在门口收伞，一个刚把第二碗面推到对面。请给出三个镜头，写清时长、视线、伞的位置和声音衔接。只出分镜，不生成媒体。

## 安装到电脑上的项目

下载并完整解压 V2.2，保留隐藏目录 `.agents`。选择另一个已存在的项目作为安装目标。若升级前手动复制过 V2.1，先将旧技能备份到项目以外，或在空项目试用。安装器拒绝接管同名目录。

- Windows 双击 `Setup.cmd`，确保命令行可运行 `python`。
- macOS / Linux 在解压目录运行 `sh Setup.command`。
- 输入项目路径。只找到一个匹配目录时会预选平台，否则手动输入下表的参数。核对路径后输入 y。完成后重新打开项目，要求助手读取 ai-film-studio 的岗位目录并列出导演、摄影和场记。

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

更新时下载新版并从新版目录运行 update，安装器自动替换其管理的同一组技能。使用 Git 克隆的用户也可在干净的发行库中用下列第一行同步并更新。第二行仅在需要卸载时单独运行。

```sh
git pull --ff-only && python3 install.py update --project "../film" --host codex
```

```sh
python3 install.py uninstall --project "../film" --host codex
```

保留技能目录内的 `.ai-film-studio.json` 管理记录。更新和卸载遇到本地改动会停止，包括额外文件和 Python 缓存。请先备份并核对差异。不要并发运行安装器。没有后台自动更新。

## English quick start

Download and extract [V2.2](./AI-Film-Studio-Skills-v2.2.zip?raw=true). Keep the hidden `.agents` folder. With Python 3.9+ available, run Setup.cmd on Windows or `sh Setup.command` on macOS/Linux. Choose a separate existing project. The installer infers a host from project folders or asks you to pick one. Confirm the destination, reopen the project and ask the assistant to use ai-film-studio for a three-shot scene. Each skill includes an English summary and detailed Chinese instructions.

Run verify to compare files. Run update from a newer distribution or uninstall to remove managed skills. Back up manual installations first. Local edits block replacement. The [chat guide](CHAT.md) works as a prompt without installation. Media generation requires separate tools. See [test scope](TEST-REPORT.md) for limitations.

[更新记录](CHANGELOG.md) · [V2.1 历史包与音频实训](./AI-Film-Studio-Skills-v2.1.zip?raw=true)
