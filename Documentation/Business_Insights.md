# Business Insights – Banking & Financial Risk Analytics

## 1. Executive Summary

The Banking Financial Risk Analytics project analyses customer details, loan applications, repayment history, and branch information.

The Power BI report contains three dashboards:

1. Executive Financial Overview
2. Loan Portfolio Analysis
3. Repayment and Risk Analysis

The objective is to monitor loan performance, outstanding balances, repayment activity, overdue exposure, and risk distribution.

## 2. Key Financial Metrics

| Metric | Value |
|---|---:|
| Total Customers | 501 |
| Total Loans | 700 |
| Total Loan Amount | ₹1.40 Billion |
| Total Outstanding Amount | ₹25.73 Million |
| Average Loan Amount | ₹2.01 Million |

## 3. Business Insights

### Insight 1: Customer and Loan Portfolio

The dataset contains 501 customers and 700 loans.

This indicates that some customers have multiple loans.

**Business Recommendation:** Monitor customer-level exposure separately from loan-level exposure to avoid duplicate counting.

### Insight 2: Average Loan Amount

The average loan amount is approximately ₹2.01 million.

**Business Recommendation:** Analyse loan amounts by category and customer segment to identify differences in lending exposure.

### Insight 3: Outstanding Loan Amount

The total outstanding amount is approximately ₹25.73 million.

**Business Recommendation:** Monitor outstanding balances branch-wise and loan-category-wise to identify areas requiring further review.

### Insight 4: Overdue Loan Analysis

The project includes overdue amount analysis by customer employment type, city, and loan category.

**Business Recommendation:** Prioritise follow-up for accounts with overdue balances and investigate where overdue exposure is concentrated.

### Insight 5: Monthly Repayment Trends

The repayment dashboard compares monthly amounts due and amounts paid.

**Business Recommendation:** Investigate months where the amount paid is lower than the amount due and identify the reasons for the repayment gap.

### Insight 6: Risk Category Analysis

The dashboard compares risk categories across branches and loan types.

**Business Recommendation:** Review branches and loan categories with comparatively high concentrations of high-risk and critical-risk accounts.

## 4. Areas Requiring Management Attention

- Branches with high outstanding loan amounts.
- Loan categories with significant overdue exposure.
- Customer segments with higher overdue amounts.
- Months with lower repayments compared with amounts due.
- Branches and loan types with higher high-risk account concentrations.

## 5. Business Recommendations

1. Strengthen follow-up procedures for overdue loans.
2. Monitor outstanding balances at branch level.
3. Review loan-category performance regularly.
4. Track monthly repayment gaps.
5. Prioritise human review of high-risk and critical-risk accounts.
6. Maintain separate customer-level and loan-level reporting.

## 6. Important Notes

- Outstanding amount is not necessarily overdue amount.
- A high-risk classification does not prove that a customer will default.
- A repayment gap requires further investigation and does not automatically represent a financial loss.
- Branch and category rankings should be confirmed using the Power BI report filters and underlying records.

## 7. Conclusion

The Banking Financial Risk Analytics project provides a consolidated view of customer information, loan portfolio performance, outstanding exposure, repayment trends, overdue balances, and risk distribution.

These insights can help management identify areas requiring further investigation, improve repayment monitoring, and support better lending-risk decisions.