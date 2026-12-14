import pandas as pd
import numpy as np
import random
import os

from faker import Faker
from datetime import datetime, timedelta

# Project configuration
fake = Faker("en_IN")

Faker.seed(42)
random.seed(42)
np.random.seed(42)

TOTAL_CUSTOMERS = 500
TOTAL_LOANS = 700
TOTAL_REPAYMENTS = 3000
TOTAL_BRANCHES = 20

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

EXCEL_DIR = os.path.join(BASE_DIR, "Excel")
DOC_DIR = os.path.join(BASE_DIR, "Documentation")

os.makedirs(EXCEL_DIR, exist_ok=True)
os.makedirs(DOC_DIR, exist_ok=True)

OUTPUT_FILE = os.path.join(
    EXCEL_DIR,
    "Banking_Risk_Analysis_Raw.xlsx"
)


# Generate branch details
def generate_branches():

    branches = []

    regions = [
        "North",
        "South",
        "East",
        "West",
        "Central"
    ]

    for i in range(1, TOTAL_BRANCHES + 1):

        city = fake.city()

        branch = {
            "Branch_ID": f"BR{i:03d}",
            "Branch_Name": f"{city} Banking Branch",
            "City": city,
            "Region": random.choice(regions)
        }

        branches.append(branch)

    return pd.DataFrame(branches)

# Generate customer details
def generate_customers(branch_df):

    customers = []

    employment_types = [
        "Salaried",
        "Self-Employed",
        "Business",
        "Government",
        "Retired"
    ]

    branch_ids = branch_df["Branch_ID"].tolist()

    for i in range(1, TOTAL_CUSTOMERS + 1):

        customer = {
            "Customer_ID": f"CUST{i:04d}",
            "Customer_Name": fake.name(),
            "Age": random.randint(21, 70),
            "Employment_Type": random.choice(employment_types),
            "Monthly_Income": random.randint(15000, 250000),
            "City": fake.city(),
            "Branch_ID": random.choice(branch_ids)
        }

        customers.append(customer)

    return pd.DataFrame(customers)


# Calculate monthly EMI
def calculate_emi(principal, annual_rate, tenure):

    monthly_rate = annual_rate / (12 * 100)

    if monthly_rate == 0:
        return round(principal / tenure, 2)

    emi = (
        principal
        * monthly_rate
        * (1 + monthly_rate) ** tenure
    ) / (
        (1 + monthly_rate) ** tenure - 1
    )

    return round(emi, 2)


# Generate loan applications
def generate_loans(customer_df):

    loans = []

    loan_types = [
        "Personal",
        "Home",
        "Vehicle"
    ]

    loan_statuses = [
        "Approved",
        "Rejected",
        "Pending"
    ]

    customer_records = customer_df.to_dict("records")

    for i in range(1, TOTAL_LOANS + 1):

        customer = random.choice(customer_records)
        loan_type = random.choice(loan_types)

        if loan_type == "Personal":
            loan_amount = random.randint(50000, 1000000)

        elif loan_type == "Home":
            loan_amount = random.randint(1000000, 7500000)

        else:
            loan_amount = random.randint(200000, 2000000)

        interest_rate = round(
            random.uniform(7.0, 18.0), 2
        )

        tenure = random.choice([
            12, 24, 36, 48, 60, 84, 120, 180, 240
        ])

        emi = calculate_emi(
            loan_amount,
            interest_rate,
            tenure
        )

        application_date = fake.date_between(
            start_date=datetime(2023, 1, 1).date(),
            end_date=datetime(2025, 12, 31).date()
        )

        loan = {
            "Loan_ID": f"LOAN{i:04d}",
            "Customer_ID": customer["Customer_ID"],
            "Loan_Type": loan_type,
            "Loan_Amount": loan_amount,
            "Interest_Rate": interest_rate,
            "Loan_Tenure_Months": tenure,
            "EMI_Amount": emi,
            "Application_Date": application_date,
            "Loan_Status": random.choices(
                loan_statuses,
                weights=[75, 15, 10],
                k=1
            )[0],
            "Branch_ID": customer["Branch_ID"]
        }

        loans.append(loan)

    return pd.DataFrame(loans)


