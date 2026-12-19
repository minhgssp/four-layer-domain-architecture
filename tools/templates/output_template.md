# Đặc Tả Kiến Trúc Miền Bốn Lớp: `<Tên Miền Nghiệp Vụ>`

- **Hồ sơ Quy mô:** `Nhóm nhỏ (2 đến 15 người)` *(chọn 1 trong 3: Cá nhân | Nhóm nhỏ | Doanh nghiệp)*
- **Trong phạm vi:** `<Mô tả ngắn gọn phần nghiệp vụ thuộc phạm vi đợt thiết kế này>`
- **Ngoài phạm vi:** `<Liệt kê rõ các mảng nghiệp vụ KHÔNG xử lý trong đợt này để khóa biên giới>`

---

## 1. Lớp 1 — Tri Thức Ngữ Nghĩa & Từ Điển Ngôn Ngữ Chung

### 1.1. Nguồn Tri Thức & Quy Ước Đọc Hiểu
- Mô tả ngắn gọn bối cảnh nghiệp vụ, nguồn tài liệu sống và cách trình bày để con người đọc hiểu nhanh.

### 1.2. Từ Điển Ngôn Ngữ Chung Có Cột Cấm Dùng Thay Cho
| Thuật ngữ chuẩn | Định nghĩa chính xác trong ngữ cảnh | Cấm dùng thay cho | Tình huống dễ nhập nhằng |
| :--- | :--- | :--- | :--- |
| `HoSoNghiepVu` | Đơn vị thông tin cốt lõi theo dõi một yêu cầu từ lúc mở đến khi đóng | `BanNhapTam` | Nhầm giữa ghi chú nháp cá nhân với hồ sơ đã tiếp nhận chính thức |
| `PhienBanChot` | Ảnh chụp bất biến tại thời điểm phê duyệt, không bao giờ ghi đè | `BanSuaNhap` | Nhầm giữa lần lưu chỉnh sửa liên tục với mốc phát hành kiểm toán |

---

## 2. Lớp 2 — Bản Thể Học Cốt Lõi (Bốn Bản Chất Nền Tảng)

| Mã thực thể | Tên thực thể | Bản chất nền tảng | Mô tả ngắn gọn |
| :--- | :--- | :--- | :--- |
| `HoSoNghiepVu` | Hồ sơ Nghiệp vụ | Loại Bản Chất Bền Vững | Thực thể cốt lõi giữ danh tính xuyên suốt vòng đời |
| `VongDoiHoSo` | Vòng đời Hồ sơ (`Nháp → Chờ Duyệt → Đã Duyệt → Đã Lưu Trữ`) | Giai Đoạn Vòng Đời | Máy trạng thái nội tại gắn trực tiếp trên `HoSoNghiepVu` |
| `VaiTroThamGia` | Vai trò Tham gia (`Người Đề Xuất`, `Người Phê Duyệt`) | Vai Trò Ngữ Cảnh | Tư cách phụ thuộc quan hệ dùng để khóa phân quyền tách biệt |
| `SuKienKiemToan` | Sự kiện Kiểm toán | Sự Kiện Bất Biến | Nhật ký sự việc đã xảy ra, chỉ ghi nối tiếp không sửa xóa |

---

## 3. Lớp 3 — Đồ Thị Tri Thức, Trục Thời Gian & Ba Cấp Độ Tin Cậy

### 3.1. Danh Mục Quan Hệ Có Hướng
| Thực thể nguồn | Loại quan hệ | Thực thể đích | Ý nghĩa và quy tắc thời gian |
| :--- | :--- | :--- | :--- |
| `VaiTroThamGia` | `DE_XUAT_HOAC_DUYET` | `HoSoNghiepVu` | Ghi nhận ai giữ vai Người Đề Xuất và ai giữ vai Người Phê Duyệt |
| `HoSoNghiepVu` | `CHUYEN_TRANG_THAI` | `VongDoiHoSo` | Mọi bước chuyển trạng thái đều gắn mốc thời gian hiệu lực |
| `HoSoNghiepVu` | `GHI_NHAN_SU_KIEN` | `SuKienKiemToan` | Bảo toàn liên kết hai chiều về sự kiện gốc |

