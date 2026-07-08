# Hướng Dẫn Thực Hành: Kịch Bản Tích Hợp Google NotebookLM & Antigravity (MCP)

Tài liệu này hướng dẫn cách chạy 3 kịch bản Python mẫu trong thư mục `session4_antigravity/` để minh họa cách một Tác tử AI (Antigravity) kết nối trực tiếp với Google NotebookLM thông qua giao thức MCP (Model Context Protocol) và giao diện dòng lệnh CLI `nlm`.

---

## 📋 Yêu Cầu Chuẩn Bị (Pre-requisites)

Đảm bảo môi trường làm việc của bạn đã được đăng nhập Google và cài đặt đầy đủ:
1. Chạy lệnh kiểm tra sức khỏe của CLI kết nối:
   ```bash
   ./venv/bin/python -m pytest tests/test_notebooklm_mcp_integration.py
   ```
2. Xác nhận kết quả trả về `3 passed` (màu xanh), tức là phiên đăng nhập Google và cookies kết nối NotebookLM đang hoạt động tốt.

---

## 🚀 Các Kịch Bản Thực Hành (Scenarios)

### 🔹 Kịch Bản 1: Thiết Lập Nguồn Tri Thức Chuẩn & Hợp Đồng Dữ Liệu
*   **Tệp tin**: `run_mcp_grounding.py`
*   **Nhiệm vụ**:
    - Kiểm tra kết nối đăng nhập Google (`nlm doctor`).
    - Tạo mới một Notebook trên Google NotebookLM có tiêu đề `"B2B Customer Sentiment & Strategic Trends Workspace"`.
    - Tải 2 tài liệu nghiệp vụ mẫu (`strategic_business_rules.md` và `data_dictionary.md`) lên Notebook vừa tạo làm "Grounding Memory".
    - Truy vấn NotebookLM để tự động trích xuất đặc tả làm sạch dữ liệu và lưu thành Hợp đồng Dữ liệu `schema_contract.md`.
*   **Lệnh thực thi**:
    ```bash
    ./venv/bin/python -m python bac-ai-native-workshop/session4_antigravity/run_mcp_grounding.py
    ```

### 🔹 Kịch Bản 2: Sinh Ảnh Đồ Họa Phân Tích (Studio Infographic) & Tải Về
*   **Tệp tin**: `run_mcp_infographic.py`
*   **Nhiệm vụ**:
    - Nhận diện ID của Notebook vừa tạo ở Kịch bản 1.
    - Ra lệnh cho NotebookLM Studio tạo một Infographic phân tích trực quan về các phản hồi khảo sát khách hàng Pro, điểm CSAT, và từ khóa cảm xúc.
    - Chạy vòng lặp theo dõi tiến độ (polling) cho đến khi sản phẩm ảnh hoàn thành.
    - Tải ảnh sơ đồ đó về thư mục `reports/customer_sentiment_infographic.png`.
*   **Lệnh thực thi**:
    ```bash
    ./venv/bin/python -m python bac-ai-native-workshop/session4_antigravity/run_mcp_infographic.py
    ```

### 🔹 Kịch Bản 3: Đồng Tác Giả Báo Cáo Nghiên Cứu Cá Nhân Hóa (Generator-Critic & Wiki Update)
*   **Tệp tin**: `run_mcp_strategic_report.py`
*   **Nhiệm vụ**:
    - Đọc dữ liệu thô và gửi các truy vấn chéo lên NotebookLM để kiểm chéo quy tắc nghiệp vụ và xếp hạng rủi ro Pro Customer.
    - Sử dụng **Kỹ năng Đồng tác giả (Doc Co-Authoring Skill)**:
        - **Generator (Người viết)**: Soạn thảo báo cáo phân tích B2B Customer Sentiment bằng tiếng Việt theo phong cách **Home Depot Executive style** (thực dụng, định hướng hành động, nhúng ảnh Infographic vừa tải về từ Kịch bản 2).
        - **Critic (Người kiểm duyệt)**: Tự đánh giá sản phẩm báo cáo qua 4 chỉ số: Độ chính xác vận hành (OPI), Độ neo nguồn (GI), Phong cách Home Depot (HDSI), và Độ trực quan sơ đồ (AV).
        - **Self-Correction (Tự sửa đổi)**: Điều chỉnh nội dung báo cáo tự động cho đến khi vượt qua các ngưỡng chất lượng quy định.
        - **LLM-Wiki Integration**: Lưu báo cáo vào `wiki/strategic-reports/b2b_customer_sentiment_report.md` đồng thời cập nhật liên kết trong `wiki/index.md` và lịch sử chỉnh sửa trong `wiki/log.md`.
    - Xuất bản báo cáo hoàn thiện tại `reports/b2b_customer_sentiment_report.md`.
*   **Lệnh thực thi**:
    ```bash
    ./venv/bin/python -m python bac-ai-native-workshop/session4_antigravity/run_mcp_strategic_report.py
    ```
