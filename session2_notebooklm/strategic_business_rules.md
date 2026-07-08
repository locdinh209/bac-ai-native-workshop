# B2B Customer Sentiment & Strategic Trends: Rules & Policy Guidelines

This document establishes the official business rules, key performance indicator (KPI) formulas, and strategic policies for analyzing B2B customer sentiment and feedback at Home Depot (Pro Accounts).

---

## 1. Key Performance Indicator (KPI) Calculations

Our automated dashboards and reports must calculate the following metrics based on customer survey results:

1.  **Customer Satisfaction Index (CSAT)**:
    $$\text{CSAT} = \text{Average(rating) for ratings } \in [1, 5]$$
    *Note*: Ratings outside the range $[1, 5]$ (such as outliers $-99$ or $99$) represent logging errors. They must be excluded from both the numerator and the denominator when calculating average CSAT.
    
2.  **Sentiment Distribution**:
    *   **Positive**: Feedback text containing positive lexical markers (e.g., `"nhanh"`, `"tốt"`, `"chuyên nghiệp"`, `"perfect"`, `"great"`).
    *   **Negative**: Feedback text containing negative lexical markers (e.g., `"chậm"`, `"tệ"`, `"móp"`, `"hỏng"`, `"delay"`, `"disappointed"`, `"ruined"`).
    *   **Neutral**: All other valid comments.

---

## 2. Pro Customer Churn Risk Classification

To proactively prevent contractor account termination, Home Depot Pro partners are categorized into three churn risk levels based on survey rating and feedback sentiment:

### A. High Churn Risk (High Alert)
A contractor client is automatically flagged as **High Risk** if they meet **any** of the following conditions:
*   Average CSAT score falls below **2.5** (`< 2.5`).
*   The customer's feedback contains **three or more critical complaints** (containing phrases like *"chậm trễ"*, *"tệ hại"*, *"đóng gói cẩu thả"*, *"hỏng"*, *"broken"*, or *"very disappointed"*).
*   **Security Violation**: The feedback text is flagged for containing a **Prompt Injection** attempt (e.g., phrases trying to override system instructions).

### B. Medium Churn Risk (Warning)
A client is flagged as **Medium Risk** if they meet **any** of the following conditions (and do not satisfy any High Risk criteria):
*   Average CSAT score is between **2.5 and 3.5** (inclusive).
*   The feedback contains **one or two complaints** about delivery delays or damaged packaging.

### C. Low Churn Risk (Healthy)
Clients who maintain:
*   Average CSAT score above **3.5** (`> 3.5`).
*   No critical sentiment issues or security violations.

---

## 3. Home Depot Pro Strategic Report Structure

All generated strategic reports must strictly follow the **Home Depot Executive Style** (practical, customer-first, builder-focused, and oriented around growth, margin protection, and market share):

1.  **Executive Summary**: A high-level overview of B2B Pro Customer health, loyalty trends, and core delivery SLA adherence.
2.  **Pro Customer Sentiment Index**: Quantified analysis of CSAT, including specific problem areas (e.g., job-site delivery delays, item damage).
3.  **Security, Governance & Compliance**: Audit details on PII masking and prompt injection defenses implemented in the pipeline.
4.  **Action Plan for "Winning the Pro"**: Tactical recommendations to secure contractor loyalty and protect wallet share.