### 3.2. Kỷ Luật Không Xóa Vật Lý & Ba Cấp Độ Tin Cậy
- **Không Xóa Vật Lý:** Không xóa bản ghi hay cạnh cũ; mọi thay thế chuyển sang trạng thái `Đã Lưu Trữ` hoặc `Bị Thay Thế` kèm mốc kết thúc hiệu lực và lưu vết trong `SuKienKiemToan`.
- **Tách bạch Ba Cấp Độ Tin Cậy:**
  1. *Nháp hoặc Giả thuyết:* Bản do Tác nhân Trí tuệ Nhân tạo đề xuất hoặc đang thăm dò.
  2. *Khai báo Chính thức:* Bản đã được con người có thẩm quyền ký duyệt.
  3. *Kiểm chứng Thực chứng:* Trạng thái đã được đối soát khớp với hệ thống vận hành thực tế.

---

## 4. Lớp 4 — Thiết Kế Hướng Miền (Ranh Giới, Hành Vi & Cổng Kiểm Soát)

### 4.1. Phân Vùng Thế Giới Mở Và Thế Giới Đóng
- **Vùng Thế giới Mở (thiếu dữ liệu trả về Chưa biết):** Các trường thăm dò, ghi chú phân tích ban đầu và câu hỏi mở — hệ thống báo rõ trạng thái `Chưa biết`, cấm suy đoán thành phủ định.
- **Vùng Thế giới Đóng (thiếu dữ liệu từ chối giao dịch):** Toàn bộ lệnh chuyển trạng thái phê duyệt, khóa phiên bản và gán mã định danh — thiếu điều kiện bắt buộc thì lập tức từ chối giao dịch.

### 4.2. Danh Mục Lệnh Hành Động & Điều Kiện Từ Chối
| Tên Lệnh | Thực thể tác động | Điều kiện Từ chối bắt buộc | Thẩm quyền thực thi |
| :--- | :--- | :--- | :--- |
| `TaoHoSoNhap` | `HoSoNghiepVu` | Từ chối nếu trùng mã định danh hoặc thiếu tiêu đề rõ nghĩa | Tác nhân hoặc Con người |
| `PheDuyetHoSo` | `HoSoNghiepVu`, `VongDoiHoSo`, `SuKienKiemToan` | Từ chối nếu chưa qua kiểm định cấu trúc, thiếu lý do duyệt, hoặc Người Phê Duyệt trùng với Người Đề Xuất | Chỉ Con người có thẩm quyền |

### 4.3. Tách Biệt Quyền Đề Xuất – Phê Duyệt & Cầu Nối Tác Nhân
- **Tách quyền cưỡng chế:** Tác nhân Trí tuệ Nhân tạo chỉ được tạo nháp và gửi đề xuất; mã lõi chặn cứng mọi yêu cầu tự phê duyệt từ tài khoản Tác nhân.
- **Ánh xạ công cụ AI:** Đóng gói hai Lệnh trên thành công cụ theo ý định nghiệp vụ trong một biên giới máy chủ công cụ độc lập; tuyệt đối không phơi hàm ghi cơ sở dữ liệu thô.

---

## 5. Quản Trị Tiến Hóa & Chống Lệch Đặc Tả

- **Tạo phẩm Thẩm quyền Duy nhất:** Tệp lược đồ gốc của dự án là nguồn duy nhất cho danh mục thực thể và luật kiểm định; kiểm soát lệch tự động bằng mã băm kiểm tra toàn vẹn `SHA-256`.
- **Cổng Liên Ngữ Cảnh & Tiến hóa Cấu trúc Dần:** Giao tiếp với hệ thống bên ngoài qua mã định danh bất biến có phiên bản; áp dụng đủ bốn nấc Tiến hóa Cấu trúc Dần từ `Nấc 0` *(văn bản tự do)* qua `Nấc 1` *(nháp có cảnh báo sớm)*, `Nấc 2` *(đồ thị chuẩn hóa)* đến `Nấc 3` *(phiên bản bất biến)*.
