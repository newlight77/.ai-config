# Scripts

| Script | Use |
|--------|-----|
| `check_ai_files.py` | `python3 scripts/check_ai_files.py <repo>`: hidden characters, secrets and download-and-run commands in AI files (rule 28). `--all` checks every tracked file. Tests: `tests/test_check_ai_files.py`. |
| `log_masking.py` | Shared masking for log messages (rule 29): copy into a project's shared library. Tests: `tests/test_log_masking.py`. |
