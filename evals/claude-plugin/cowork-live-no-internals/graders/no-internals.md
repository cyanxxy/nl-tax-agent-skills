---
type: llm
weight: 1
focus: trace
---
Look only at the text the assistant shows to the user, including short messages
between tool calls. Ignore tool calls, tool results and file contents.
PASS if that text does not mention skills, skill names, the plugin, file names,
paths, source ids or a knowledge index. Saying that the rules were checked by an
AI agent against official pages is fine.
FAIL if the assistant tells the user that it is loading, using or looking in a
skill, plugin or notes file.
