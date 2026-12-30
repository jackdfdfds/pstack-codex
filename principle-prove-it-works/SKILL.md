---
name: principle-prove-it-works
description: 在交付前操作真实产物并校验实际输出，记录可重跑的验证依据。
license: MIT
metadata:
  source: cursor/plugins/pstack
  version: 0.15.51
  adapter: codex-zh
---

# Prove It Works

Verify every output by checking the real thing directly: run the feature, read the actual value, inspect the diff. Proxies (file mtimes, self-reports, cached output, "it compiles") do not count. When a check fails, suspect the observation method before the system.

Script the check when you can. A deterministic script that reruns the comparison beats a one-time look. Keep its output where the human can see it, and commit it only if the user requests it.
