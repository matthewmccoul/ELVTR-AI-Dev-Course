#!/usr/bin/env bash
# Shared by orchestration/unreal_build.sh and orchestration/unreal_test.sh (sourced, never run on its own).
# Runs from WSL on the user's PC and reaches Unreal through Windows interop. It can build and test ONE pinned project,
# named in orchestration/unreal_project.conf, and nothing else. Every refusal prints a reason and a last line EXIT=126.

refuse() { echo "$(basename "$0"): refused: $1" >&2; echo "EXIT=126"; exit 0; }

conf_get() {   # read KEY from the conf as plain text (the file is never sourced or executed)
  local v
  v="$(grep -m1 -E "^$1=" orchestration/unreal_project.conf 2>/dev/null | cut -d= -f2- | tr -d '\r')"
  [[ -n "$v" ]] || refuse "orchestration/unreal_project.conf has no $1"
  printf '%s' "$v"
}

UE_ROOT_WIN="$(conf_get UE_ROOT_WIN)"; REPO_WIN="$(conf_get REPO_WIN)"; PROJECT_REL="$(conf_get PROJECT_REL)"
UPROJECT="$(conf_get UPROJECT)"; EDITOR_TARGET="$(conf_get EDITOR_TARGET)"

for tool in wslpath git.exe powershell.exe base64 iconv; do
  command -v "$tool" >/dev/null 2>&1 || refuse "$tool not found: these wrappers only work from WSL on the user's PC"
done

REPO="$(wslpath -u "$REPO_WIN")"
PROJECT="$REPO/$PROJECT_REL"
UE_ROOT="$(wslpath -u "$UE_ROOT_WIN")"
PROJECT_WIN="$(wslpath -w "$PROJECT")"
UPROJECT_WIN="$PROJECT_WIN\\$UPROJECT"
[[ -f "$PROJECT/$UPROJECT" ]] || refuse "the pinned project is not there: $PROJECT/$UPROJECT"
[[ -d "$UE_ROOT/Engine" ]] || refuse "Unreal is not at $UE_ROOT_WIN"

gitw() { git.exe -C "$REPO_WIN" "$@" < /dev/null | tr -d '\r'; }   # the Windows git, so line endings match the repo; never reads our stdin

# Files that can run commands during a build or an editor start. They must match the last commit (no edits, no new ones).
check_build_rules() {
  local dirty
  dirty="$(gitw status --porcelain -- \
    ":(glob)$PROJECT_REL/**/*.Build.cs" ":(glob)$PROJECT_REL/**/*.Target.cs" \
    ":(glob)$PROJECT_REL/**/*.uproject" ":(glob)$PROJECT_REL/**/*.uplugin")"
  [[ -z "$dirty" ]] || refuse "these build-rule files differ from the last commit; a person must review and commit them first: $(echo "$dirty" | tr '\n' ' ')"
}

# run_win <exe, Windows path> <argument string> <timeout seconds>
# Starts the program, waits, and if the time runs out stops only the process it started. Returns its exit code (124 on timeout).
run_win() {
  local ps
  ps="\$ProgressPreference='SilentlyContinue'; \$ErrorActionPreference='Stop'; \$p = Start-Process -FilePath '$1' -ArgumentList '$2' -PassThru -NoNewWindow; \$null = \$p.Handle; \
if (-not \$p.WaitForExit($(( $3 * 1000 )))) { & taskkill.exe /T /F /PID \$p.Id | Out-Null; Write-Output 'unreal wrapper: timed out; stopped the process it started'; exit 124 }; exit \$p.ExitCode"
  powershell.exe -NoProfile -NonInteractive -EncodedCommand "$(printf '%s' "$ps" | iconv -f UTF-8 -t UTF-16LE | base64 -w0)" < /dev/null
}

LOGDIR="$(pwd -P)/work/unreal_logs"
mkdir -p "$LOGDIR"
