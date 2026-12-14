
def format_inr(value):
    return f"₹{value:,.2f}"


def build_verified_context(kpis):
    return {
        "total_customers": kpis["total_customers"],
        "total_loan_applications": kpis["total_loans"],
        "loan_application_amount": kpis["total_loan_amount"],
        "outstanding_amount": kpis["total_outstanding"],
        "overdue_amount": kpis["total_overdue"],
        "amount_due": kpis["total_amount_due"],
        "amount_paid": kpis["total_amount_paid"],
        "repayment_rate": kpis["repayment_rate"],
        "overdue_accounts": kpis["overdue_accounts"],
        "loan_status_distribution": kpis["loan_status_distribution"],
        "risk_distribution": kpis["risk_distribution"],
        "repayment_status_distribution": kpis[
            "repayment_status_distribution"
        ],
    }


def generate_executive_summary(kpis):

    context = build_verified_context(kpis)

    return f"""
EXECUTIVE SUMMARY

Customer and Loan Portfolio
The institution has {context['total_customers']} unique customers
and {context['total_loan_applications']} loan applications.

The total loan application amount is
{format_inr(context['loan_application_amount'])}.
This includes approved, rejected and pending applications.
It must not be interpreted as approved loan disbursement.

Repayment Performance
The total amount due is {format_inr(context['amount_due'])}.
The total amount paid is {format_inr(context['amount_paid'])}.
The calculated repayment rate is {context['repayment_rate']:.2f}%.

Outstanding and Overdue Exposure
The total outstanding amount is
{format_inr(context['outstanding_amount'])}.
The total overdue amount is
{format_inr(context['overdue_amount'])}.
There are {context['overdue_accounts']} unique loan accounts
with an overdue amount greater than zero.

Management Considerations
Management should review overdue accounts, monitor repayment
performance and examine the loan risk distribution.
All follow-up decisions require appropriate human review.
"""


def generate_financial_insights(kpis):

    risk = kpis["risk_distribution"]
    loan_status = kpis["loan_status_distribution"]
    repayment_status = kpis["repayment_status_distribution"]

    observations = [

        {
            "evidence": [
                f"Amount due: {format_inr(kpis['total_amount_due'])}",
                f"Amount paid: {format_inr(kpis['total_amount_paid'])}",
                f"Repayment rate: {kpis['repayment_rate']:.2f}%"
            ],

            "interpretation": (
                "The repayment rate represents total amount paid "
                "divided by total amount due."
            ),

            "recommendation": (
                "Monitor repayment performance and investigate "
                "payment delays using detailed repayment records."
            )
        },

        {
            "evidence": [
                f"Overdue amount: {format_inr(kpis['total_overdue'])}",
                f"Overdue loan accounts: {kpis['overdue_accounts']}"
            ],

            "interpretation": (
                "These figures represent the loan-level overdue "
                "exposure and the number of unique loans with "
                "overdue amounts."
            ),

            "recommendation": (
                "Review overdue accounts and conduct "
                "human-led follow-up."
            )
        },

        {
            "evidence": [
                f"{category}: {count} loan applications"
                for category, count in risk.items()
            ],

            "interpretation": (
                "These counts represent loan applications, "
                "not unique customers."
            ),

            "recommendation": (
                "Review risk classifications and monitor "
                "higher-risk applications through the established "
                "risk management process."
            )
        },

        {
            "evidence": [
                f"{status}: {count} repayment records"
                for status, count in repayment_status.items()
            ],

            "interpretation": (
                "These figures count repayment records, "
                "not unique loans or customers."
            ),

            "recommendation": (
                "Review late, partially paid and missed repayment "
                "records to identify cases requiring follow-up."
            )
        },

        {
            "evidence": [
                f"{status}: {count} applications"
                for status, count in loan_status.items()
            ],

            "interpretation": (
                "These figures describe application statuses. "
                "They do not represent repayment performance."
            ),

            "recommendation": (
                "Monitor pending applications and periodically "
                "review the application processing workflow."
            )
        }

    ]

    return observations


def answer_management_question(question, kpis):

    q = question.lower()

    if "repayment" in q or "payment" in q:

        return f"""
REPAYMENT PERFORMANCE

Total amount due: {format_inr(kpis['total_amount_due'])}
Total amount paid: {format_inr(kpis['total_amount_paid'])}
Repayment rate: {kpis['repayment_rate']:.2f}%

Repayment record distribution:
{chr(10).join(f"- {status}: {count} records"
              for status, count
              in kpis['repayment_status_distribution'].items())}

The repayment rate is calculated as total amount paid
divided by total amount due, multiplied by 100.

These repayment status counts represent repayment records,
not unique loans or customers.
"""

    elif "overdue" in q:

        return f"""
OVERDUE EXPOSURE

Total overdue amount: {format_inr(kpis['total_overdue'])}
Overdue loan accounts: {kpis['overdue_accounts']}

Overdue accounts count unique loans with an overdue
amount greater than zero.

Review the affected loan records before deciding
on collection or recovery actions.
"""

    elif "risk" in q:

        return f"""
LOAN RISK DISTRIBUTION

{chr(10).join(f"- {category}: {count} applications"
              for category, count
              in kpis['risk_distribution'].items())}

These counts represent loan applications, not customers.
The available aggregate data does not establish
risk-category-specific overdue exposure.
"""

    elif "application" in q or "loan status" in q:

        return f"""
LOAN APPLICATION STATUS

Total applications: {kpis['total_loans']}

{chr(10).join(f"- {status}: {count} applications"
              for status, count
              in kpis['loan_status_distribution'].items())}

The total application amount includes all application
statuses and is not the same as approved disbursement.
"""

    else:

        return """
The question cannot be answered reliably using the
current predefined analysis.

Available analysis topics include:
- Repayment performance
- Overdue exposure
- Loan risk distribution
- Loan application status

Please ask a question about one of these topics.
"""
