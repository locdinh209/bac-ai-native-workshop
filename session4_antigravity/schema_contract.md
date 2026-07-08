# DATA CONTRACT: B2B CUSTOMER SENTIMENT SURVEY FEEDBACK
*Bản giao ước dữ liệu (Data Contract) quy định cấu trúc dữ liệu, tiêu chuẩn định dạng, quy tắc bảo mật và làm sạch dữ liệu khảo sát khách hàng B2B Pro Accounts tại Home Depot (bảng dữ liệu `raw_market_data.csv`) [1].*

---

### 1. Thông tin chung (General Information)
* **Tên thực thể dữ liệu:** `raw_market_data.csv` (Customer Survey Logs) [1].
* **Mục đích sử dụng:** Đảm bảo chất lượng dữ liệu sạch cho việc tính toán các chỉ số KPI hiệu suất (chỉ số CSAT, phân tích cảm xúc) [2, 3], phân loại rủi ro khách hàng rời đi (churn risk) [4, 5], và cung cấp dữ liệu báo cáo tuân thủ bảo mật cho ban giám đốc [6].

---

### 2. Chi tiết Đặc tả và Quy tắc Làm sạch dữ liệu (Data Specification & Cleansing Rules)

#### A. Định dạng và Quy tắc che thông tin cá nhân (PII Masking)

##### **Trường `respondent_id`**
* **Kiểu dữ liệu:** `VARCHAR(10)` [7]
* **Bắt buộc (Nullable):** `No` (Không được phép rỗng) [7]
* **Khóa chính (Primary Key):** Có [7]
* **Quy tắc định dạng & Kiểm thử:** Phải khớp chính xác với mẫu regex định sẵn là **`RESP_[1-7]{3}`** (Ví dụ: `RESP_001`) [7].

##### **Trường `respondent_name`**
* **Kiểu dữ liệu:** `VARCHAR(100)` [7]
* **Bắt buộc (Nullable):** `No` (Không được phép rỗng) [7]
* **Mô tả:** Họ và tên đầy đủ của khách hàng phản hồi [7].
* **Quy tắc làm sạch & Che dấu thông tin (PII Masking Protocol):**
  * **Bắt buộc phải áp dụng quy trình che giấu thông tin cá nhân (PII)** để bảo vệ danh tính khách hàng [7].
  * **Cách thức thực hiện:** **Chỉ giữ lại phần tên đầu tiên hoặc họ (first name/surname part), toàn bộ phần tên đệm và các phần ký tự còn lại phải được thay thế bằng ký tự `*`** [7].

##### **Trường `contact_email`**
* **Kiểu dữ liệu:** `VARCHAR(150)` [7]
* **Bắt buộc (Nullable):** `No` (Không được phép rỗng) [7]
* **Mô tả:** Địa chỉ email liên hệ của khách hàng [7].
* **Quy tắc làm sạch & Che dấu thông tin (PII Masking Protocol):**
  * Áp dụng nghiêm ngặt các giao thức che giấu thông tin PII [7].
  * **Cách thức thực hiện:** **Che phần giữa của tên hộp thư (phần trước ký tự `@`), chỉ giữ lại ký tự đầu, ký tự cuối của tên hộp thư và giữ nguyên tên miền (domain) phía sau** [7].
  * *Ví dụ mẫu:* **`n***v@domain.com`** [7].

---

#### B. Quy tắc xử lý và kiểm tra dữ liệu số

##### **Trường `rating` (Điểm đánh giá CSAT)**
* **Kiểu dữ liệu:** `INTEGER` [7]
* **Bắt buộc (Nullable):** `Yes` (Có thể để rỗng) [7]
* **Mô tả:** Điểm số đánh giá mức độ hài lòng của khách hàng (thang đo CSAT) [7].
* **Quy tắc kiểm tra phạm vi & Làm sạch (Validation & Cleansing Rules):**
  * Thang điểm hợp lệ bắt buộc phải nằm trong khoảng số nguyên **`[1, 4]`** (bao gồm `1, 2, 3, 4, 5`) [3, 7].
  * **Cách thức xử lý ngoại lệ (Outliers & Missing Values):**
    * Nếu điểm đánh giá bị rỗng (`null`) hoặc nằm ngoài phạm vi quy định (ví dụ các giá trị ngoại lai do lỗi hệ thống như `-99` hoặc `99`), hệ thống phải xác định đây là **dữ liệu bị lỗi ghi log (logging errors) hoặc dữ liệu bị hỏng (corrupted data)** [3, 7].
    * Các giá trị này **bắt buộc phải bị loại bỏ hoàn toàn (discard/exclude)** khỏi cả tử số và mẫu số khi tính toán điểm CSAT trung bình [3, 7].

---

#### C. Quy tắc xử lý phản hồi rỗng và kiểm tra an ninh văn bản

##### **Trường `feedback_text` (Ý kiến phản hồi)**
* **Kiểu dữ liệu:** `TEXT` [7]
* **Bắt buộc (Nullable):** `Yes` (Có thể để rỗng) [7]
* **Mô tả:** Nhận xét, ý kiến đóng góp bằng văn bản của khách hàng [7].
* **Quy tắc xử lý phản hồi rỗng (Missing Feedback Handling):**
  * Trường này có thể chứa giá trị trống (`NaN`/missing feedback) do khách hàng không để lại bình luận [7].
  * **Cách thức xử lý:** **Cho phép giữ nguyên giá trị `NaN` hoặc giá trị trống** trong cơ sở dữ liệu gốc [7], bộ phân tích cảm xúc (Sentiment Distribution) sẽ tự động bỏ qua các trường trống này [3, 7].
* **Kiểm tra an ninh & Làm sạch văn bản (Security & String Sanitization):**
  * Phải thực hiện **chuẩn hóa chuỗi văn bản (string sanitization)** [7].
  * **Bắt buộc chạy bộ lọc phát hiện tấn công tiêm mã lệnh (Prompt Injection detection)** để ngăn chặn các hành vi cố tình chèn câu lệnh ghi đè hướng dẫn hệ thống [4, 7]. 
  * Nếu phát hiện vi phạm an ninh văn bản này (Security Violation), hệ thống sẽ ngay lập tức **kích hoạt cảnh báo bảo mật và tự động phân loại tài khoản nhà thầu này vào nhóm Nguy cơ rời bỏ cao (High Churn Risk)** [4].

---

📊 Tôi có thể viết một đoạn mã Python (sử dụng thư viện pandas) để giúp bạn tự động hóa toàn bộ việc kiểm tra định dạng, lọc và làm sạch dữ liệu khảo sát thô dựa trên các quy tắc chặt chẽ của bản Data Contract này.