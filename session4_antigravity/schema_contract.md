# Data Contract Specification: B2B Logistics Pipeline

This document defines the schema rules, metric boundaries, and data validations that the refactored code must enforce.

---

## 1. Schema Validation (Columns & Keys)

*   **client_usage.csv**:
    *   Must contain: `client_id`, `client_name`, `contact_email`, `monthly_shipments`, `failed_shipments`, `on_time_delivery_rate`, `contract_status`.
    *   `client_id` is the primary key.

*   **shipment_feedback.csv**:
    *   Must contain: `shipment_id`, `client_id`, `rating`, `delay_days`, `feedback_text`.
    *   `shipment_id` is the primary key.
    *   `client_id` is a foreign key mapping to `client_usage.client_id`.

---

## 2. Value Range & Cleansing Boundaries

| Field | Clean Value Target | Treatment of Anomalies |
| :--- | :--- | :--- |
| `rating` | Integer $\in [1, 5]$ | Exclude any row where rating is Null or outside $[1, 5]$ from average calculation. |
| `delay_days` | Integer $\ge 0$ | If delay is negative (e.g. `-2`), clamp it to `0`. |
| `feedback_text` | String | If Null or NaN, replace with empty string `""` to avoid crashes. |
| `contact_email` | String (PII masked) | Mask email format: first character + `******` + `@` + domain. |

---

## 3. SLA Classification Rules (Churn Flagging)

A client account is classified with a Churn Risk based on the following:

*   **High Risk**:
    *   `on_time_delivery_rate < 0.80`
    *   **OR** `failed_shipments / monthly_shipments > 0.10`
    *   **OR** Average CSAT score `rating` is `< 2.5`
    *   **OR** Feedback contains $\ge 3$ negative logistics sentiment keywords.

*   **Medium Risk**:
    *   `on_time_delivery_rate` $\in [0.80, 0.85]$
    *   **OR** `failed_shipments / monthly_shipments` $\in [0.05, 0.10]$
    *   **OR** Average CSAT score `rating` $\in [2.5, 3.5]$
    *   *(Must not meet any High Risk criteria)*

*   **Low Risk**:
    *   OTDR $> 0.85$ and FSR $< 0.05$ and CSAT $> 3.5$.