# Generate repayment history
def generate_repayments(loan_df):

    repayments = []

    approved_loans = loan_df[
        loan_df["Loan_Status"] == "Approved"
    ].to_dict("records")

    payment_types = [
        "Paid",
        "Late",
        "Partially Paid",
        "Missed"
    ]

    payment_weights = [60, 20, 12, 8]

    for i in range(1, TOTAL_REPAYMENTS + 1):

        loan = random.choice(approved_loans)

        installment_number = random.randint(
            1,
            loan["Loan_Tenure_Months"]
        )

        due_date = loan["Application_Date"] + timedelta(
            days=30 * installment_number
        )

        amount_due = loan["EMI_Amount"]

        payment_status = random.choices(
            payment_types,
            weights=payment_weights,
            k=1
        )[0]

        payment_date = None
        amount_paid = 0

        if payment_status == "Paid":

            payment_date = due_date + timedelta(
                days=random.randint(-5, 0)
            )

            amount_paid = amount_due

        elif payment_status == "Late":

            payment_date = due_date + timedelta(
                days=random.randint(1, 60)
            )

            amount_paid = amount_due

        elif payment_status == "Partially Paid":

            payment_date = due_date + timedelta(
                days=random.randint(0, 30)
            )

            amount_paid = round(
                amount_due * random.uniform(0.2, 0.8),
                2
            )

        repayment = {
            "Repayment_ID": f"REP{i:05d}",
            "Loan_ID": loan["Loan_ID"],
            "Due_Date": due_date,
            "Payment_Date": payment_date,
            "Amount_Due": amount_due,
            "Amount_Paid": amount_paid,
            "Payment_Status": payment_status
        }

        repayments.append(repayment)

    return pd.DataFrame(repayments)


# Introduce intentional data-quality issues
def introduce_data_quality_issues(
    customer_df,
    loan_df,
    repayment_df
):

    duplicate_customer = customer_df.iloc[[0]].copy()

    customer_df = pd.concat(
        [customer_df, duplicate_customer],
        ignore_index=True
    )

    customer_df.loc[5, "City"] = np.nan
    customer_df.loc[10, "Employment_Type"] = np.nan

    loan_df["Application_Date"] = (
        loan_df["Application_Date"].astype(object)
    )

    for index in [2, 10, 25, 40, 60]:

        loan_df.loc[index, "Application_Date"] = (
            loan_df.loc[index, "Application_Date"].strftime(
                "%d/%m/%Y"
            )
        )

    loan_df.loc[3, "Loan_Status"] = "APPROVED"
    loan_df.loc[8, "Loan_Status"] = "approved "
    loan_df.loc[15, "Loan_Status"] = "Rejected "

    loan_df.loc[20, "Loan_Amount"] = -50000
    loan_df.loc[21, "Interest_Rate"] = 99.9

    repayment_df.loc[5, "Payment_Status"] = "paid"
    repayment_df.loc[10, "Payment_Status"] = "LATE"
    repayment_df.loc[15, "Payment_Status"] = "Partially Paid "

    repayment_df.loc[20, "Amount_Paid"] = np.nan
    repayment_df.loc[25, "Amount_Paid"] = -1000

    for index in [30, 45, 60]:

        repayment_df.loc[index, "Due_Date"] = (
            repayment_df.loc[index, "Due_Date"].strftime(
                "%d-%m-%Y"
            )
        )

    return customer_df, loan_df, repayment_df


