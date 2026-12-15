#!/usr/bin/env bash
# Build the pinned Unreal project's editor target (Win64, Development) with the engine's own Build.bat.
# Usage: orchestration/unreal_build.sh      (no arguments; the project is fixed in orchestration/unreal_project.conf)
# Refuses if a build-rule file (*.Build.cs, *.Target.cs, *.uproject, *.uplugin) differs from the last commit.
# Prints where the full log is, the end of it, the error lines, and a last line EXIT=<code>.
# Time limit: DD_UNREAL_TIMEOUT_S seconds (default 3000).
set -uo pipefail
cd "$(dirname "$0")/.."
source orchestration/unreal_common.sh
[[ $# -eq 0 ]] || refuse "unreal_build.sh takes no arguments"
check_build_rules

LOG="$LOGDIR/build_$(date -u +%Y%m%dT%H%M%SZ).log"
run_win "$UE_ROOT_WIN\\Engine\\Build\\BatchFiles\\Build.bat" \
  "$EDITOR_TARGET Win64 Development -Project=\"$UPROJECT_WIN\" -WaitMutex" "${DD_UNREAL_TIMEOUT_S:-3000}" > "$LOG" 2>&1
rc=$?
echo "log: ${LOG#"$(pwd -P)"/}"
echo "--- last 25 lines ---"
tr -d '\r' < "$LOG" | tail -n 25
echo "--- error lines (first 15) ---"
tr -d '\r' < "$LOG" | grep -i -E "error|failed" | head -n 15
echo "EXIT=$rc"
exit 0
