#!/bin/bash
# Wait for any running render_all to finish, then render the given ids (never two pipelines at once: they share src/generated).
cd "$(dirname "$0")/.."
while powershell -c "if (Get-CimInstance Win32_Process | Where-Object { \$_.CommandLine -match 'render_all.sh' -and \$_.Name -eq 'bash.exe' }) { exit 0 } else { exit 1 }" >/dev/null 2>&1; do sleep 20; done
bash scripts/render_all.sh "$@"
