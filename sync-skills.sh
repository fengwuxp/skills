#!/usr/bin/env bash
set -euo pipefail

# 菜单可能长时间等待输入。先解析完整命令块，避免原地保存脚本后读到另一版本的函数或尾部。
{
usage() {
  cat <<'USAGE'
Usage:
  sync-skills.sh                 # list skills and prompt for selection
  sync-skills.sh <skill-dir>...   # sync one or more skills by directory name
  sync-skills.sh all              # sync all skills
 # clear this project's installed skills, then sync all
  sync-skills.sh --dry-run        # preview selected sync without writing target
  sync-skills.sh --target claude all  # sync all skills to Claude Code
  sync-skills.sh --target antigravity all  # 同步到 Antigravity
  sync-skills.sh --with-agents wise-agent  # also sync global implementer/batch_worker profiles

Environment:
  CODEX_HOME  Codex home directory. Defaults to "$HOME/.codex".
  CLAUDE_HOME Claude Code home (default: "$HOME/.claude"). Skills are installed under "$CLAUDE_HOME/skills".
  ANTIGRAVITY_HOME Antigravity 配置目录，默认 "$HOME/.gemini/config"，Skill 位于其 skills 子目录。

Notes:
  - Source skills are discovered from skill directories next to this script.
  - Codex skills are synced to "$CODEX_HOME/skills/<skill-dir>".
  - Claude Code skills are synced to "$CLAUDE_HOME/skills/<skill-dir>" with "--target claude".
  - 使用 "--target antigravity" 同步到 "$ANTIGRAVITY_HOME/skills/<skill-dir>"。
  - Named skills or all discovered skills are copied without admission or dependency checks.
  - Existing installed skills are backed up before sync.
  - Overwrite mode moves current project names and known retired names to backup first.
  - Other installed skills, .system, and existing backups are left untouched.
  - Symbolic-link roots, targets, and pre-existing backup paths are rejected.
  - Known replaced skills are moved to the backup directory after their replacement syncs.
USAGE
}

DRY_RUN=false
OVERWRITE=false
WITH_AGENTS=false
TARGET=codex
ARGS=()
while [[ $# -gt 0 ]]; do
  arg="$1"
  case "${arg}" in
    -h|--help)
      usage
      exit 0
      ;;
    --dry-run)
      DRY_RUN=true
      ;;
    --overwrite)
      OVERWRITE=true
      ;;
    --with-agents)
      WITH_AGENTS=true
      ;;
    --target)
      shift
      if [[ $# -eq 0 ]]; then
        echo "--target requires codex, claude or antigravity" >&2
        exit 1
      fi
      TARGET="$1"
      if [[ "${TARGET}" != "codex" && "${TARGET}" != "claude" && "${TARGET}" != "antigravity" ]]; then
        echo "Unknown target: ${TARGET} (expected codex, claude or antigravity)" >&2
        exit 1
      fi
      ;;
    *)
      ARGS+=("${arg}")
      ;;
  esac
  shift
done

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="${SCRIPT_DIR}"
SKILLS_DIR="${REPO_ROOT}"

if find "${SKILLS_DIR}" -mindepth 2 -maxdepth 2 -name SKILL.md -type f | grep . >/dev/null; then
  :
elif [[ -d "${SCRIPT_DIR}/skills" ]] && find "${SCRIPT_DIR}/skills" -mindepth 2 -maxdepth 2 -name SKILL.md -type f | grep . >/dev/null; then
  SKILLS_DIR="${SCRIPT_DIR}/skills"
else
  echo "Cannot locate skills: no */SKILL.md found under ${SCRIPT_DIR} or ${SCRIPT_DIR}/skills" >&2
  exit 1
fi

CODEX_HOME_DIR="${CODEX_HOME:-${HOME}/.codex}"
CLAUDE_HOME_DIR="${CLAUDE_HOME:-${HOME}/.claude}"
if [[ "${TARGET}" == "claude" ]]; then
  INSTALL_HOME_DIR="${CLAUDE_HOME_DIR}"
elif [[ "${TARGET}" == "antigravity" ]]; then
  INSTALL_HOME_DIR="${ANTIGRAVITY_HOME:-${HOME}/.gemini/config}"
else
  INSTALL_HOME_DIR="${CODEX_HOME_DIR}"
fi
TARGET_ROOT="${INSTALL_HOME_DIR}/skills"
BACKUP_ROOT="${TARGET_ROOT}/.backups"
AGENT_SOURCE_DIR="${REPO_ROOT}/.codex/agents"
AGENT_TARGET_DIR="${CODEX_HOME_DIR}/agents"
AGENT_BACKUP_ROOT="${CODEX_HOME_DIR}/.agent-backups"
AGENT_PROFILE_FILES=("implementer.toml" "batch-worker.toml")
SKILL_REPLACEMENTS=(
  "wind-project-coding-conventions:wind-coding-conventions"
  "delivery-collab:wise-agent"
  "huaxia-wisdom:huaxia-practical-wisdom"
)
TIMESTAMP="$(date +%Y%m%d-%H%M%S)"
DRY_RUN_STAGE=""

refuse_symbolic_link() {
  local path="$1"
  local label="$2"
  if [[ -L "${path}" ]]; then
    echo "Refusing symbolic-link ${label}: ${path}" >&2
    exit 1
  fi
}

refuse_symbolic_link "${TARGET_ROOT}" "Skill root"
refuse_symbolic_link "${BACKUP_ROOT}" "Skill backup root"
if [[ "${WITH_AGENTS}" == "true" && "${TARGET}" != "codex" ]]; then
  echo "--with-agents is only supported with --target codex" >&2
  exit 1
fi
if [[ "${WITH_AGENTS}" == "true" ]]; then
  refuse_symbolic_link "${AGENT_TARGET_DIR}" "Agent target"
  refuse_symbolic_link "${AGENT_BACKUP_ROOT}" "Agent backup root"
fi

cleanup_dry_run_stage() {
  if [[ -n "${DRY_RUN_STAGE}" ]]; then
    rmdir "${DRY_RUN_STAGE}" 2>/dev/null || true
  fi
}

if [[ "${DRY_RUN}" == "true" ]]; then
  DRY_RUN_STAGE="$(mktemp -d)"
  trap cleanup_dry_run_stage EXIT
fi

skill_dirs=()
while IFS= read -r skill_file; do
  dir="$(dirname "${skill_file}")"
  key="$(basename "${dir}")"
  skill_dirs+=("${key}")
done < <(find "${SKILLS_DIR}" -mindepth 2 -maxdepth 2 -name SKILL.md -type f | sort)

if [[ ${#skill_dirs[@]} -eq 0 ]]; then
  echo "No skills found under ${SKILLS_DIR}" >&2
  exit 1
fi

print_skills() {
  echo "Available skills:"
  local i
  for i in "${!skill_dirs[@]}"; do
    printf '  [%d] %s\n' "$((i + 1))" "${skill_dirs[$i]}"
  done
}

contains_skill() {
  local candidate="$1"
  local i
  for i in "${!skill_dirs[@]}"; do
    if [[ "${skill_dirs[$i]}" == "${candidate}" ]]; then
      return 0
    fi
  done
  return 1
}

selected=()
ALL_SELECTED=false
add_selected() {
  local key="$1"
  local existing
  for existing in "${selected[@]:-}"; do
    if [[ "${existing}" == "${key}" ]]; then
      return 0
    fi
  done
  selected+=("${key}")
}

select_all() {
  ALL_SELECTED=true
  local key
  for key in "${skill_dirs[@]}"; do
    add_selected "${key}"
  done
}

selected_index() {
  local candidate="$1"
  local i
  for i in "${!selected[@]}"; do
    if [[ "${selected[$i]}" == "${candidate}" ]]; then
      echo "${i}"
      return 0
    fi
  done
  return 1
}

if [[ ${#ARGS[@]} -gt 0 ]]; then
  for arg in "${ARGS[@]}"; do
    if [[ "${arg}" == "all" ]]; then
      select_all
      continue
    fi
    if contains_skill "${arg}"; then
      add_selected "${arg}"
    else
      echo "Unknown skill: ${arg}" >&2
      print_skills >&2
      exit 1
    fi
  done
else
  print_skills
  echo
  read -r -p "Select skill numbers/names to sync (comma or space separated, 'all', or 'q'): " reply
  if [[ "${reply}" == "q" || "${reply}" == "quit" ]]; then
    echo "Canceled."
    exit 0
  fi
  reply="${reply//,/ }"
  for token in ${reply}; do
    if [[ "${token}" == "all" ]]; then
      select_all
      continue
    fi
    if [[ "${token}" =~ ^[0-9]+$ ]]; then
      index=$((token - 1))
      if (( index < 0 || index >= ${#skill_dirs[@]} )); then
        echo "Invalid selection number: ${token}" >&2
        exit 1
      fi
      add_selected "${skill_dirs[$index]}"
    elif contains_skill "${token}"; then
      add_selected "${token}"
    else
      echo "Unknown selection: ${token}" >&2
      exit 1
    fi
  done
fi

if [[ ${#selected[@]} -eq 0 ]]; then
  echo "No skills selected."
  exit 0
fi

if [[ "${OVERWRITE}" == "true" ]]; then
  if [[ "${ALL_SELECTED}" != "true" ]]; then
    echo "--overwrite requires all" >&2
    exit 1
  fi
  if [[ "${TARGET_ROOT}" -ef "${SKILLS_DIR}" ]]; then
    echo "Refusing to clear the source Skill root: ${TARGET_ROOT}" >&2
    exit 1
  fi
fi

if [[ "${WITH_AGENTS}" == "true" ]] && ! selected_index "wise-agent" >/dev/null; then
  echo "--with-agents requires wise-agent to be selected" >&2
  exit 1
fi

# 解析已有父目录的真实位置，再接上尚不存在的路径；不为预检创建目录。
resolve_directory() {
  local directory="$1" parent name
  if [[ -d "${directory}" ]]; then
    (cd -- "${directory}" && pwd -P)
    return
  fi
  if [[ -L "${directory}" || -e "${directory}" ]]; then
    echo "Cannot resolve directory: ${directory}" >&2
    return 1
  fi
  parent="$(dirname -- "${directory}")"
  name="$(basename -- "${directory}")"
  parent="$(resolve_directory "${parent}")" || return 1
  case "${name}" in
    .) printf '%s\n' "${parent}" ;;
    ..) dirname -- "${parent}" ;;
    *) printf '%s/%s\n' "${parent%/}" "${name}" ;;
  esac
}

source_directories=()
for key in "${skill_dirs[@]}"; do
  source_directories+=("$(resolve_directory "${SKILLS_DIR}/${key}")")
done
if [[ -d "${AGENT_SOURCE_DIR}" ]]; then
  source_directories+=("$(resolve_directory "${AGENT_SOURCE_DIR}")")
fi

# pwd -P 在部分文件系统上仍保留大小写别名；沿祖先核对真实目录身份。
directory_contains() {
  local directory="$1" ancestor="$2"
  [[ -d "${directory}" ]] || return 1
  while true; do
    [[ "${directory}" -ef "${ancestor}" ]] && return 0
    [[ "${ancestor}" == "/" ]] && return 1
    ancestor="${ancestor%/*}"
    [[ -n "${ancestor}" ]] || ancestor="/"
  done
}

refuse_source_overlap() {
  local requested="$1" target source
  target="$(resolve_directory "${requested}")" || exit 1
  for source in "${source_directories[@]}"; do
    if [[ "${target}" == "${source}" || "${target}" == "${source}/"* ||
          "${source}" == "${target%/}/"* ]] ||
        directory_contains "${source}" "${target}" ||
        directory_contains "${target}" "${source}"; then
      echo "Refusing overlapping source and target paths: ${source} -> ${requested}" >&2
      exit 1
    fi
  done
}

# 核对所有将写入、清理或退役的位置，避免先同步部分包后才发现源目录被包含。
write_keys=("${selected[@]}")
for mapping in "${SKILL_REPLACEMENTS[@]}"; do
  if [[ "${OVERWRITE}" == "true" ]] || selected_index "${mapping#*:}" >/dev/null; then
    write_keys+=("${mapping%%:*}")
  fi
done
for key in "${write_keys[@]}"; do
  refuse_symbolic_link "${TARGET_ROOT}/${key}" "Skill target"
  refuse_source_overlap "${TARGET_ROOT}/${key}"
  refuse_source_overlap "${BACKUP_ROOT}/${key}-${TIMESTAMP}"
done
if [[ "${WITH_AGENTS}" == "true" ]]; then
  refuse_source_overlap "${AGENT_TARGET_DIR}"
  refuse_source_overlap "${AGENT_BACKUP_ROOT}/agents-${TIMESTAMP}"
fi

echo "Repository root: ${REPO_ROOT}"
echo "Target:          ${TARGET}"
echo "Install home:    ${INSTALL_HOME_DIR}"
echo "Skill root:      ${TARGET_ROOT}"
echo "Dry run:         ${DRY_RUN}"
echo

if [[ "${DRY_RUN}" == "false" ]]; then
  mkdir -p "${TARGET_ROOT}"
  mkdir -p "${BACKUP_ROOT}"
fi

sync_one() {
  local key="$1"
  local source_dir="${SKILLS_DIR}/${key}"
  local target_dir="${TARGET_ROOT}/${key}"
  local backup_dir="${BACKUP_ROOT}/${key}-${TIMESTAMP}"
  local rsync_target="${target_dir}"
  if [[ ! -f "${source_dir}/SKILL.md" ]]; then
    echo "Source skill is invalid, missing SKILL.md: ${source_dir}" >&2
    exit 1
  fi
  if [[ -L "${target_dir}" ]]; then
    echo "Refusing symbolic-link Skill target: ${target_dir}" >&2
    exit 1
  fi
  if [[ "${DRY_RUN}" == "false" && -e "${target_dir}" && ( -e "${backup_dir}" || -L "${backup_dir}" ) ]]; then
    echo "Refusing existing Skill backup path: ${backup_dir}" >&2
    exit 1
  fi

  echo "==> ${key}"
  echo "    from: ${source_dir}"
  echo "    to:   ${target_dir}"

  if [[ "${DRY_RUN}" == "false" && -d "${target_dir}" ]]; then
    echo "    backup: ${backup_dir}"
    mkdir -p "${backup_dir}"
    rsync -a "${target_dir}/" "${backup_dir}/"
  elif [[ "${DRY_RUN}" == "false" ]]; then
    echo "    target does not exist; it will be created"
  fi

  rsync_args=(-av --delete --exclude '.DS_Store' --exclude '.idea' --exclude '__pycache__' --exclude '*.[pP][yY][cC]')
  if [[ "${DRY_RUN}" == "true" ]]; then
    rsync_args+=(--dry-run)
    if [[ "${OVERWRITE}" == "true" || ! -d "${target_dir}" ]]; then
      rsync_target="${DRY_RUN_STAGE}"
    fi
  else
    mkdir -p "${target_dir}"
  fi

  rsync "${rsync_args[@]}" "${source_dir}/" "${rsync_target}/"
}

sync_agent_profiles() {
  local rsync_target="${AGENT_TARGET_DIR}"
  local backup_dir="${AGENT_BACKUP_ROOT}/agents-${TIMESTAMP}"
  local profile_file source_file target_file

  if [[ "${DRY_RUN}" == "false" && ( -e "${backup_dir}" || -L "${backup_dir}" ) ]]; then
    echo "Refusing existing Agent backup path: ${backup_dir}" >&2
    exit 1
  fi

  echo "==> Codex agent profiles"
  echo "    from: ${AGENT_SOURCE_DIR}"
  echo "    to:   ${AGENT_TARGET_DIR}"

  if [[ "${DRY_RUN}" == "true" ]]; then
    if [[ ! -d "${AGENT_TARGET_DIR}" ]]; then
      rsync_target="${DRY_RUN_STAGE}"
    fi
  else
    mkdir -p "${AGENT_TARGET_DIR}"
    for profile_file in "${AGENT_PROFILE_FILES[@]}"; do
      source_file="${AGENT_SOURCE_DIR}/${profile_file}"
      target_file="${AGENT_TARGET_DIR}/${profile_file}"
      if [[ -f "${target_file}" ]] && ! cmp -s "${source_file}" "${target_file}"; then
        mkdir -p "${backup_dir}"
        cp -p "${target_file}" "${backup_dir}/"
      fi
    done
  fi

  for profile_file in "${AGENT_PROFILE_FILES[@]}"; do
    source_file="${AGENT_SOURCE_DIR}/${profile_file}"
    if [[ "${DRY_RUN}" == "true" ]]; then
      rsync -av --dry-run "${source_file}" "${rsync_target}/"
    else
      rsync -av "${source_file}" "${rsync_target}/"
    fi
  done

  if [[ "${DRY_RUN}" == "false" ]]; then
    [[ ! -d "${backup_dir}" ]] || echo "    backup: ${backup_dir}"
  fi
}

clear_project_skills() {
  local project_skills=("${skill_dirs[@]}")
  local mapping key target_dir backup_dir
  for mapping in "${SKILL_REPLACEMENTS[@]}"; do
    project_skills+=("${mapping%%:*}")
  done

  for key in "${project_skills[@]}"; do
    target_dir="${TARGET_ROOT}/${key}"
    backup_dir="${BACKUP_ROOT}/${key}-${TIMESTAMP}"
    refuse_symbolic_link "${target_dir}" "Skill target"
    if [[ "${DRY_RUN}" == "false" && -e "${target_dir}" && ( -e "${backup_dir}" || -L "${backup_dir}" ) ]]; then
      echo "Refusing existing Skill backup path: ${backup_dir}" >&2
      exit 1
    fi
  done

  for key in "${project_skills[@]}"; do
    target_dir="${TARGET_ROOT}/${key}"
    backup_dir="${BACKUP_ROOT}/${key}-${TIMESTAMP}"
    [[ -e "${target_dir}" ]] || continue
    echo "==> clear ${key}"
    echo "    move to backup: ${backup_dir}"
    if [[ "${DRY_RUN}" == "false" ]]; then
      mv "${target_dir}" "${backup_dir}"
    fi
  done
}

retire_replaced_skill() {
  local retired="$1"
  local replacement="$2"
  local key replacement_selected=false
  for key in "${selected[@]}"; do
    if [[ "${key}" == "${replacement}" ]]; then
      replacement_selected=true
      break
    fi
  done
  if [[ "${replacement_selected}" == "false" ]]; then
    return 0
  fi

  local target_dir="${TARGET_ROOT}/${retired}"
  local backup_dir="${BACKUP_ROOT}/${retired}-${TIMESTAMP}"
  if [[ ! -d "${target_dir}" ]]; then
    return 0
  fi

  echo "==> retire ${retired}"
  if [[ "${DRY_RUN}" == "true" ]]; then
    echo "    would move: ${target_dir}"
    echo "    to backup: ${backup_dir}"
    return 0
  fi
  if [[ -e "${backup_dir}" || -L "${backup_dir}" ]]; then
    echo "Retirement backup already exists: ${backup_dir}" >&2
    exit 1
  fi
  mv "${target_dir}" "${backup_dir}"
  test ! -e "${target_dir}"
  test -f "${backup_dir}/SKILL.md"
  echo "    backup: ${backup_dir}"
}

if [[ "${OVERWRITE}" == "true" ]]; then
  clear_project_skills
fi

for key in "${selected[@]}"; do
  sync_one "${key}"
  echo
done

if [[ "${WITH_AGENTS}" == "true" ]]; then
  sync_agent_profiles
  echo
fi

if [[ "${OVERWRITE}" == "false" ]]; then
  for mapping in "${SKILL_REPLACEMENTS[@]}"; do
    retire_replaced_skill "${mapping%%:*}" "${mapping#*:}"
  done
fi

if [[ "${TARGET}" == "claude" ]]; then
  echo "Done. Restart Claude Code or open a new session if skill metadata does not refresh immediately."
elif [[ "${TARGET}" == "antigravity" ]]; then
  echo "Done. Restart Antigravity or open a new session if skill metadata does not refresh immediately."
else
  echo "Done. Restart Codex or open a new session if skill metadata does not refresh immediately."
fi
exit 0
}
