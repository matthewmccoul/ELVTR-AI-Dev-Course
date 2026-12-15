#!/usr/bin/env bash
# Run ONE test script from the pinned project's Tests folder in the headless editor (UnrealEditor-Cmd, -nullrhi -unattended).
# Usage: orchestration/unreal_test.sh <name>.py     (a plain file name, for example smoke_test.py)
# Only a test that git tracks and that matches the last commit runs, so a person decides what the tests are.
# Also refuses if a build-rule file differs from the last commit. A test may rewrite its own result file in Tests/.
# Prints the test's result file if it has one (<name minus _test>_result.txt), the end of the editor log, and a last line EXIT=<code>.
# Time limit: DD_UNREAL_TIMEOUT_S seconds (default 1200).
set -uo pipefail
cd "$(dirname "$0")/.."
source orchestration/unreal_common.sh
[[ $# -eq 1 ]] || refuse "usage: orchestration/unreal_test.sh <name>.py"
NAME="$1"
[[ "$NAME" =~ ^[A-Za-z0-9_]+\.py$ ]] || refuse "the test must be a plain file name like smoke_test.py (letters, digits, underscore)"
REL="$PROJECT_REL/Tests/$NAME"
[[ -f "$PROJECT/Tests/$NAME" ]] || refuse "there is no test Tests/$NAME"
gitw ls-files --error-unmatch -- "$REL" >/dev/null 2>&1 || refuse "Tests/$NAME is not tracked by git: only committed tests run"
[[ -z "$(gitw status --porcelain -- "$REL")" ]] || refuse "Tests/$NAME differs from the last commit: a person must review and commit it first"
check_build_rules

SCRIPT_WIN="$PROJECT_WIN\\Tests\\$NAME"
LOG="$LOGDIR/test_${NAME%.py}_$(date -u +%Y%m%dT%H%M%SZ).log"
run_win "$UE_ROOT_WIN\\Engine\\Binaries\\Win64\\UnrealEditor-Cmd.exe" \
  "\"$UPROJECT_WIN\" -run=pythonscript -script=\"$SCRIPT_WIN\" -nullrhi -unattended" "${DD_UNREAL_TIMEOUT_S:-1200}" > "$LOG" 2>&1
rc=$?
echo "log: ${LOG#"$(pwd -P)"/}"
for cand in "${NAME%_test.py}_result.txt" "${NAME%.py}_result.txt"; do
  if [[ -f "$PROJECT/Tests/$cand" ]]; then
    echo "--- Tests/$cand (first 80 lines) ---"
    sed 's/^\xEF\xBB\xBF//' "$PROJECT/Tests/$cand" | tr -d '\r' | head -n 80
    break
  fi
done
EDLOG="$PROJECT/Saved/Logs/${UPROJECT%.uproject}.log"
if [[ -f "$EDLOG" ]]; then echo "--- end of the editor log ---"; tr -d '\r' < "$EDLOG" | tail -n 15; fi
tr -d '\r' < "$LOG" | tail -n 5
echo "EXIT=$rc"
exit 0
