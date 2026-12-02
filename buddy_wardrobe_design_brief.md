# 🎨 Yêu Cầu Thiết Kế Hình Ảnh — Buddy Grow-Up & Skins (Giao Việc Cho 2 Thành Viên)

> **Mục tiêu:** Thiết kế bộ hình ảnh cho tính năng **Tiến hóa theo Level (Grow-Up)** và **Tủ trang phục Buddy (Skins)** trên trang `/employee/wardrobe`.  
> **Tích hợp tự động:** Code frontend (`BuddyAvatar.tsx`) và backend (`buddy-wardrobe.json`) đã được cài sẵn. Chỉ cần đặt đúng tên file PNG vào đúng thư mục là web sẽ **tự động hiển thị ngay mà không cần sửa code**.

---

## 1. Quy chuẩn kỹ thuật chung (Cả 2 người bắt buộc thống nhất)

- **Định dạng:** `.png` **nền trong suốt (transparent background)**, không có viền trắng thừa.
- **Kích thước khung hình:** **`512 × 512 px`** *(hoặc `1024 × 1024 px`, tỷ lệ 1:1)*.
- **Phong cách hình ảnh:** 3D dễ thương / minh họa bo tròn đồng bộ với linh vật **Buddy** hiện tại.
  - Tham khảo style sẵn có trong repo:
    - `frontend/public/assets/buddy/buddy-action-atlas-3d-v2-transparent.png`
    - `frontend/public/assets/buddy/xp-ranking/buddy-first-place.png`
- **Quy tắc căn khung để ghép lớp khớp 100%:**
  - Nhân vật Buddy đứng **chính diện (front-facing)**, căn giữa theo trục dọc (`center X`).
  - Bàn chân cách mép dưới khoảng **10%** (~50px trên khung 512px).
  - Đỉnh đầu cách mép trên khoảng **18–22%** (~95–110px trên khung 512px) để đủ chỗ cho mầm lá, mũ hoặc vương miện.
- **Cách phối hợp giữa 2 người:**
  1. **Người 1** dựng trước bản khung vị trí chuẩn (đầu – cổ – vai – thân – tay – chân) trên canvas `512 × 512 px` rồi gửi file mẫu (`.psd` / `.fig` / `.png` mờ) cho **Người 2**.
  2. **Người 2** vẽ các bộ trang phục/phụ kiện đè đúng lên vị trí khung đó rồi **ẩn layer nhân vật Buddy** trước khi xuất PNG trong suốt.

---

## 2. Phân công công việc

### 👤 Thành viên 1 — Bộ 5 hình **Buddy Grow-Up (Tiến hóa theo Level 1 → 5)**

- **Thư mục lưu file:** `frontend/public/assets/buddy/evolution/`
- **Số lượng:** **5 file PNG** (nhân vật Buddy nguyên hình, không mặc quần áo cầu kỳ để chồng được trang phục của Thành viên 2 lên trên; thể hiện sự lớn lên qua chồi lá, tán hoa, thần thái và vầng sáng).

| Level | Mốc XP | Tên file bắt buộc | Tên giai đoạn | Mô tả chi tiết hình vẽ |
| :---: | :---: | :--- | :--- | :--- |
| **Lv.1** | `0 XP` | `buddy-level-1-mam-non.png` | **Mầm Non Khởi Hành** | Buddy nhỏ nhắn, má hồng đáng yêu, trên đầu có **1 mầm lá non mới nhú**, biểu cảm háo hức ngày đầu đi làm. |
| **Lv.2** | `100 XP` | `buddy-level-2-choi-xanh.png` | **Chồi Xanh Khám Phá** | Buddy cao lớn hơn nhẹ, trên đầu bung **2 lá xanh tươi**, dáng đứng năng động, ánh mắt tò mò khám phá. |
| **Lv.3** | `250 XP` | `buddy-level-3-cay-non.png` | **Cây Non Tin Cậy** | Buddy cứng cáp hơn, chùm **3 lá xanh + 1 nụ hoa nhỏ** trên đầu, tư thế tự tin, thân thiện. |
| **Lv.4** | `500 XP` | `buddy-level-4-tan-la.png` | **Tán Lá Chuyên Gia** | Buddy trưởng thành, **hoa nở rộ + tán lá đầy đặn**, có **hào quang xanh ngọc dịu** xung quanh. |
| **Lv.5** | `900 XP` | `buddy-level-5-dai-su.png` | **Đại Sứ Buddy Toàn Năng** | Hình thái tiến hóa tối thượng: tán lá óng ánh, hoa nở đẹp nhất kèm **vầng sáng vàng lấp lánh (sparkle/aura)** phía sau. |

