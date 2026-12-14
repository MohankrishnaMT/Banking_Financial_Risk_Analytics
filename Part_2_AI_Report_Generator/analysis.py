
import pandas as pd


# ==================================================
# HELPER FUNCTIONS
# ==================================================

def convert_numeric(df, columns):

    for column in columns:

        if column in df.columns:

            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            ).fillna(0)

    return df


def clean_category(series):

    return (
        series
        .fillna("Unknown")
        .astype(str)
        .str.strip()
        .replace("", "Unknown")
        .str.replace(r"\s+", " ", regex=True)
        .str.title()
    )


# ==================================================
# MAIN FINANCIAL KPI CALCULATION
# ==================================================

def calculate_financial_kpis(data):

    # --------------------------------------------------
    # 1. COPY EXCEL DATA
    # --------------------------------------------------

    customers = data["Customer_Details"].copy()
    loans = data["Loan_Applications"].copy()
    repayments = data["Repayment_History"].copy()
    branches = data["Branch_Details"].copy()

    # --------------------------------------------------
    # 2. NUMERIC DATA CONVERSION
    # --------------------------------------------------

    loan_numeric_columns = [
        "Loan_Amount",
        "Outstanding_Amount",
        "Overdue_Amount",
        "EMI_Amount",
    ]

    repayment_numeric_columns = [
        "Amount_Due",
        "Amount_Paid",
        "Outstanding_Amount",
        "Overdue_Amount",
        "Overdue_Days",
    ]

    loans = convert_numeric(
        loans,
        loan_numeric_columns
    )

    repayments = convert_numeric(
        repayments,
        repayment_numeric_columns
    )

    # --------------------------------------------------
    # 3. CATEGORY STANDARDIZATION
    # --------------------------------------------------

    for column in ["Loan_Status", "Risk_Category"]:

        if column in loans.columns:

            loans[column] = clean_category(
                loans[column]
            )

        else:

            loans[column] = "Unknown"

    if "Payment_Status" in repayments.columns:

        repayments["Payment_Status"] = clean_category(
            repayments["Payment_Status"]
        )

    else:

        repayments["Payment_Status"] = "Unknown"

    # --------------------------------------------------
    # 4. OVERALL PORTFOLIO KPIs
    # --------------------------------------------------

    total_customers = (
        customers["Customer_ID"].nunique()
    )

    total_loans = (
        loans["Loan_ID"].nunique()
    )

    total_loan_amount = (
        loans["Loan_Amount"].sum()
    )

    total_outstanding = (
        loans["Outstanding_Amount"].sum()
    )

    total_overdue = (
        loans["Overdue_Amount"].sum()
    )

    # --------------------------------------------------
    # 5. REPAYMENT PERFORMANCE
    # --------------------------------------------------

    total_amount_due = (
        repayments["Amount_Due"].sum()
    )

    total_amount_paid = (
        repayments["Amount_Paid"].sum()
    )

    repayment_rate = (

        total_amount_paid / total_amount_due * 100

        if total_amount_due > 0

        else 0

    )

    # --------------------------------------------------
    # 6. OVERDUE ACCOUNTS
    # --------------------------------------------------

    overdue_accounts = (

        loans.loc[
            loans["Overdue_Amount"] > 0,
            "Loan_ID"
        ].nunique()

    )

    # --------------------------------------------------
    # 7. LOAN APPLICATION STATUS DISTRIBUTION
    # --------------------------------------------------

    loan_status_distribution = (

        loans["Loan_Status"]
        .value_counts()
        .to_dict()

    )

    # --------------------------------------------------
    # 8. LOAN RISK DISTRIBUTION
    # --------------------------------------------------

    risk_distribution = (

        loans["Risk_Category"]
        .value_counts()
        .to_dict()

    )

    # --------------------------------------------------
    # 9. REPAYMENT STATUS DISTRIBUTION
    # --------------------------------------------------

    repayment_status_distribution = (

        repayments["Payment_Status"]
        .value_counts()
        .to_dict()

    )

    # --------------------------------------------------
    # 10. BRANCH-WISE LOAN PERFORMANCE
    # --------------------------------------------------

    branch_summary = (

        loans.groupby(
            "Branch_ID",
            dropna=False
        )

        .agg(

            Total_Loans=(
                "Loan_ID",
                "nunique"
            ),

            Total_Loan_Amount=(
                "Loan_Amount",
                "sum"
            ),

            Outstanding_Amount=(
                "Outstanding_Amount",
                "sum"
            ),

            Overdue_Amount=(
                "Overdue_Amount",
                "sum"
            ),

        )

        .reset_index()

    )

    branch_columns = [
        "Branch_ID",
        "Branch_Name",
        "City",
        "Region"
    ]

    available_branch_columns = [
        col for col in branch_columns
        if col in branches.columns
    ]

    branch_summary = branch_summary.merge(

        branches[available_branch_columns].drop_duplicates(
            subset=["Branch_ID"]
        ),

        on="Branch_ID",

        how="left"

    )

    for column in [
        "Branch_Name",
        "City",
        "Region"
    ]:

        if column not in branch_summary.columns:

            branch_summary[column] = "Unknown"

        branch_summary[column] = (
            branch_summary[column]
            .fillna("Unknown")
        )

    branch_summary = branch_summary[

        [
            "Branch_ID",
            "Branch_Name",
            "City",
            "Region",
            "Total_Loans",
            "Total_Loan_Amount",
            "Outstanding_Amount",
            "Overdue_Amount",
        ]

    ]

    # --------------------------------------------------
    # 11. MONTHLY REPAYMENT TREND
    # --------------------------------------------------

    for column in ["Due_Date", "Payment_Date"]:

        if column in repayments.columns:

            repayments[column] = pd.to_datetime(

                repayments[column],

                errors="coerce",

                dayfirst=True

            )

        else:

            repayments[column] = pd.NaT

    # Monthly amount due

    due_data = repayments.dropna(
        subset=["Due_Date"]
    ).copy()

    due_data["Month"] = (

        due_data["Due_Date"]
        .dt.to_period("M")
        .astype(str)

    )

    monthly_due = (

        due_data.groupby(
            "Month",
            as_index=False
        )["Amount_Due"]

        .sum()

    )

    # Monthly amount paid

    paid_data = repayments.dropna(
        subset=["Payment_Date"]
    ).copy()

    paid_data["Month"] = (

        paid_data["Payment_Date"]
        .dt.to_period("M")
        .astype(str)

    )

    monthly_paid = (

        paid_data.groupby(
            "Month",
            as_index=False
        )["Amount_Paid"]

        .sum()

    )

    # Combine monthly values

    monthly_repayment_trend = (

        monthly_due.merge(

            monthly_paid,

            on="Month",

            how="outer"

        )

        .fillna(0)

        .sort_values("Month")

        .reset_index(drop=True)

    )

    monthly_repayment_trend[
        ["Amount_Due", "Amount_Paid"]
    ] = monthly_repayment_trend[
        ["Amount_Due", "Amount_Paid"]
    ].astype(float)

    # --------------------------------------------------
    # 12. DATA QUALITY CHECKS
    # --------------------------------------------------

    repayment_overpayment_records = int(

        (
            repayments["Amount_Paid"]
            > repayments["Amount_Due"]
        ).sum()

    )

    negative_loan_amount_records = int(

        (
            loans["Loan_Amount"] < 0
        ).sum()

    )

    negative_outstanding_records = int(

        (
            loans["Outstanding_Amount"] < 0
        ).sum()

    )

    # --------------------------------------------------
    # 13. RETURN ALL FINANCIAL RESULTS
    # --------------------------------------------------

    kpis = {

        "total_customers": int(
            total_customers
        ),

        "total_loans": int(
            total_loans
        ),

        "total_loan_amount": float(
            total_loan_amount
        ),

        "total_outstanding": float(
            total_outstanding
        ),

        "total_overdue": float(
            total_overdue
        ),

        "total_amount_due": float(
            total_amount_due
        ),

        "total_amount_paid": float(
            total_amount_paid
        ),

        "repayment_rate": float(
            repayment_rate
        ),

        "overdue_accounts": int(
            overdue_accounts
        ),

        "loan_status_distribution": (
            loan_status_distribution
        ),

        "risk_distribution": (
            risk_distribution
        ),

        "repayment_status_distribution": (
            repayment_status_distribution
        ),

        "branch_summary": (
            branch_summary
        ),

        "monthly_repayment_trend": (
            monthly_repayment_trend
        ),

        "repayment_overpayment_records": (
            repayment_overpayment_records
        ),

        "negative_loan_amount_records": (
            negative_loan_amount_records
        ),

        "negative_outstanding_records": (
            negative_outstanding_records
        ),

    }

    return kpis
