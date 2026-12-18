#!/usr/bin/env python3
"""Python runner and input validator for ent-company-charter-drafting."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "016",
  "slug": "ent-company-charter-drafting",
  "title": "Soạn thảo Điều lệ công ty chuẩn Luật Doanh nghiệp",
  "description": "Hướng dẫn soạn thảo và rà soát Điều lệ công ty (cho Công ty TNHH 1TV, TNHH 2TV và Công ty Cổ phần) chuẩn Luật Doanh nghiệp 2020, tùy biến các điều khoản quản trị, tỷ lệ biểu quyết, chuyển nhượng vốn và giải quyết bế tắc.",
  "category": "Pháp lý Doanh nghiệp & Đăng ký Kinh doanh",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Loại hình & Thông tin cơ bản",
      "detail": "TNHH 1TV, TNHH 2TV hay Công ty Cổ phần; tên, trụ sở, ngành nghề và vốn điều lệ."
    },
    {
      "field": "Cơ cấu quản trị mong muốn",
      "detail": "Số lượng Người đại diện theo pháp luật và phân chia thẩm quyền ký kết giữa các người đại diện."
    },
    {
      "field": "Ngưỡng biểu quyết & Tỷ lệ thông qua",
      "detail": "Tỷ lệ phần trăm thông qua nghị quyết thông thường và nghị quyết trọng yếu (giữ mặc định luật hay nâng ngưỡng bảo vệ cổ đông thiểu số)."
    },
    {
      "field": "Điều khoản đặc thù",
      "detail": "Cơ chế họp trực tuyến, ký nghị quyết điện tử, hạn chế chuyển nhượng vốn, chia cổ tức/lợi nhuận và giải quyết tranh chấp."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra các nội dung bắt buộc theo Điều 24 Luật Doanh nghiệp",
      "actions": [
        "Đảm bảo đầy đủ 10 nhóm nội dung bắt buộc: tên/trụ sở, ngành nghề, vốn điều lệ, thông tin chủ sở hữu/thành viên/cổ đông sáng lập, quyền nghĩa vụ, cơ cấu quản lý, người đại diện, thể thức thông qua quyết định, nguyên tắc giải quyết tranh chấp, sửa đổi bổ sung và giải thể.",
        "Loại bỏ các điều khoản mâu thuẫn trực tiếp với quy định cứng của Luật Doanh nghiệp."
      ]
    },
    {
      "stepTitle": "Thiết kế phân quyền giữa Chủ sở hữu/ĐHĐCĐ, HĐTV/HĐQT và Giám đốc",
      "actions": [
        "Quy định rõ hạn mức giao dịch (ví dụ: giá trị hợp đồng vay, mua bán tài sản >= X% tổng tài sản) thuộc thẩm quyền phê duyệt của từng cấp.",
        "Phân định rạch ròi quyền hạn của từng Người đại diện theo pháp luật nếu công ty có từ 02 người đại diện trở lên."
      ]
    },
    {
      "stepTitle": "Tùy biến tỷ lệ dự họp, tỷ lệ biểu quyết và họp trực tuyến",
      "actions": [
        "Thiết lập tỷ lệ điều kiện tiến hành họp và tỷ lệ thông qua nghị quyết (cao hơn hoặc theo luật định) cho các quyết định sống còn như tăng vốn, bán tài sản lớn, M&A.",
        "Bổ sung điều khoản cho phép họp và biểu quyết qua hội nghị trực tuyến, bỏ phiếu điện tử hoặc lấy ý kiến bằng văn bản."
      ]
    },
    {
      "stepTitle": "Cài đặt cơ chế bảo vệ vốn và giải quyết bế tắc (Deadlock)",
      "actions": [
        "Quy định rõ quy trình chào bán ưu tiên khi chuyển nhượng vốn và cách xác định giá chuyển nhượng hợp lý.",
        "Thiết kế cơ chế giải quyết bế tắc (hòa giải nội bộ, trung gian hoặc quyền mua/bán bắt buộc) khi các bên nắm giữ tỷ lệ 50-50 hoặc có quyền phủ quyết."
      ]
    },
    {
      "stepTitle": "Hoàn thiện thể thức ký kết và lưu trữ Điều lệ",
      "actions": [
        "Kiểm tra đúng chủ thể phải ký vào Điều lệ (Chủ sở hữu/Người đại diện đối với TNHH 1TV; tất cả thành viên đối với TNHH 2TV; Cổ đông sáng lập đối với CTCP khi thành lập).",
        "Đóng dấu giáp lai (nếu sửa đổi bổ sung trong quá trình hoạt động) và lưu bản gốc tại trụ sở chính."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc 'Nếu Điều lệ không có quy định khác': Luật Doanh nghiệp có nhiều điều khoản mở cho phép Điều lệ quy định tỷ lệ cao hơn hoặc quy trình linh hoạt hơn (ví dụ: tỷ lệ thông qua nghị quyết, thể thức triệu tập họp rút gọn, số lượng người đại diện).",
    "Mặc định tỷ lệ biểu quyết (nếu Điều lệ không quy định khác): TNHH 2TV (65% và 75% tại Điều 59); Công ty Cổ phần ĐHĐCĐ (> 50% và >= 65% tại Điều 148).",
    "Nguyên tắc phân tách Người đại diện: Nếu có nhiều người đại diện nhưng Điều lệ không quy định rõ phạm vi quyền hạn của từng người thì mỗi người đều là đại diện đủ thẩm quyền trước bên thứ ba."
  ],
  "pitfalls": [
    "Dùng mẫu Điều lệ tải trên mạng không sửa đổi phần phân quyền người đại diện, dẫn đến khi có 2 người đại diện xảy ra xung đột ký hợp đồng.",
    "Ghi tỷ lệ biểu quyết quá thấp (trái mức tối thiểu của luật) khiến điều khoản bị vô hiệu.",
    "Không quy định cơ chế họp trực tuyến và lấy ý kiến bằng văn bản khiến công ty gặp khó khăn khi thành viên/cổ đông ở nước ngoài."
  ],
  "checklist": [
    "Bản Điều lệ công ty hoàn chỉnh (phù hợp đúng loại hình TNHH 1TV, TNHH 2TV hoặc Cổ phần).",
    "Bảng tóm tắt các điều khoản tùy biến (thẩm quyền phê duyệt, tỷ lệ biểu quyết, chuyển nhượng vốn).",
    "Hướng dẫn thể thức ký tên, đóng dấu và lưu trữ Điều lệ hợp lệ.",
    "Checklist rà soát định kỳ Điều lệ khi có thay đổi vốn hoặc cơ cấu quản trị."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
