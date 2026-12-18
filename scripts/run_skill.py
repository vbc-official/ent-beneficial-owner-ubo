#!/usr/bin/env python3
"""Python runner and input validator for ent-beneficial-owner-ubo."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "011",
  "slug": "ent-beneficial-owner-ubo",
  "title": "Kê khai thông tin Chủ sở hữu hưởng lợi (UBO)",
  "description": "Hướng dẫn xác định, lập danh sách và kê khai thông tin Chủ sở hữu hưởng lợi (Ultimate Beneficial Owner - UBO) của doanh nghiệp khi thành lập mới hoặc khi có thay đổi theo quy định pháp luật doanh nghiệp cập nhật.",
  "category": "Pháp lý Doanh nghiệp & Đăng ký Kinh doanh",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Sơ đồ sở hữu doanh nghiệp",
      "detail": "Danh sách toàn bộ thành viên/cổ đông trực tiếp và sơ đồ chuỗi sở hữu gián tiếp qua các pháp nhân (nếu có)."
    },
    {
      "field": "Tỷ lệ vốn góp & Quyền biểu quyết",
      "detail": "Tỷ lệ nắm giữ vốn điều lệ hoặc tỷ lệ cổ phần có quyền biểu quyết của từng cá nhân/tổ chức."
    },
    {
      "field": "Quyền chi phối đặc biệt",
      "detail": "Thông tin về cá nhân có quyền bổ nhiệm, bãi nhiệm đa số thành viên HĐQT, Giám đốc/TGĐ hoặc sửa đổi Điều lệ."
    },
    {
      "field": "Thông tin định danh cá nhân UBO",
      "detail": "Họ tên, ngày sinh, quốc tịch, dân tộc, giới tính, số CCCD/Hộ chiếu, địa chỉ liên lạc và tỷ lệ sở hữu/chi phối."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Truy vết chuỗi sở hữu trực tiếp và gián tiếp",
      "actions": [
        "Liệt kê tất cả cá nhân trực tiếp sở hữu từ 25% vốn điều lệ hoặc 25% tổng số cổ phần có quyền biểu quyết trở lên.",
        "Truy vết qua các tầng công ty mẹ (sở hữu chéo/sở hữu gián tiếp) để tính tỷ lệ sở hữu quy đổi của từng cá nhân cuối cùng."
      ]
    },
    {
      "stepTitle": "Xác định UBO theo tiêu chí quyền chi phối (nếu không ai đạt 25%)",
      "actions": [
        "Kiểm tra cá nhân có quyền chi phối việc thông qua ít nhất một trong các vấn đề: bổ nhiệm/miễn nhiệm đa số thành viên HĐQT, Chủ tịch HĐQT/HĐTV, Giám đốc/TGĐ, sửa đổi Điều lệ hoặc tổ chức lại doanh nghiệp.",
        "Ghi nhận rõ căn cứ xác định UBO (sở hữu vốn trực tiếp, sở hữu gián tiếp, hay quyền chi phối)."
      ]
    },
    {
      "stepTitle": "Thu thập thông tin định danh và lập Danh sách UBO",
      "actions": [
        "Thu thập bản sao hợp lệ giấy tờ pháp lý và thông tin liên lạc của các cá nhân được xác định là UBO.",
        "Điền đầy đủ thông tin vào mẫu Danh sách Chủ sở hữu hưởng lợi của doanh nghiệp."
      ]
    },
    {
      "stepTitle": "Nộp kê khai với Cơ quan Đăng ký kinh doanh",
      "actions": [
        "Nộp kèm Danh sách UBO trong hồ sơ thành lập mới hoặc nộp thông báo cập nhật thông tin UBO trong thời hạn luật định khi có thay đổi.",
        "Kiểm tra lại thông tin đã ghi nhận trên hệ thống đăng ký doanh nghiệp quốc gia."
      ]
    },
    {
      "stepTitle": "Lưu giữ hồ sơ UBO tại trụ sở chính",
      "actions": [
        "Lưu trữ Danh sách UBO và tài liệu chứng minh chuỗi sở hữu tại trụ sở chính (bản giấy hoặc bản điện tử) theo nghĩa vụ lưu giữ của doanh nghiệp.",
        "Thiết lập cơ chế rà soát định kỳ mỗi khi có biến động cổ đông, thành viên hoặc thỏa thuận cổ đông."
      ]
    }
  ],
  "rules": [
    "Ngưỡng sở hữu UBO phổ biến: Cá nhân sở hữu trực tiếp hoặc gián tiếp từ 25% trở lên vốn điều lệ hoặc từ 25% trở lên tổng số cổ phần có quyền biểu quyết của doanh nghiệp.",
    "Công thức tính sở hữu gián tiếp: Tỷ lệ gián tiếp = Tỷ lệ sở hữu tại Công ty Mẹ x Tỷ lệ Công ty Mẹ sở hữu tại Công ty Con (áp dụng cộng dồn nếu cá nhân nắm qua nhiều nhánh).",
    "Thời hạn thông báo thay đổi UBO: Thực hiện thông báo cho Cơ quan ĐKKD trong vòng 10 ngày kể từ ngày có thay đổi thông tin UBO."
  ],
  "pitfalls": [
    "Kê khai tên một Pháp nhân (công ty mẹ) vào mục Chủ sở hữu hưởng lợi thay vì truy vết đến Cá nhân cuối cùng.",
    "Bỏ sót cá nhân nắm dưới 25% vốn nhưng lại nắm quyền phủ quyết hoặc quyền bổ nhiệm ban điều hành theo Thỏa thuận cổ đông/Điều lệ.",
    "Không cập nhật thông tin UBO khi công ty mẹ ở nước ngoài thay đổi cổ đông chi phối."
  ],
  "checklist": [
    "Sơ đồ phân tích cấu trúc sở hữu trực tiếp - gián tiếp và xác định UBO.",
    "Danh sách Chủ sở hữu hưởng lợi của doanh nghiệp theo mẫu chuẩn.",
    "Thông báo cập nhật thông tin UBO nộp Cơ quan Đăng ký kinh doanh (nếu cập nhật bổ sung).",
    "Checklist lưu trữ hồ sơ UBO tại trụ sở chính phục vụ thanh tra, kiểm tra."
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
