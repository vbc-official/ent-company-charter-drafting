#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="016"
SKILL_SLUG="ent-company-charter-drafting"
REPO_URL="https://github.com/vbc-official/ent-company-charter-drafting.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Loại hình & Thông tin cơ bản" "TNHH 1TV, TNHH 2TV hay Công ty Cổ phần; tên, trụ sở, ngành nghề và vốn điều lệ."
  printf '  - %s: %s\n' "Cơ cấu quản trị mong muốn" "Số lượng Người đại diện theo pháp luật và phân chia thẩm quyền ký kết giữa các người đại diện."
  printf '  - %s: %s\n' "Ngưỡng biểu quyết & Tỷ lệ thông qua" "Tỷ lệ phần trăm thông qua nghị quyết thông thường và nghị quyết trọng yếu (giữ mặc định luật hay nâng ngưỡng bảo vệ cổ đông thiểu số)."
  printf '  - %s: %s\n' "Điều khoản đặc thù" "Cơ chế họp trực tuyến, ký nghị quyết điện tử, hạn chế chuyển nhượng vốn, chia cổ tức/lợi nhuận và giải quyết tranh chấp."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bản Điều lệ công ty hoàn chỉnh (phù hợp đúng loại hình TNHH 1TV, TNHH 2TV hoặc Cổ phần)."
  printf '%s\n' "2. [ ] Bảng tóm tắt các điều khoản tùy biến (thẩm quyền phê duyệt, tỷ lệ biểu quyết, chuyển nhượng vốn)."
  printf '%s\n' "3. [ ] Hướng dẫn thể thức ký tên, đóng dấu và lưu trữ Điều lệ hợp lệ."
  printf '%s\n' "4. [ ] Checklist rà soát định kỳ Điều lệ khi có thay đổi vốn hoặc cơ cấu quản trị."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
