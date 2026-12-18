# Soạn thảo Điều lệ công ty chuẩn Luật Doanh nghiệp

> **Nhóm chuyên môn:** Pháp lý Doanh nghiệp & Đăng ký Kinh doanh | **Kho độc lập:** `vbc-official/ent-company-charter-drafting` | **Giấy phép:** MIT

Hướng dẫn soạn thảo và rà soát Điều lệ công ty (cho Công ty TNHH 1TV, TNHH 2TV và Công ty Cổ phần) chuẩn Luật Doanh nghiệp 2020, tùy biến các điều khoản quản trị, tỷ lệ biểu quyết, chuyển nhượng vốn và giải quyết bế tắc.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Soạn thảo Điều lệ công ty chuẩn Luật Doanh nghiệp** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Thành lập doanh nghiệp mới và cần một bản Điều lệ chặt chẽ thay vì dùng mẫu sơ sài chỉ chép lại luật.
- Doanh nghiệp sửa đổi, bổ sung Điều lệ khi thay đổi cơ cấu vốn, thêm người đại diện theo pháp luật hoặc chuyển đổi loại hình.
- Các nhà sáng lập muốn đưa các thỏa thuận cổ đông/thành viên (quyền phủ quyết, chống pha loãng, cơ chế giải quyết deadlock) vào Điều lệ để có hiệu lực pháp lý cao nhất.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ent-company-charter-drafting` để thực hiện: Soạn thảo Điều lệ công ty chuẩn Luật Doanh nghiệp."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Soạn thảo Điều lệ công ty chuẩn Luật Doanh nghiệp."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Soạn thảo Điều lệ công ty chuẩn Luật Doanh nghiệp."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Doanh nghiệp số 59/2020/QH14 (Điều 24 về Nội dung bắt buộc của Điều lệ công ty và các điều khoản cho phép Điều lệ quy định khác).
- Bộ luật Dân sự 2015 (nguyên tắc tự do thỏa thuận không trái pháp luật).
- Thông lệ quản trị công ty tốt (Corporate Governance) dành cho doanh nghiệp Việt Nam và SME.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Loại hình & Thông tin cơ bản** | TNHH 1TV, TNHH 2TV hay Công ty Cổ phần; tên, trụ sở, ngành nghề và vốn điều lệ. |
| **Cơ cấu quản trị mong muốn** | Số lượng Người đại diện theo pháp luật và phân chia thẩm quyền ký kết giữa các người đại diện. |
| **Ngưỡng biểu quyết & Tỷ lệ thông qua** | Tỷ lệ phần trăm thông qua nghị quyết thông thường và nghị quyết trọng yếu (giữ mặc định luật hay nâng ngưỡng bảo vệ cổ đông thiểu số). |
| **Điều khoản đặc thù** | Cơ chế họp trực tuyến, ký nghị quyết điện tử, hạn chế chuyển nhượng vốn, chia cổ tức/lợi nhuận và giải quyết tranh chấp. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Loại hình & Thông tin cơ bản": "<TNHH 1TV, TNHH 2TV hay Công ty Cổ phần; tên, trụ>",
  "Cơ cấu quản trị mong muốn": "<Số lượng Người đại diện theo pháp luật và phân c>",
  "Ngưỡng biểu quyết & Tỷ lệ thông qua": "<Tỷ lệ phần trăm thông qua nghị quyết thông thườn>",
  "Điều khoản đặc thù": "<Cơ chế họp trực tuyến, ký nghị quyết điện tử, hạ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra các nội dung bắt buộc theo Điều 24 Luật Doanh nghiệp
  - Đảm bảo đầy đủ 10 nhóm nội dung bắt buộc: tên/trụ sở, ngành nghề, vốn điều lệ, thông tin chủ sở hữu/thành viên/cổ đông sáng lập, quyền nghĩa vụ, cơ cấu quản lý, người đại diện, thể thức thông qua quyết định, nguyên tắc giải quyết tranh chấp, sửa đổi bổ sung và giải thể.
  - Loại bỏ các điều khoản mâu thuẫn trực tiếp với quy định cứng của Luật Doanh nghiệp.

### Bước 2: Thiết kế phân quyền giữa Chủ sở hữu/ĐHĐCĐ, HĐTV/HĐQT và Giám đốc
  - Quy định rõ hạn mức giao dịch (ví dụ: giá trị hợp đồng vay, mua bán tài sản >= X% tổng tài sản) thuộc thẩm quyền phê duyệt của từng cấp.
  - Phân định rạch ròi quyền hạn của từng Người đại diện theo pháp luật nếu công ty có từ 02 người đại diện trở lên.

### Bước 3: Tùy biến tỷ lệ dự họp, tỷ lệ biểu quyết và họp trực tuyến
  - Thiết lập tỷ lệ điều kiện tiến hành họp và tỷ lệ thông qua nghị quyết (cao hơn hoặc theo luật định) cho các quyết định sống còn như tăng vốn, bán tài sản lớn, M&A.
  - Bổ sung điều khoản cho phép họp và biểu quyết qua hội nghị trực tuyến, bỏ phiếu điện tử hoặc lấy ý kiến bằng văn bản.

### Bước 4: Cài đặt cơ chế bảo vệ vốn và giải quyết bế tắc (Deadlock)
  - Quy định rõ quy trình chào bán ưu tiên khi chuyển nhượng vốn và cách xác định giá chuyển nhượng hợp lý.
  - Thiết kế cơ chế giải quyết bế tắc (hòa giải nội bộ, trung gian hoặc quyền mua/bán bắt buộc) khi các bên nắm giữ tỷ lệ 50-50 hoặc có quyền phủ quyết.

### Bước 5: Hoàn thiện thể thức ký kết và lưu trữ Điều lệ
  - Kiểm tra đúng chủ thể phải ký vào Điều lệ (Chủ sở hữu/Người đại diện đối với TNHH 1TV; tất cả thành viên đối với TNHH 2TV; Cổ đông sáng lập đối với CTCP khi thành lập).
  - Đóng dấu giáp lai (nếu sửa đổi bổ sung trong quá trình hoạt động) và lưu bản gốc tại trụ sở chính.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc 'Nếu Điều lệ không có quy định khác': Luật Doanh nghiệp có nhiều điều khoản mở cho phép Điều lệ quy định tỷ lệ cao hơn hoặc quy trình linh hoạt hơn (ví dụ: tỷ lệ thông qua nghị quyết, thể thức triệu tập họp rút gọn, số lượng người đại diện).
- Mặc định tỷ lệ biểu quyết (nếu Điều lệ không quy định khác): TNHH 2TV (65% và 75% tại Điều 59); Công ty Cổ phần ĐHĐCĐ (> 50% và >= 65% tại Điều 148).
- Nguyên tắc phân tách Người đại diện: Nếu có nhiều người đại diện nhưng Điều lệ không quy định rõ phạm vi quyền hạn của từng người thì mỗi người đều là đại diện đủ thẩm quyền trước bên thứ ba.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Dùng mẫu Điều lệ tải trên mạng không sửa đổi phần phân quyền người đại diện, dẫn đến khi có 2 người đại diện xảy ra xung đột ký hợp đồng.
- [!] Ghi tỷ lệ biểu quyết quá thấp (trái mức tối thiểu của luật) khiến điều khoản bị vô hiệu.
- [!] Không quy định cơ chế họp trực tuyến và lấy ý kiến bằng văn bản khiến công ty gặp khó khăn khi thành viên/cổ đông ở nước ngoài.

### Checklist đầu ra bắt buộc
- [ ] Bản Điều lệ công ty hoàn chỉnh (phù hợp đúng loại hình TNHH 1TV, TNHH 2TV hoặc Cổ phần).
- [ ] Bảng tóm tắt các điều khoản tùy biến (thẩm quyền phê duyệt, tỷ lệ biểu quyết, chuyển nhượng vốn).
- [ ] Hướng dẫn thể thức ký tên, đóng dấu và lưu trữ Điều lệ hợp lệ.
- [ ] Checklist rà soát định kỳ Điều lệ khi có thay đổi vốn hoặc cơ cấu quản trị.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ent-company-charter-drafting.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ent-company-charter-drafting` (Windows) hoặc `~/.gemini/config/plugins/ent-company-charter-drafting` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ent-company-charter-drafting/` vào `.agents/skills/ent-company-charter-drafting` hoặc `.claude/skills/ent-company-charter-drafting`.

### Cấu trúc tệp trong Repository
```text
ent-company-charter-drafting/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ent-company-charter-drafting/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
