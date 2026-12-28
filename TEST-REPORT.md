# V2.3 · 验证范围

基线为 V2.2（293925f），原有 22 项测试通过。候选版在 Linux、Python 3.12.14、FFmpeg / ffprobe 7.1.5 环境运行。命令如下。

```sh
python3 -B -m unittest discover -s tests -v
```

**61 项通过，无跳过。** 安装器 17 项、台账 25 项、技能与知识链接 6 项、分镜与字幕 6 项、媒体预检 7 项。媒体实测需要 ffmpeg 与 ffprobe，缺少时相应用例会跳过。源码与从 V2.3 包解压后的文件分别执行。另按 Python 3.9 语法解析，尚未在该版本解释器实跑。

## 同输入对照

从原版 example-manifest.json 按行独立变更，未写回原件。含批准的对照组只用虚构字符串测试结构，未授予真实批准。

| 台账输入或变更 | V2.2 | V2.3 |
|---|---|---|
| 正常 G3 旧样例 | 接受 | 接受 |
| 帧率改为 24000/1001 字符串 | 拒绝 | 接受 |
| 第一镜版本只含空格 | 接受 | 拒绝 |
| 第一镜重复引用同一资产 | 接受 | 拒绝 |
| 资产 C01 为 v1，第一镜 asset_versions 写 v2 | 接受 | 拒绝 |
| 无审批进入 G4 | 接受 | 拒绝 |
| G7 只有 G0–G4 审批，资产冻结，镜头均为草稿 | 接受 | 拒绝 |
| G8 前序齐备，资产及镜头已批，有证据，无缺陷 | 接受 | 接受 |
| 上行仅把第一镜证据改成空格 | 接受 | 拒绝 |

## 安装、分镜与技术预检

- 逐一模拟 Codex、Claude Code、Gemini CLI、VS Code Copilot、Cursor 的目录。用原包 V2.2 安装与校验，从 V2.3 交互升级并运行分镜和字幕导出，校验后回退 V2.2，再升 V2.3 并卸载。五个目录均保留无关文件。另测冲突保护与中断恢复。
- 《雨夜面馆重逢》台账为 72 + 120 + 168 = 360 帧，24 fps，总长 15 秒。f50–88 的字幕预排为 00:00:02,083 至 00:00:03,667。用 Chromium 无头模式加载分镜 HTML 内容，检查 320、390、1280 像素宽度、跳转及提示词展开。未验证所有客户端对本地文件或剪贴板的权限。
- tests/test_media.py 的 test_local_mp4 记录生成与验证命令。以 160×90 纯色、单声道静音、24 帧、24000/1001 fps 的合成片段检验技术比对。原规格 match，仅把预期帧率改为 24 得 mismatch，损坏文件得 unverified。静音轨能满足“存在音轨”，不能证明对白可听。
- 专题的资料范围列在[知识索引](.agents/skills/ai-film-studio/references/learning-sources.md)。结构测试核对岗位链接、来源编号与章节文件。用例不衡量艺术水准、观众反应或每条专业判断的正确性。

尚未实测 Windows、macOS、五个客户端的技能发现与触发、商业模型生成、真实演员和对白素材。未启动定时学习或商业生成任务。

---

# V2.2 · Test scope
Linux / Python · python -B -m unittest discover -s tests -v

22 项通过。原 13 项检查技能结构和项目清单。新增 9 项覆盖五种项目目录的完整周期、歧义目录、同名保护、本地修改保护和模拟写入失败回滚。

| Host | Directory lifecycle on Linux | Live client |
|---|---|---|
| Codex | Pass | Unverified |
| Claude Code | Pass | Unverified |
| Gemini CLI | Pass | Unverified |
| VS Code Copilot | Pass | Unverified |
| Cursor | Pass | Unverified |

未实测 Windows、macOS、客户端发现或触发、生成模型和真实媒体质量。更新测试使用相同版本重复替换。

# V2.1 测试报告
原有回归测试：
```
.............
----------------------------------------------------------------------
Ran 13 tests in 0.003s

OK

```
音频实验：{"baseline": {"LUFS": -34.0, "silence_start": 2.999979}, "candidate": {"LUFS": -22.0, "silence_start": 3.0}}
两项断言通过：响度差、静音起点。真人影视艺术考核未执行。
