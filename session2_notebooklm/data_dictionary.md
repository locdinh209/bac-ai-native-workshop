# Data Dictionary: B2B Customer Sentiment & Strategic Trends

This dictionary defines the data schema, fields, and verification constraints for the Home Depot Pro Customer survey feedback database (`raw_market_data.csv`).

---

## 1. Table: `raw_market_data.csv` (Customer Survey Logs)

This table logs feedback ratings, text comments, and contact details collected from Home Depot B2B Pro Accounts (contractors, builders, and designers).

| Field Name | Data Type | Nullable | Primary/Foreign Key | Constraints & Validation Rules |
| :--- | :--- | :--- | :--- | :--- |
| `respondent_id` | VARCHAR(10) | No | Primary Key | Must match pattern `RESP_[0-9]{3}` (e.g., `RESP_001`). |
| `respondent_name` | VARCHAR(100) | No | None | Customer full name. Subject to PII masking protocols (keep first name/surname part, replace middle/rest with `*`). |
| `contact_email` | VARCHAR(150) | No | None | Contact email address. Subject to strict PII masking protocols (e.g., `n***v@domain.com`). |
| `rating` | INTEGER | Yes | None | CSAT rating scale: $1, 2, 3, 4, 5$. If rating is null or outside this range (e.g., `-99`, `99`), it must be discarded as corrupted data. |
| `feedback_text` | TEXT | Yes | None | Customer comments. May contain NaN values (missing feedback). Subject to Prompt Injection detection and string sanitization. |
