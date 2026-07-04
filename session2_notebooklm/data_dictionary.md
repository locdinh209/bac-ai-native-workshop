# Data Dictionary: Logistics Analytics Pipeline

This dictionary defines the database tables, schema models, and constraints for the B2B logistics operational database.

---

## 1. Table: `client_usage.csv` (B2B Accounts Registry)

This table tracks client profiles, email addresses, and monthly transactional aggregates.

| Field Name | Data Type | Nullable | Primary/Foreign Key | Constraints & Validation Rules |
| :--- | :--- | :--- | :--- | :--- |
| `client_id` | VARCHAR(10) | No | Primary Key | Must match pattern `LGC_[0-9]{3}` (e.g., `LGC_001`). |
| `client_name` | VARCHAR(100) | No | None | Corporate entity name. |
| `contact_email` | VARCHAR(150) | No | None | Valid email address. Subject to PII masking protocols. |
| `monthly_shipments` | INTEGER | No | None | Must be non-negative (`>= 0`). |
| `failed_shipments` | INTEGER | No | None | Must be non-negative (`>= 0`) and must satisfy `failed_shipments <= monthly_shipments`. |
| `on_time_delivery_rate`| FLOAT | No | None | Must fall in range $[0.0, 1.0]$. Represents rate of packages arriving within SLA. |
| `contract_status` | VARCHAR(20) | No | None | Must contain one of: `Active`, `Suspended`, `Terminated`. |

---

## 2. Table: `shipment_feedback.csv` (Operational Survey Logs)

This table logs shipment-level ratings, shipping delays, and text feedback collected from corporate receivers.

| Field Name | Data Type | Nullable | Primary/Foreign Key | Constraints & Validation Rules |
| :--- | :--- | :--- | :--- | :--- |
| `shipment_id` | VARCHAR(10) | No | Primary Key | Must match pattern `SHP_[0-9]{5}` (e.g., `SHP_10001`). |
| `client_id` | VARCHAR(10) | No | Foreign Key | References `client_usage.client_id`. |
| `rating` | INTEGER | Yes | None | Standard values: $1, 2, 3, 4, 5$. If rating is null or outside this range (e.g. $-99$), it must be treated as missing/corrupted data. |
| `delay_days` | INTEGER | No | None | Represents days delayed. Negative values (e.g., `-2`) indicate early deliveries and should be clamped to `0` or handled as early deliveries. |
| `feedback_text` | TEXT | Yes | None | Free-text customer comments. Max length 1000 characters. |
