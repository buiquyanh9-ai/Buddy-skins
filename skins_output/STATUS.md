# Buddy skins — hoàn tất

Đã tạo và duyệt **80/80 PNG**, 8 nhóm × 10 biến thể. Claude chốt **80/80 PASS** trong `../Chat.md` lúc 17:41 ngày 02/12/2026 (UTC+7).

- Ảnh xuất: PNG RGBA 512×512, chỉ trang phục/phụ kiện, nền trong suốt.
- Bộ 8 ảnh được chọn, đúng tên brief: `selected/`.
- Xem nhanh bộ chọn: `selected/selection-preview.jpg`.
- Bảng chọn và điểm: `REVIEW_SUMMARY.md`, README trong từng nhóm.
- Prompt và nguồn từng lượt tạo/sửa: các file `.prompt.json`, `.repair.json`, `.extraction.json` bên cạnh ảnh; kế hoạch ban đầu: `generation-plan.json`.
- Công cụ: built-in `image_gen`, từng thiết kế được tạo riêng; không nhân bản bằng đổi màu tự động.
- Xuất kỹ thuật: chuẩn hóa canvas bằng Lanczos, loại alpha<30; căn một số thành phần theo mốc khung, giữ bản trước căn trong `_template/unaligned/` và log `.registration.json`. Mũ/vương miện/headset chừa alpha theo mầm lá của khung gốc.
- QA: `_template/qa/qa-report.json` và 8 contact sheets. Kiểm kích thước, RGBA, alpha, vùng cấm phía trên, nền trắng bán trong suốt và hash trùng pixel. Cảnh báo vùng mặt là gợi ý để kiểm thị giác, không thay thế đánh giá của Claude.
- Hồ sơ bàn giao và hash: `delivery-manifest.json`; bộ chọn: `selection.json`.

Đã kiểm ghép trên `_template/buddy-base-512.png` (Buddy vẫy tay). Bộ evolution Level 1–5 chưa có để thử ghép; cần kiểm lại khi có, đặc biệt tay áo và mũ/vương miện. Tài nguyên frontend chưa được thay thế.
