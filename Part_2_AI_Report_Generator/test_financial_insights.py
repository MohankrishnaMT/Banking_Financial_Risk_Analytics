
from ai_report import generate_financial_insights

# Sample KPI data for testing
kpis = {
    "total_amount_due": 500000,
    "total_amount_paid": 420000,
    "repayment_rate": 84.0,
    "total_overdue": 80000,
    "overdue_accounts": 12,

    "risk_distribution": {
        "Low": 20,
        "Medium": 15,
        "High": 5
    },

    "repayment_status_distribution": {
        "Paid": 30,
        "Late": 8,
        "Partially Paid": 4
    },

    "loan_status_distribution": {
        "Approved": 25,
        "Pending": 10,
        "Rejected": 5
    }
}

observations = generate_financial_insights(kpis)

print("\n========== FINANCIAL INSIGHTS TEST ==========")

print("Total observations:", len(observations))

for index, insight in enumerate(observations, start=1):
    print(f"\nOBSERVATION {index}")
    print("Evidence:", insight["evidence"])
    print("Interpretation:", insight["interpretation"])
    print("Recommendation:", insight["recommendation"])

assert len(observations) == 5
assert all(isinstance(item, dict) for item in observations)

print("\nSUCCESS: Exactly five structured observations generated.")
