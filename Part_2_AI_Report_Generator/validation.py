
import pandas as pd
from io import BytesIO

# Required worksheets and their essential columns
REQUIRED_COLUMNS = {
    "Customer_Details": [
        "Customer_ID",
        "Customer_Name",
        "Age",
        "Employment_Type",
        "Monthly_Income",
        "City",
        "Branch_ID",
        "Loan_Count",
        "Total_Loan_Amount",
        "Max_Overdue_Days",
        "Customer_Risk",
    ],

    "Loan_Applications": [
        "Loan_ID",
        "Customer_ID",
        "Loan_Type",
        "Loan_Amount",
        "Interest_Rate",
        "Loan_Tenure_Months",
        "EMI_Amount",
        "Application_Date",
        "Loan_Status",
        "Branch_ID",
        "Outstanding_Amount",
        "Overdue_Amount",
        "Max_Overdue_Days",
        "Risk_Category",
        "Repayment_Records",
    ],

    "Repayment_History": [
        "Repayment_ID",
        "Loan_ID",
        "Due_Date",
        "Payment_Date",
        "Amount_Due",
        "Amount_Paid",
        "Payment_Status",
        "Loan_Type",
        "Branch_ID",
        "Outstanding_Amount",
        "Overdue_Amount",
        "Overdue_Days",
        "Repayment_Class",
        "Risk_Category",
        "Needs_Review",
        "Date_Check",
    ],

    "Branch_Details": [
        "Branch_ID",
        "Branch_Name",
        "City",
        "Region",
    ],
}


def validate_excel(uploaded_file):

    result = {
        "valid": False,
        "errors": [],
        "warnings": [],
        "record_counts": {},
        "data": {},
    }

    try:
        excel = pd.ExcelFile(BytesIO(uploaded_file.getvalue()))

        available_sheets = excel.sheet_names

        # Check required worksheets
        for sheet in REQUIRED_COLUMNS:

            if sheet not in available_sheets:
                result["errors"].append(
                    f"Missing worksheet: {sheet}"
                )

        if result["errors"]:
            return result

        # Read and validate core worksheets
        for sheet, required_columns in REQUIRED_COLUMNS.items():

            df = pd.read_excel(
                excel,
                sheet_name=sheet,
                usecols=lambda column: (
                    column in required_columns
                ),
            )

            missing_columns = [
                column
                for column in required_columns
                if column not in df.columns
            ]

            if missing_columns:
                result["errors"].append(
                    f"{sheet}: Missing columns: "
                    + ", ".join(missing_columns)
                )
                continue

            # Keep columns in the defined order
            df = df[required_columns].copy()

            # Remove completely empty rows
            df = df.dropna(how="all")

            result["data"][sheet] = df
            result["record_counts"][sheet] = len(df)

        result["valid"] = len(result["errors"]) == 0

    except Exception as error:
        result["errors"].append(
            f"Unable to read Excel workbook: {error}"
        )

    return result
