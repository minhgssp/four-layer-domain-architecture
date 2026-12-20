# Khung Kiến Trúc Miền Tứ Tầng

### *The Four-Layer Domain Architecture Framework*

**Từ Tri thức ngữ nghĩa đến Hành vi có kiểm soát cho phần mềm và tác nhân trí tuệ nhân tạo**

Kho lưu trữ công khai này phát hành trọn bộ chuyên khảo học thuật **Khung Kiến Trúc Miền Tứ Tầng** *(phiên bản 1.1, hơn 14.300 từ, viết bằng tiếng Việt chuẩn mực không viết tắt, kèm 24 tài liệu tham khảo gốc)* cùng bộ công cụ kiểm định đặc tả miền tự động bằng Python không cần phụ thuộc ngoài.

---

## Tư tưởng cốt lõi

Bốn trường phái lớn của khoa học tri thức và kỹ nghệ phần mềm không đối lập nhau mà tạo thành một chuỗi chuyển hóa bốn tầng:

```text
Tri thức ngữ nghĩa  ──▶  Hệ khái niệm chuẩn  ──▶  Đồ thị tri thức  ──▶  Thiết kế hướng miền
(Semantic Knowledge)     (Ontology)               (Knowledge Graph)     (Domain-Driven Design)
```

| Tầng | Câu hỏi trung tâm | Khi thiếu dữ liệu | Rủi ro lớn nhất cần kiểm soát |
| :--- | :--- | :--- | :--- |
| **1. Tri thức ngữ nghĩa** | Điều này thực sự nghĩa là gì? | Con người tự lấy kinh nghiệm để đoán | Hiểu nhầm mà không biết |
| **2. Hệ khái niệm chuẩn** | Khái niệm là gì và suy luận ra được gì? | Nguyên tắc thế giới mở (*Chưa biết*) | Quá trừu tượng nên không ai dùng |
| **3. Đồ thị tri thức** | Trong thực tế, cái gì đang nối với cái gì? | Thiếu cạnh nối | Dữ liệu cũ và liên kết sai |
| **4. Thiết kế hướng miền** | Phần mềm và tác nhân phải hành xử ra sao? | Nguyên tắc thế giới đóng (*Từ chối giao dịch*) | Cắt sai ranh giới ngữ cảnh |

---

## Cấu trúc kho tài liệu

- **[`KHUNG_KIEN_TRUC_MIEN_TU_TANG_CHUYEN_KHAO_HOAN_CHINH.md`](KHUNG_KIEN_TRUC_MIEN_TU_TANG_CHUYEN_KHAO_HOAN_CHINH.md)** — Toàn văn cuốn chuyên khảo `v1.1` gồm Lời mở đầu, 5 Chương *(Bốn tầng kiến trúc, ranh giới thế giới mở – đóng và Phân tích chủ đề cho miền định tính; Chuẩn hóa dần theo độ chín và kiến trúc hai mặt; Đồ thị hai chiều thời gian, phân định vai trò GraphRAG và hàng rào logic cho tác nhân trí tuệ nhân tạo; Lăng kính biến đổi thông tin Use Case – chuỗi năm yếu tố – Đầu vào/Xử lý/Đầu ra kèm phản biện, quy trình sáu bước, ba quy mô và mười hai luật bất biến; Bốn hồ sơ thực tế và năm tình huống thực hành)* và 24 Tài liệu tham khảo.
- **[`REFERENCES.md`](REFERENCES.md)** — Danh mục 24 công trình nghiên cứu và tiêu chuẩn gốc *(gồm đường dẫn công khai tới 10 bài báo arXiv giai đoạn 2020–2026 và 2 tiêu chuẩn W3C OWL 2, W3C SHACL)*.
- **[`tools/domain_cli.py`](tools/domain_cli.py)** — Công cụ dòng lệnh Python 3.12+ *(0 phụ thuộc ngoài)* hỗ trợ:
  - `validate`: Kiểm định cơ học 12 luật bất biến trên bản đặc tả miền Markdown.
  - `scaffold`: Khởi tạo nhanh bản đặc tả miền từ mẫu chuẩn [`tools/templates/output_template.md`](tools/templates/output_template.md).
  - `check-abbreviations`: Rà soát từ viết tắt trong tài liệu học thuật và giảng dạy.
- **[`tools/tests/test_domain_cli.py`](tools/tests/test_domain_cli.py)** — Bộ kiểm thử tự động `pytest`.

---

## Hướng dẫn chạy nhanh công cụ kiểm định

Yêu cầu: Python 3.12 trở lên (không cần cài thêm thư viện ngoài để chạy CLI).

```bash
# 1. Xem trợ giúp
python tools/domain_cli.py --help

# 2. Tạo bản đặc tả mẫu (xem trước an toàn với --dry-run)
python tools/domain_cli.py scaffold --out demo_domain_spec.md --name "Quản lý Khiếu nại Đơn hàng" --scale team --dry-run --json

# 3. Kiểm định 12 luật bất biến trên mẫu chuẩn
python tools/domain_cli.py validate --file tools/templates/output_template.md --strict --json

# 4. Rà soát viết tắt trên toàn văn chuyên khảo
python tools/domain_cli.py check-abbreviations --file KHUNG_KIEN_TRUC_MIEN_TU_TANG_CHUYEN_KHAO_HOAN_CHINH.md --json

# 5. Chạy bộ kiểm thử tự động
pytest tools/tests -v
```

---

## Giấy phép

Phát hành theo giấy phép **MIT** — xem chi tiết tại [`LICENSE`](LICENSE).
