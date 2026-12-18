import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
