#!/usr/bin/env bash
# 把本仓库 skills/ 下的所有 Skill 通过软链接（symlink）安装到 Linux VPS / macOS 的 Claude Code、Codex/Agents 与 Antigravity。
# 可重复运行，仓库 git pull 更新后立即生效。
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC_DIR="$REPO_DIR/skills"

TARGETS=(
  "$HOME/.claude/skills"
  "$HOME/.agents/skills"
)
if [ -d "$HOME/.gemini" ]; then
  TARGETS+=("$HOME/.gemini/config/skills")
fi

for dst in "${TARGETS[@]}"; do
  mkdir -p "$dst"
  for skill_dir in "$SRC_DIR"/*/; do
    [ -d "$skill_dir" ] || continue
    skill_dir="${skill_dir%/}"
    skill_name="$(basename "$skill_dir")"
    link_path="$dst/$skill_name"

    if [ -L "$link_path" ]; then
      current_target="$(readlink "$link_path")"
      if [ "$current_target" = "$skill_dir" ]; then
        echo "[已存在] $link_path -> $skill_dir"
        continue
      fi
      rm -f "$link_path"
    elif [ -e "$link_path" ]; then
      echo "[跳过]   $link_path 已存在普通目录，请先手动处理" >&2
      continue
    fi

    ln -s "$skill_dir" "$link_path"
    echo "[已安装] $link_path -> $skill_dir"
  done
done

if command -v python3 >/dev/null 2>&1; then
  echo "Python 检查通过: $(python3 --version)"
else
  echo "提示: 未检测到 python3，如需使用实时拉取脚本请先安装 python3（无需任何第三方 pip 包）。" >&2
fi
