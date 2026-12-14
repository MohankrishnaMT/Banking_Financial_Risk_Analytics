
from io import BytesIO

from validation import validate_excel
from analysis import calculate_financial_kpis


# Load the existing Excel workbook
file_path = r"..\Excel\Banking_Risk_Analysis_Final.xlsx"

with open(file_path, "rb") as file:
    uploaded_file = BytesIO(file.read())

# Validate workbook
validation_result = validate_excel(uploaded_file)

if not validation_result["valid"]:
    print("Excel validation failed:")
    for error in validation_result["errors"]:
        print("-", error)

else:
    # Calculate financial KPIs
    kpis = calculate_financial_kpis(validation_result["data"])

    print("\n========== FINANCIAL KPI RESULTS ==========")

    print("Total Customers:", kpis["total_customers"])
    print("Total Loans:", kpis["total_loans"])
    print("Total Loan Amount:", round(kpis["total_loan_amount"], 2))
    print("Total Outstanding:", round(kpis["total_outstanding"], 2))
    print("Total Overdue:", round(kpis["total_overdue"], 2))
    print("Total Amount Due:", round(kpis["total_amount_due"], 2))
    print("Total Amount Paid:", round(kpis["total_amount_paid"], 2))
    print("Repayment Rate:", round(kpis["repayment_rate"], 2), "%")
    print("Overdue Accounts:", kpis["overdue_accounts"])

    print("\nLoan Status Distribution:")
    print(kpis["loan_status_distribution"])

    print("\nRisk Distribution:")
    print(kpis["risk_distribution"])

    print("\nRepayment Status Distribution:")
    print(kpis["repayment_status_distribution"])

    print("\nBranch Summary:")
    print(kpis["branch_summary"].to_string(index=False))

    print("\nKPI calculation completed successfully!")
