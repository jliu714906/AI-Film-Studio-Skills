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