---

### 👤 Thành viên 2 — Bộ 8 hình **Buddy Skins (Trang phục & Phụ kiện để mặc)**

- **Thư mục lưu file:** `frontend/public/assets/buddy/skins/`
- **Số lượng:** **8 file PNG trong suốt** (chỉ chứa phần **trang phục / phụ kiện** trên cùng canvas `512 × 512 px`, **không vẽ lại thân Buddy** để khi web chồng lên cả 5 cấp Grow-Up đều khớp đẹp).

| Mở khóa | Tên file bắt buộc | Tên trang phục | Mô tả trang phục / phụ kiện |
| :---: | :--- | :--- | :--- |
| **Lv.1** | `skin-classic-default.png` | **Mặc định Buddy** | *(Tùy chọn)* Có thể vẽ 1 chiếc khăn cổ xanh nhẹ hoặc để dạng tối giản làm diện mạo nguyên bản. |
| **Lv.1** | `skin-newbie-lanyard.png` | **Áo Polo & Thẻ Tân Binh** | Áo polo đồng phục xanh lá/trắng gọn gàng + **dây đeo thẻ nhân viên** trước ngực. |
| **Lv.2** | `skin-explorer-cap.png` | **Mũ Khám Phá & Ba Lô** | Mũ lưỡi trai xanh dương đội hơi lệch (chừa khoảng cho mầm lá) + quai **ba lô** đeo vai. |
| **Lv.2** | `skin-tech-hoodie.png` | **Hoodie Công Nghệ & Tai Nghe** | Áo hoodie xanh tím phong cách kỹ thuật + **tai nghe chụp tai** đeo cổ hoặc trên tai. |
| **Lv.3** | `skin-office-blazer.png` | **Vest Công Sở Chuyên Nghiệp** | Bộ vest xanh navy / xám đậm cài nút gọn gàng + cà vạt hoặc nơ cổ thanh lịch. |
| **Lv.3** | `skin-scholar-glasses.png` | **Kính Tri Thức & Sổ Chính Sách** | **Kính gọng tròn** dễ thương + cầm/đeo **cuốn sổ tay chính sách** màu tím/xanh. |
| **Lv.4** | `skin-mentor-cape.png` | **Áo Choàng Chuyên Gia** | Áo choàng xanh ngọc bay nhẹ sau vai + **huy hiệu sao bạc** cài ngực. |
| **Lv.5** | `skin-ambassador-crown.png` | **Vương Miện Đại Sứ Buddy** | **Vương miện vàng lá ngọc** nhỏ xinh + áo lễ phục viền vàng sang trọng. |

---

## 3. Checklist nghiệm thu trước khi gửi file

- [ ] Đúng **100% tên file** (chữ thường, không dấu, ngăn cách bằng dấu `-`, đuôi `.png`).
- [ ] Tất cả file đều đúng kích thước **`512 × 512 px`** (hoặc thống nhất cùng `1024 × 1024 px`).
- [ ] Nền trong suốt hoàn toàn (alpha channel sạch, không viền trắng/răng cưa).
- [ ] Đã ghép thử ít nhất 2 bộ trang phục của **Thành viên 2** đè lên `buddy-level-1-mam-non.png` và `buddy-level-5-dai-su.png` của **Thành viên 1** để xác nhận không lệch đầu, vai hay thân.
- [ ] Gửi đúng vào 2 thư mục:
  - `frontend/public/assets/buddy/evolution/` (5 file)
  - `frontend/public/assets/buddy/skins/` (8 file)
