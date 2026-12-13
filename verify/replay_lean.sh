#!/usr/bin/env bash
# Read existing worktrees and compiled imports. All generated files go to a private directory.
set -euo pipefail
export GIT_OPTIONAL_LOCKS=0
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-2}"
here=$(cd "$(dirname "$0")" && pwd)
root=${SPINE_ROOT:-/srv/work/pc-main/eriksson-prog-spine}
mode=${1:-check}
case "$mode" in
  check|axioms|kernel|all) ;;
  *) echo "Usage: $0 [check|axioms|kernel|all]" >&2; exit 2 ;;
esac
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
cd "$scratch"
if [[ $mode != check ]]; then
  export LEAN_SYSROOT="${LEAN_429_ROOT:-${ELAN_HOME:-$HOME/.elan}/toolchains/leanprover--lean4---v4.29.0-rc6}"
  export PATH="$LEAN_SYSROOT/bin:$PATH"
  lean --version | grep -F 'version 4.29.0-rc6,'
fi

while read -r tag name sha first count; do
  repo="$root/$name"
  echo "$name @ $sha"
  git -C "$repo" diff --exit-code "$sha" -- '*.lean' lake-manifest.json lean-toolchain scripts/check_oracle_output.py
  git -C "$repo" show "$sha:oracle_check.lean" > "$tag.global"
  sha256sum "$tag.global"
  { echo 'import YangMillsCore'; tail -n "+$first" "$tag.global"; } > "$tag.lean"
  test "$(grep -c '^#print axioms ' "$tag.lean")" = "$count"
  checker="$repo/scripts/check_oracle_output.py"
  retained="$here/oracles/$tag.txt"
  python3 -B "$checker" --oracle "$tag.lean" --output "$retained"
  sha256sum "$retained"
  if [[ $mode == check ]]; then continue; fi
  test "$(git -C "$repo/.lake/packages/mathlib" rev-parse HEAD)" = 07642720480157414db592fa85b626dafb71355b
  export LEAN_PATH="$(printf '%s:' "$repo"/.lake/packages/*/.lake/build/lib/lean)$repo/.lake/build/lib/lean"
  if [[ $mode == axioms || $mode == all ]]; then
    lean "$tag.lean" > "$tag.txt"
    python3 -B "$checker" --oracle "$tag.lean" --output "$tag.txt"
    cmp "$tag.txt" "$retained"
  fi
  if [[ $mode == kernel || $mode == all ]]; then
    git -C "$repo" diff-tree --no-commit-id --name-only -r "$sha" -- 'YangMills/*.lean' |
      sed -e 's/\.lean$//' -e 's|/|.|g' > "$tag.modules"
    test -s "$tag.modules"
    xargs -n 2 leanchecker -v < "$tag.modules"
  fi
done <<'REVISIONS'
r4 spine-m3b-r4-cube e5fa08ad0a13b0ac2d250f2fd14798e315828554 3227 125
os spine-m3-4d-os-synthesis 9af92b2737c32c204223e2a440806cbbcd9238c6 3380 38
limit spine-m3-thermo-limit da662155eef269b7b2a4bbc3df1fb9a1edff0518 3420 24
pw spine-m1-r2-equivariant aa71a5d72b1374be2b629ceeb04faed4e1ddc557 3250 65
REVISIONS
