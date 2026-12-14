
from io import BytesIO
from pathlib import Path

from validation import validate_excel
from analysis import calculate_financial_kpis
from ai_report import (
    generate_executive_summary,
    generate_financial_insights
)
from report_builder import generate_management_report


# Load the existing cleaned workbook
excel_path = Path("..") / "Excel" / "Banking_Risk_Analysis_Final.xlsx"

with open(excel_path, "rb") as file:
    uploaded_file = BytesIO(file.read())


# Validate workbook
validation_result = validate_excel(uploaded_file)

if not validation_result["valid"]:
    raise ValueError(validation_result["errors"])


# Calculate verified financial KPIs
kpis = calculate_financial_kpis(validation_result["data"])


# Generate Python-controlled report content
executive_summary = generate_executive_summary(kpis)
financial_insights = generate_financial_insights(kpis)


# Generate Word document
report_bytes = generate_management_report(
    kpis,
    executive_summary,
    financial_insights
)


# Save report
output_folder = Path("sample_reports")
output_folder.mkdir(exist_ok=True)

output_path = output_folder / "Banking_Management_Report.docx"

with open(output_path, "wb") as file:
    file.write(report_bytes)


print("Word report generated successfully!")
print(f"Report location: {output_path}")
print(f"Report size: {len(report_bytes):,} bytes")
