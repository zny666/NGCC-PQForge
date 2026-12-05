"""Persist the user's current concurrency authorization."""
import subprocess

path = "context://memory/projects/-Users-bytedance-dev--p2-e0157f8148e9848c4641/project_memory.md"
text = subprocess.check_output(["ctx-cli", "cat", path], text=True)
old = (
    "## PQForge 当前性能调度口径（覆盖此前独占/串行要求）\n"
    "- 用户明确授权最多三个性能测试进程并行，每个算法测量仍单线程；接受实测约 1% 的波动。"
)
new = (
    "## PQForge 当前性能调度口径（覆盖此前三路并行及独占/串行要求）\n"
    "- 用户明确将上限提升为最多四个性能测试进程并行，每个算法测量仍单线程；接受实测约 1% 的波动。"
)
assert text.count(old) == 1, "preference header changed; inspect before updating"
subprocess.run(["ctx-cli", "write", path, "--content", text.replace(old, new, 1)],
               check=True)
