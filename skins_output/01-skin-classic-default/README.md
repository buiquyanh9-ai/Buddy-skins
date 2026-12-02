# Mặc định Buddy (Lv.1)

- **Tên file cuối cùng (bản được chọn):** `skin-classic-default.png` → copy vào `frontend/public/assets/buddy/skins/`
- **Chủ đề:** Khăn quàng cổ xanh nhẹ (hoặc phụ kiện tối giản) — diện mạo nguyên bản.
- **Biến thể trong folder:** `skin-classic-default-v01.png` … `skin-classic-default-v10.png` (tối thiểu 10, không giống hệt nhau)
- **Yêu cầu:** PNG 512×512 nền trong suốt, CHỈ có trang phục/phụ kiện (không vẽ thân Buddy), khớp khung `../_template/buddy-base-512.png`.

## Bảng chấm điểm (Claude)

| Biến thể | Điểm /10 | Trạng thái | Nhận xét |
|---|---|---|---|
| v01 | 7.5 | PASS | Khăn ôm đúng đường nối đầu–thân, không che mặt, có đường may. Còn ~818 px alpha mờ (1–29) rải rác (bóng ma thân Buddy) → cần clean. Màu hơi trùng thân, có thể tăng tương phản. |
| v02 | 8.0 | PASS | Viền kem tạo tương phản tốt, nơ chính giữa cân đối, đúng vị trí cổ. Vẫn còn 992 px alpha mờ cần clean. |
| v03 | 8.0 | PASS | Bandana tam giác + lá thêu chi tiết cao, nút thắt lệch phải tự nhiên. Màu sage vẫn sát màu thân → nên có bản tương phản mạnh hơn. 1058 px alpha mờ. |
| v04 | 8.5 | PASS | Khăn len gân emerald: tương phản tốt nhất tới giờ, vân len rất chi tiết. Hơi hẹp so với thân (x164–347) → nhìn như đeo phía trước hơn là quấn quanh cổ. Alpha sạch. |
| v05 | 7.5 | PASS | Vòng satin + nơ đá ngọc sang, chất liệu bóng đẹp. Màu celadon nhạt vẫn chìm vào thân; nơ hơi nhỏ ở kích thước avatar. Alpha sạch. |
| v06 | 8.0 | PASS | Khăn linen xanh rừng viền vỏ sò, nơ to rõ, tương phản tốt. |
| v07 | 7.0 | PASS (sửa lần 1) | Đã hạ xuống y≥303, mặt thông thoáng. Vòng trong phía sau hơi lộ như chiếc nhẫn nổi; màu sage chìm. Bản ban đầu 6.0 FAIL do che cằm. |
| v08 | 8.5 | PASS | Khăn cotton trắng viền chỉ xanh: tương phản mạnh nhất, dễ đọc ở cỡ avatar, đúng tinh thần "tối giản". |
| v09 | 8.0 | PASS | Dây bện olive + khóa lá, chất liệu khác biệt rõ. Hơi tràn mép trái (x138) nhưng vẫn hợp lý. |
| v10 | 8.0 | PASS | Cravat teal + ghim vàng, màu khác biệt rõ với cả folder, nơ gọn. |

**Đề xuất bản chọn cuối (Claude):** v08 (ưu tiên) hoặc v04 — tương phản tốt nhất, đọc rõ ở kích thước nhỏ.
