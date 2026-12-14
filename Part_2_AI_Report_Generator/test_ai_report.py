
from io import BytesIO

from validation import validate_excel
from analysis import calculate_financial_kpis
from ai_report import (
    generate_executive_summary,
    generate_financial_insights,
    answer_management_question
)

# Load the existing Excel workbook
file_path = r"..\Excel\Banking_Risk_Analysis_Final.xlsx"

with open(file_path, "rb") as file:
    uploaded_file = BytesIO(file.read())

# Validate and calculate KPIs
validation_result = validate_excel(uploaded_file)

if not validation_result["valid"]:
    print("Excel validation failed:", validation_result["errors"])
    raise SystemExit(1)

kpis = calculate_financial_kpis(validation_result["data"])

# Test 1: Executive Summary
print("\n========== AI EXECUTIVE SUMMARY ==========")
summary = generate_executive_summary(kpis)
print(summary)

# Test 2: Financial Insights
print("\n========== FIVE FINANCIAL OBSERVATIONS ==========")
insights = generate_financial_insights(kpis)
print(insights)

# Test 3: Management Question
print("\n========== MANAGEMENT QUESTION ==========")
question = "What does the current repayment performance indicate?"
answer = answer_management_question(question, kpis)
print("Question:", question)
print("AI Answer:", answer)

print("\nAI testing completed.")
