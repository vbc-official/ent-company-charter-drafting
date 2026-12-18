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
