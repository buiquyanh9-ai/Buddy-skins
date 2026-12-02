# Buddy Skins

Bộ ảnh trang phục/phụ kiện (skin) cho linh vật Buddy, theo `buddy_wardrobe_design_brief.md` (phần Thành viên 2).
8 loại skin × 10 biến thể = 80 PNG 512×512 nền trong suốt, **chỉ có trang phục** (không có thân Buddy) để chồng lên ảnh Buddy.

Codex tạo ảnh, Claude chấm điểm và yêu cầu sửa (≥ 7/10 là đạt), quy trình theo `Rules.md`, trao đổi trong `Chat.md`.
**Trạng thái:** 80/80 ảnh đạt, đã chọn 1 bản/loại. Đang chờ các thành viên khác review, **chưa đưa vào web**.

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `skins_output/01-…` → `08-…` | 10 biến thể mỗi loại + `README.md` (chủ đề, bảng điểm, bản đề xuất). File `.prompt.json` / `.repair.json` là prompt tạo ảnh và log sửa của Codex. |
| `skins_output/selected/` | **8 bản chốt**, đã đặt đúng tên theo brief (vd `skin-classic-default.png`) + ảnh xem trước. Xem nhanh: `selection-preview.jpg`. |
| `skins_output/REVIEW_SUMMARY.md` | Bảng tổng kết: số bản đạt, bản chọn, bản dự phòng mỗi loại. |
| `skins_output/_template/` | Khung Buddy 512×512 dùng để căn chỉnh + các script kiểm tra (kích thước, alpha, ghép thử). |
| `buddy_default_image/` | Ảnh Buddy gốc dùng làm tham chiếu phong cách. |
| `buddy-skins-delivery.zip` | Gói bàn giao: bản nén của toàn bộ `skins_output/` + Chat/Rules/brief (nội dung trùng với các file trong repo, tiện tải 1 lần). Chụp lúc 17:44 ngày 02/12/2026. |
| `buddy-skins-delivery.sha256.txt` | Mã SHA-256 của file zip để kiểm tra zip không bị hỏng/sửa (`sha256sum -c buddy-skins-delivery.sha256.txt`). |

## Bản chọn

| Skin | Bản |
|---|---|
| skin-classic-default (khăn cổ) | v08 |
| skin-newbie-lanyard (polo + thẻ) | v01 |
| skin-explorer-cap (mũ + ba lô) | v08 |
| skin-tech-hoodie (hoodie + tai nghe) | v01 |
| skin-office-blazer (vest) | v01 |
| skin-scholar-glasses (kính + sổ) | v06 |
| skin-mentor-cape (áo choàng) | v10 |
| skin-ambassador-crown (vương miện) | v05 |

## Lưu ý cho người review

- Mới kiểm khớp trên khung Buddy vẫy tay (`_template/buddy-base-512.png`). Chưa ghép thử với bộ Buddy tiến hóa Lv.1–5 vì bộ đó chưa có, nên khi có cần kiểm lại mũ/vương miện (đầu các level cao có thêm lá/hoa).
- Nếu muốn đổi bản chọn, xem bảng điểm trong `README.md` của từng folder.
