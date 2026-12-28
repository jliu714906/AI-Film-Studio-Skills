# AI 影视工作室 · AI Film Studio Skills V2.1

29 个中文技能，支持从剧本、分镜到拍摄准备、剪辑与质检的工作流程。

[浏览全部技能](.agents/skills/) · [总控入口](.agents/skills/ai-film-studio/SKILL.md) · [岗位说明](.agents/skills/ai-film-studio/references/roles.md) · [下载 V2.1 完整包](./AI-Film-Studio-Skills-v2.1.zip?raw=true)

## 安装到项目

1. 下载并解压上方完整包，或克隆本仓库。使用支持项目级 `.agents/skills` 的工具，例如 Codex。
2. 将 `.agents/skills/` 下的 29 个子目录复制到目标项目的 `.agents/skills/`。若看不到 `.agents`，请开启显示隐藏文件。遇到同名目录先备份并比较差异。
3. 在工具中重新打开目标项目，输入下方指令，检查是否能读取岗位目录和对应技能。

```text
$ai-film-studio
请为一部 15 秒的雨夜悬疑短片拟定三个镜头，列出每个镜头的时长、动作和环境音。
只输出分镜草案，不生成媒体，不消耗生成额度。
```

技能提供制作指令和检查清单。实际生成视频或配音需要另行配置相应工具。仅下载 ZIP 不会自动安装。

## Quick start

Browse the [29 Chinese-language skills](.agents/skills/) or download the [V2.1 archive](./AI-Film-Studio-Skills-v2.1.zip?raw=true). Merge the skill folders into your project's `.agents/skills/` directory, keeping each folder intact. Reopen the project in Codex and invoke `$ai-film-studio`. Media generation requires separate tools.

## 测试与版本

在仓库根目录运行 `python -m unittest discover -s tests -v`。测试覆盖技能结构和清单校验。音频实训样例与日志随完整包提供。

[测试报告](TEST-REPORT.md) · [更新记录](CHANGELOG.md)
