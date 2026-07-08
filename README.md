# Workshop: Quy Trình AI-Native Grounding & Agentic Reporting

🔗 **Website Xem Hướng Dẫn Trực Tiếp**: [Mở Bản Đồ Thực Hành (Live Web App)](https://raw.githack.com/locdinh209/bac-ai-native-workshop/main/index.html)

Chào mừng bạn đến với kho lưu trữ học liệu, bộ dữ liệu giả lập và mã nguồn khởi đầu cho chương trình đào tạo **AI-Native Grounding & Agentic Reporting Workshop**.

Chương trình này được thiết kế riêng cho **Tech Leaders, Product Managers (PMs), Business Analysts (BAs), và các đội ngũ Business** của Home Depot. Khóa học giúp bạn chuyển đổi từ việc trò chuyện thủ công, copy-paste rời rạc sang một **quy trình làm việc tự động tích hợp, bảo mật, và neo tri thức (knowledge grounding) vững chắc** được điều phối bởi **NotebookLM**, **Google Colab**, và **Antigravity**.

---

## 🌟 Tầm Nhìn Chiến Lược: Từ Chatbot Bị Động sang Tác Tự Tự Hành

Thông thường, nhân viên nghiệp vụ sử dụng AI ở dạng rời rạc (Silos):
1. Hỏi chatbot để giải thích một file PDF chính sách.
2. Copy code gợi ý từ chatbot và dán thủ công vào notebook để chạy thử.
3. Khi code gặp lỗi dữ liệu hoặc rò rỉ API keys, lại copy-paste log lỗi ngược lại chatbot.
4. Lặp lại chu kỳ thủ công vô tận.

Trong workshop này, bạn sẽ làm chủ quy trình **AI-Native SDLC** khép kín:
*   **Bước 1: Neo tri thức nguồn (NotebookLM)**: Nạp quy tắc nghiệp vụ và từ điển để sinh ra *Data Contract* chuẩn, loại bỏ hoàn toàn ảo giác.
*   **Bước 2: Môi trường Sandbox An Toàn (Google Colab)**: Kiểm thử, làm sạch dữ liệu, vá lỗi bảo mật (SQL Injection, Prompt Injection) và che thông tin nhạy cảm PII trên Sandbox an toàn.
*   **Bước 3: Tác tử Tự hành thực thi (Antigravity)**: Giao luật và Data Contract cho AI Agent tự động refactor mã nguồn, viết test suite, và tự sửa lỗi (TDD Loop) đến khi đạt chuẩn.
*   **Bước 4: Kết nối mở MCP (Model Context Protocol)**: Cho phép tác tử tự động đọc thông số từ NotebookLM qua MCP để biên soạn báo cáo tích hợp vào **LLM-Wiki** dự án.

---

## 📁 Cấu Trúc Repository

Các tệp tài liệu và bài tập thực hành được sắp xếp theo từng phiên học:

```text
├── README.md                          # Cẩm nang hướng dẫn tổng quan này
├── data/                              # Bộ dữ liệu giả lập
│   └── raw_market_data.csv            # Dữ liệu khảo sát khách hàng B2B thô (PII & lỗi)
├── session2_notebooklm/               # Nguồn tri thức nạp vào NotebookLM
│   ├── strategic_business_rules.md    # Luật phân loại rủi ro churn và quy chuẩn viết báo cáo
│   └── data_dictionary.md             # Từ điển định nghĩa các trường dữ liệu
├── session3_colab/                    # Sổ tay thực hành kiểm thử
│   ├── run_test_env.ipynb             # [Pre-work] Chạy kiểm tra môi trường và Secrets
│   ├── student_security_sandbox.ipynb # [In-class] Bài thực hành dành cho học viên (chứa # TODO)
│   └── instructor_security_sandbox_solution.ipynb # Bản lời giải chi tiết dành cho giảng viên
├── session4_antigravity/              # Không gian làm việc của Tác tử AI (Antigravity)
│   ├── custom_instructions.txt        # Hiến pháp quy định viết code và bảo mật cho Agent
│   ├── schema_contract.md             # Hợp đồng dữ liệu được sinh tự động từ Session 2
│   ├── mcp_scenario_readme.md         # Hướng dẫn chạy các kịch bản kết nối MCP
│   ├── run_mcp_grounding.py           # Kịch bản 1: Tạo notebook và trích xuất Data Contract
│   ├── run_mcp_infographic.py         # Kịch bản 2: Sinh ảnh đồ họa phân tích từ NotebookLM
│   └── run_mcp_strategic_report.py    # Kịch bản 3: Sinh báo cáo, kiểm duyệt & đẩy vào Wiki
└── wiki/                              # Cấu trúc LLM-Wiki lưu trữ bộ nhớ dự án
    ├── SCHEMA.md                      # Quy chuẩn cấu trúc wiki liên kết chéo
    ├── index.md                       # Mục lục các trang tri thức dự án
    └── log.md                         # Nhật ký lưu vết cập nhật
```

---

## 🛠️ Hướng Dẫn Chuẩn Bị Trước Buổi Học (Pre-work)

Vui lòng hoàn thành các bước sau trước khi tham gia lớp học:

1.  **Clone Repository này**:
    ```bash
    git clone https://github.com/locdinh209/bac-ai-native-workshop.git
    cd bac-ai-native-workshop
    ```
2.  **Đăng nhập Tài khoản Google**: Đảm bảo bạn có tài khoản Google hoạt động tốt để truy cập Google Colab và NotebookLM.
3.  **Chạy Notebook Kiểm tra Môi trường**:
    *   Mở [Google Colab](https://colab.research.google.com/).
    *   Upload tệp `session3_colab/run_test_env.ipynb` lên Colab và chạy thử toàn bộ để kiểm tra quyền truy cập **Colab Secrets Manager** (biểu tượng chiếc Chìa khóa).
