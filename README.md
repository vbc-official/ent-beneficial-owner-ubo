# Kê khai thông tin Chủ sở hữu hưởng lợi (UBO)

> **Nhóm chuyên môn:** Pháp lý Doanh nghiệp & Đăng ký Kinh doanh | **Kho độc lập:** `vbc-official/ent-beneficial-owner-ubo` | **Giấy phép:** MIT

Hướng dẫn xác định, lập danh sách và kê khai thông tin Chủ sở hữu hưởng lợi (Ultimate Beneficial Owner - UBO) của doanh nghiệp khi thành lập mới hoặc khi có thay đổi theo quy định pháp luật doanh nghiệp cập nhật.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Kê khai thông tin Chủ sở hữu hưởng lợi (UBO)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Thành lập doanh nghiệp mới và cần kê khai Danh sách Chủ sở hữu hưởng lợi (UBO) nộp kèm hồ sơ đăng ký.
- Doanh nghiệp đã thành lập trước đây cần bổ sung thông tin UBO hoặc cập nhật khi có thay đổi cổ đông/thành viên nắm quyền chi phối.
- Cần phân tích cấu trúc sở hữu nhiều tầng (công ty mẹ - công ty con) để tìm ra cá nhân cuối cùng là Chủ sở hữu hưởng lợi.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ent-beneficial-owner-ubo` để thực hiện: Kê khai thông tin Chủ sở hữu hưởng lợi (UBO)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Kê khai thông tin Chủ sở hữu hưởng lợi (UBO)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Kê khai thông tin Chủ sở hữu hưởng lợi (UBO)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Doanh nghiệp số 59/2020/QH14 và Luật sửa đổi, bổ sung một số điều của Luật Doanh nghiệp (bổ sung khái niệm và nghĩa vụ kê khai, lưu giữ thông tin Chủ sở hữu hưởng lợi).
- Luật Phòng, chống rửa tiền số 14/2022/QH15 và Nghị định 19/2023/NĐ-CP (tiêu chí xác định chủ sở hữu hưởng lợi).
- Nghị định hướng dẫn về đăng ký doanh nghiệp hiện hành (biểu mẫu kê khai thông tin UBO).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Sơ đồ sở hữu doanh nghiệp** | Danh sách toàn bộ thành viên/cổ đông trực tiếp và sơ đồ chuỗi sở hữu gián tiếp qua các pháp nhân (nếu có). |
| **Tỷ lệ vốn góp & Quyền biểu quyết** | Tỷ lệ nắm giữ vốn điều lệ hoặc tỷ lệ cổ phần có quyền biểu quyết của từng cá nhân/tổ chức. |
| **Quyền chi phối đặc biệt** | Thông tin về cá nhân có quyền bổ nhiệm, bãi nhiệm đa số thành viên HĐQT, Giám đốc/TGĐ hoặc sửa đổi Điều lệ. |
| **Thông tin định danh cá nhân UBO** | Họ tên, ngày sinh, quốc tịch, dân tộc, giới tính, số CCCD/Hộ chiếu, địa chỉ liên lạc và tỷ lệ sở hữu/chi phối. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Sơ đồ sở hữu doanh nghiệp": "<Danh sách toàn bộ thành viên/cổ đông trực tiếp v>",
  "Tỷ lệ vốn góp & Quyền biểu quyết": "<Tỷ lệ nắm giữ vốn điều lệ hoặc tỷ lệ cổ phần có >",
  "Quyền chi phối đặc biệt": "<Thông tin về cá nhân có quyền bổ nhiệm, bãi nhiệ>",
  "Thông tin định danh cá nhân UBO": "<Họ tên, ngày sinh, quốc tịch, dân tộc, giới tính>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Truy vết chuỗi sở hữu trực tiếp và gián tiếp
  - Liệt kê tất cả cá nhân trực tiếp sở hữu từ 25% vốn điều lệ hoặc 25% tổng số cổ phần có quyền biểu quyết trở lên.
  - Truy vết qua các tầng công ty mẹ (sở hữu chéo/sở hữu gián tiếp) để tính tỷ lệ sở hữu quy đổi của từng cá nhân cuối cùng.

### Bước 2: Xác định UBO theo tiêu chí quyền chi phối (nếu không ai đạt 25%)
  - Kiểm tra cá nhân có quyền chi phối việc thông qua ít nhất một trong các vấn đề: bổ nhiệm/miễn nhiệm đa số thành viên HĐQT, Chủ tịch HĐQT/HĐTV, Giám đốc/TGĐ, sửa đổi Điều lệ hoặc tổ chức lại doanh nghiệp.
  - Ghi nhận rõ căn cứ xác định UBO (sở hữu vốn trực tiếp, sở hữu gián tiếp, hay quyền chi phối).

### Bước 3: Thu thập thông tin định danh và lập Danh sách UBO
  - Thu thập bản sao hợp lệ giấy tờ pháp lý và thông tin liên lạc của các cá nhân được xác định là UBO.
  - Điền đầy đủ thông tin vào mẫu Danh sách Chủ sở hữu hưởng lợi của doanh nghiệp.

### Bước 4: Nộp kê khai với Cơ quan Đăng ký kinh doanh
  - Nộp kèm Danh sách UBO trong hồ sơ thành lập mới hoặc nộp thông báo cập nhật thông tin UBO trong thời hạn luật định khi có thay đổi.
  - Kiểm tra lại thông tin đã ghi nhận trên hệ thống đăng ký doanh nghiệp quốc gia.

### Bước 5: Lưu giữ hồ sơ UBO tại trụ sở chính
  - Lưu trữ Danh sách UBO và tài liệu chứng minh chuỗi sở hữu tại trụ sở chính (bản giấy hoặc bản điện tử) theo nghĩa vụ lưu giữ của doanh nghiệp.
  - Thiết lập cơ chế rà soát định kỳ mỗi khi có biến động cổ đông, thành viên hoặc thỏa thuận cổ đông.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Ngưỡng sở hữu UBO phổ biến: Cá nhân sở hữu trực tiếp hoặc gián tiếp từ 25% trở lên vốn điều lệ hoặc từ 25% trở lên tổng số cổ phần có quyền biểu quyết của doanh nghiệp.
- Công thức tính sở hữu gián tiếp: Tỷ lệ gián tiếp = Tỷ lệ sở hữu tại Công ty Mẹ x Tỷ lệ Công ty Mẹ sở hữu tại Công ty Con (áp dụng cộng dồn nếu cá nhân nắm qua nhiều nhánh).
- Thời hạn thông báo thay đổi UBO: Thực hiện thông báo cho Cơ quan ĐKKD trong vòng 10 ngày kể từ ngày có thay đổi thông tin UBO.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Kê khai tên một Pháp nhân (công ty mẹ) vào mục Chủ sở hữu hưởng lợi thay vì truy vết đến Cá nhân cuối cùng.
- [!] Bỏ sót cá nhân nắm dưới 25% vốn nhưng lại nắm quyền phủ quyết hoặc quyền bổ nhiệm ban điều hành theo Thỏa thuận cổ đông/Điều lệ.
- [!] Không cập nhật thông tin UBO khi công ty mẹ ở nước ngoài thay đổi cổ đông chi phối.

### Checklist đầu ra bắt buộc
- [ ] Sơ đồ phân tích cấu trúc sở hữu trực tiếp - gián tiếp và xác định UBO.
- [ ] Danh sách Chủ sở hữu hưởng lợi của doanh nghiệp theo mẫu chuẩn.
- [ ] Thông báo cập nhật thông tin UBO nộp Cơ quan Đăng ký kinh doanh (nếu cập nhật bổ sung).
- [ ] Checklist lưu trữ hồ sơ UBO tại trụ sở chính phục vụ thanh tra, kiểm tra.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ent-beneficial-owner-ubo.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ent-beneficial-owner-ubo` (Windows) hoặc `~/.gemini/config/plugins/ent-beneficial-owner-ubo` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ent-beneficial-owner-ubo/` vào `.agents/skills/ent-beneficial-owner-ubo` hoặc `.claude/skills/ent-beneficial-owner-ubo`.

### Cấu trúc tệp trong Repository
```text
ent-beneficial-owner-ubo/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ent-beneficial-owner-ubo/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