# Create data-quality documentation
def create_quality_document():

    quality_notes = """
BANKING & FINANCIAL RISK ANALYTICS
PHASE 1 - DATA QUALITY ISSUES

1. Duplicate Customer_ID
   Location: Customer_Details
   Impact: Incorrect customer counts.

2. Missing City
   Location: Customer_Details
   Impact: Incomplete city analysis.

3. Missing Employment_Type
   Location: Customer_Details
   Impact: Inaccurate customer segmentation.

4. Inconsistent Application_Date formats
   Location: Loan_Applications
   Impact: Incorrect date analysis.

5. Inconsistent Loan_Status labels
   Location: Loan_Applications
   Impact: Incorrect loan status counts.

6. Negative Loan_Amount
   Location: Loan_Applications
   Impact: Incorrect financial totals.

7. Unusual Interest_Rate
   Location: Loan_Applications
   Impact: Misleading interest analysis.

8. Inconsistent Payment_Status labels
   Location: Repayment_History
   Impact: Incorrect repayment status counts.

9. Missing Amount_Paid
   Location: Repayment_History
   Impact: Inaccurate repayment calculations.

10. Negative Amount_Paid
    Location: Repayment_History
    Impact: Incorrect repayment totals.

11. Inconsistent Due_Date formats
    Location: Repayment_History
    Impact: Incorrect overdue calculations.

These issues are intentionally created for Excel cleaning.
"""

    quality_file = os.path.join(
        DOC_DIR,
        "Data_Quality_Issues.md"
    )

    with open(
        quality_file,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(quality_notes)


# Validate dataset relationships
def validate_datasets(
    branch_df,
    customer_df,
    loan_df,
    repayment_df
):

    valid_customers = set(
        customer_df["Customer_ID"]
    )

    valid_branches = set(
        branch_df["Branch_ID"]
    )

    valid_loans = set(
        loan_df["Loan_ID"]
    )

    assert loan_df["Customer_ID"].isin(
        valid_customers
    ).all(), "Invalid Customer_ID"

    assert customer_df["Branch_ID"].isin(
        valid_branches
    ).all(), "Invalid customer Branch_ID"

    assert loan_df["Branch_ID"].isin(
        valid_branches
    ).all(), "Invalid loan Branch_ID"

    assert repayment_df["Loan_ID"].isin(
        valid_loans
    ).all(), "Invalid Loan_ID"


# Export datasets into one Excel workbook
def export_to_excel(
    branch_df,
    customer_df,
    loan_df,
    repayment_df
):

    with pd.ExcelWriter(
        OUTPUT_FILE,
        engine="openpyxl"
    ) as writer:

        customer_df.to_excel(
            writer,
            sheet_name="Customer_Details",
            index=False
        )

        loan_df.to_excel(
            writer,
            sheet_name="Loan_Applications",
            index=False
        )

        repayment_df.to_excel(
            writer,
            sheet_name="Repayment_History",
            index=False
        )

        branch_df.to_excel(
            writer,
            sheet_name="Branch_Details",
            index=False
        )


# Run the complete dataset generation process
def main():

    print("\nBanking Financial Risk Analytics")
    print("Dataset generation started...\n")

    print("Generating branch details...")
    branch_df = generate_branches()

    print("Generating customer details...")
    customer_df = generate_customers(branch_df)

    print("Generating loan applications...")
    loan_df = generate_loans(customer_df)

    print("Generating repayment history...")
    repayment_df = generate_repayments(loan_df)

    print("\nIntroducing data-quality issues...")

    (
        customer_df,
        loan_df,
        repayment_df
    ) = introduce_data_quality_issues(
        customer_df,
        loan_df,
        repayment_df
    )

    print("Validating dataset relationships...")

    validate_datasets(
        branch_df,
        customer_df,
        loan_df,
        repayment_df
    )

    print("Creating data-quality documentation...")
    create_quality_document()

    print("Exporting datasets to Excel...")

    export_to_excel(
        branch_df,
        customer_df,
        loan_df,
        repayment_df
    )

    print("\nDataset generation completed successfully!")

    print("\nGenerated dataset records:")
    print("Customers:", len(customer_df))
    print("Loans:", len(loan_df))
    print("Repayments:", len(repayment_df))
    print("Branches:", len(branch_df))

    print("\nExcel file:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
