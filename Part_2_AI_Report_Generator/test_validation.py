
from io import BytesIO
from validation import validate_excel

file_path = r"..\Excel\Banking_Risk_Analysis_Final.xlsx"

with open(file_path, "rb") as file:
    uploaded_file = BytesIO(file.read())

result = validate_excel(uploaded_file)

print("\n========== EXCEL VALIDATION RESULT ==========")
print("Valid:", result["valid"])

print("\nErrors:")
for error in result["errors"]:
    print("-", error)

print("\nWarnings:")
for warning in result["warnings"]:
    print("-", warning)

print("\nRecord Counts:")
for sheet, count in result["record_counts"].items():
    print(f"{sheet}: {count} records")

print("\nValidation completed.")
