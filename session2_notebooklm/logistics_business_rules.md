# B2B Logistics Service Level Agreement (SLA) & Churn Policy Guidelines

This document establishes the official Service Level Agreements (SLAs), KPI formulas, penalty parameters, and client risk thresholds for our B2B logistics partnerships.

---

## 1. Logistics Service Level Agreements (SLAs)

We commit to the following performance bounds for all B2B delivery contracts:

*   **Standard Delivery SLA**: Shipments must be delivered to the client's designated warehouse within **3 business days** of dispatch.
*   **SLA Violation Definition**: Any shipment where `delay_days > 3` is designated as an **SLA Breach**.
*   **Critical Shipping Failure**: Any shipment that is reported as lost, severely damaged, or destroyed is designated as a **Shipping Failure**.

---

## 2. Key Performance Indicator (KPI) Calculations

Our analytics dashboards must calculate the following metrics at the individual client level:

1.  **On-Time Delivery Rate (OTDR)**:
    $$\text{OTDR} = \frac{\text{On-Time Shipments}}{\text{Total Shipments dispatched}}$$
    *Note*: On-time shipments are defined as shipments with `delay_days <= 3` (including negative delay days which represent early deliveries).

2.  **Failed Shipment Rate (FSR)**:
    $$\text{FSR} = \frac{\text{Failed Shipments}}{\text{Total Shipments dispatched}}$$

3.  **Customer Satisfaction Index (CSAT)**:
    $$\text{CSAT} = \text{Average(rating) for ratings } \in [1, 5]$$
    *Warning*: Ratings outside the range $[1, 5]$ (such as outliers $-99$ or $99$) represent logging errors. They must be excluded from the numerator and denominator when calculating average CSAT.

---

## 3. Client Churn Risk Classification

To proactively prevent contract termination, B2B partners are categorized into three risk levels based on monthly operational metrics:

### A. High Churn Risk (High Alert)
A client is automatically flagged as **High Risk** if they meet **any** of the following conditions:
*   `on_time_delivery_rate` falls below **80%** (`< 0.80`).
*   `failed_shipments` exceeds **10%** of total shipment volume.
*   Average CSAT score `rating` falls below **2.5** (`< 2.5`).
*   Customer sentiment analysis detects **three or more critical complaints** (containing phrases like *"thất vọng"*, *"quá tệ"*, *"móp méo"*, *"đơn trễ"*, or *"very disappointed"*) in a single billing cycle.

### B. Medium Churn Risk (Warning)
A client is flagged as **Medium Risk** if they meet **any** of the following conditions (and do not satisfy any High Risk criteria):
*   `on_time_delivery_rate` is between **80% and 85%** (inclusive).
*   `failed_shipments` is between **5% and 10%** (inclusive) of total shipment volume.
*   Average CSAT score `rating` is between **2.5 and 3.5** (inclusive).

### C. Low Churn Risk (Healthy)
Clients who maintain:
*   `on_time_delivery_rate` above **85%** (`> 0.85`).
*   `failed_shipments` below **5%** (`< 0.05`).
*   Average CSAT score above **3.5** (`> 3.5`).
*   Active contract status.

---

## 4. Contract Termination & Financial Penalties

*   If a B2B client's OTDR drops below **75%** for two consecutive months, the client has the legal right to terminate the contract immediately without early exit fees.
*   For each SLA Breach (where `delay_days > 3`), the client is entitled to a shipping rebate of **10%** of that shipment's freight charge.
*   For each Shipping Failure, we must pay a flat penalty fee of **150%** of the shipment's invoice value to compensate for business disruption.
