
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from io import BytesIO

from validation import validate_excel
from analysis import calculate_financial_kpis

from ai_report import (
    generate_executive_summary,
    generate_financial_insights,
    answer_management_question
)

from report_builder import generate_management_report


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Banking Financial Risk Analytics",
    page_icon="🏦",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM FORMATTING
# --------------------------------------------------

def format_inr(value):
    return f"₹{value:,.2f}"


# --------------------------------------------------
# APPLICATION HEADER
# --------------------------------------------------

st.title("🏦 Banking & Financial Risk Analytics")

st.write(
    "Financial analysis, loan portfolio monitoring "
    "and management report generation."
)

st.divider()


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a Section",
    [
        "Upload Data",
        "Financial Dashboard",
        "Ask Questions",
        "Generate Report",
        "Scenario Analysis"
    ]
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "kpis" not in st.session_state:
    st.session_state.kpis = None

if "data" not in st.session_state:
    st.session_state.data = None

if "file_name" not in st.session_state:
    st.session_state.file_name = None

if "record_counts" not in st.session_state:
    st.session_state.record_counts = None

if "validation_warnings" not in st.session_state:
    st.session_state.validation_warnings = []

if "validation_success" not in st.session_state:
    st.session_state.validation_success = False




# --------------------------------------------------
# UPLOAD DATA
# --------------------------------------------------

if page == "Upload Data":

    st.header("📂 Upload Banking Excel Data")

    st.write(
        "Upload the cleaned Banking Risk Analysis Excel workbook."
    )

    uploaded_file = st.file_uploader(
        "Choose Excel Workbook",
        type=["xlsx"]
    )

    if uploaded_file is not None:

        if st.button("Validate and Analyse Workbook"):

            with st.spinner("Validating workbook..."):

                result = validate_excel(uploaded_file)

            if result["valid"]:

                with st.spinner("Calculating financial indicators..."):

                    kpis = calculate_financial_kpis(
                        result["data"]
                    )

                # Save everything in session state

                st.session_state.data = result["data"]
                st.session_state.kpis = kpis
                st.session_state.file_name = uploaded_file.name
                st.session_state.record_counts = result["record_counts"]
                st.session_state.validation_warnings = result["warnings"]
                st.session_state.validation_success = True

                # Clear previously generated report

                if "report_bytes" in st.session_state:
                    del st.session_state.report_bytes

                st.success("Workbook validated successfully!")

            else:

                st.session_state.data = None
                st.session_state.kpis = None
                st.session_state.file_name = None
                st.session_state.record_counts = None
                st.session_state.validation_warnings = []
                st.session_state.validation_success = False

                st.error("Workbook validation failed.")

                for error in result["errors"]:
                    st.write(f"- {error}")

    # Display previously validated workbook

    if st.session_state.validation_success:

        st.divider()

        st.success("Workbook validated successfully!")

        st.subheader("Uploaded Workbook")

        st.write(f"**File:** {st.session_state.file_name}")

        st.subheader("Record Counts")

        counts_df = pd.DataFrame(
            list(st.session_state.record_counts.items()),
            columns=["Sheet", "Records"]
        )

        st.dataframe(
            counts_df,
            use_container_width=True,
            hide_index=True
        )

        if st.session_state.validation_warnings:

            st.warning("Validation Warnings")

            for warning in st.session_state.validation_warnings:
                st.write(f"- {warning}")

        st.info(
            "Your workbook is ready. "
            "Open Financial Dashboard to view the results."
        )

# --------------------------------------------------
# CHECK DATA AVAILABILITY
# --------------------------------------------------

data_ready = st.session_state.kpis is not None


# --------------------------------------------------
# FINANCIAL DASHBOARD
# --------------------------------------------------

if page == "Financial Dashboard":

    st.header("📊 Financial Dashboard")

    if not data_ready:

        st.warning(
            "Please upload and validate your Excel workbook first."
        )

    else:

        kpis = st.session_state.kpis

        st.caption(
            f"Source workbook: {st.session_state.file_name}"
        )

        # Main KPI cards

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Customers",
            f"{kpis['total_customers']:,}"
        )

        col2.metric(
            "Loan Applications",
            f"{kpis['total_loans']:,}"
        )

        col3.metric(
            "Repayment Rate",
            f"{kpis['repayment_rate']:.2f}%"
        )

        col4.metric(
            "Overdue Loan Accounts",
            f"{kpis['overdue_accounts']:,}"
        )

        st.divider()

        # Financial amounts

        st.subheader("Financial Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Loan Application Amount",
            format_inr(kpis["total_loan_amount"])
        )

        col2.metric(
            "Outstanding Amount",
            format_inr(kpis["total_outstanding"])
        )

        col3.metric(
            "Overdue Amount",
            format_inr(kpis["total_overdue"])
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "Total Amount Due",
            format_inr(kpis["total_amount_due"])
        )

        col2.metric(
            "Total Amount Paid",
            format_inr(kpis["total_amount_paid"])
        )

        st.caption(
            "Loan application amount includes approved, rejected "
            "and pending applications. It is not approved disbursement."
        )

        st.divider()

        # Loan application status

        st.subheader("Loan Application Status")

        loan_status_df = pd.DataFrame(
            list(kpis["loan_status_distribution"].items()),
            columns=["Status", "Applications"]
        )

        st.bar_chart(
            loan_status_df.set_index("Status")
        )

        # Risk distribution

        st.subheader("Loan Risk Distribution")

        risk_df = pd.DataFrame(
            list(kpis["risk_distribution"].items()),
            columns=["Risk Category", "Applications"]
        )

        st.bar_chart(
            risk_df.set_index("Risk Category")
        )

        st.caption(
            "Risk distribution counts loan applications, not customers."
        )

        # Repayment record status

        st.subheader("Repayment Record Status")

        repayment_df = pd.DataFrame(
            list(kpis["repayment_status_distribution"].items()),
            columns=["Payment Status", "Records"]
        )

        st.bar_chart(
            repayment_df.set_index("Payment Status")
        )

        st.caption(
            "Repayment status counts represent repayment records, "
            "not unique loans or customers."
        )

        st.divider()


        # Monthly Repayment Trend

        st.subheader("Monthly Repayment Trend")

        monthly_trend = kpis.get("monthly_repayment_trend")

        if monthly_trend is not None and not monthly_trend.empty:

            monthly_chart_df = monthly_trend.set_index("Month")

            st.line_chart(
                monthly_chart_df[
                    ["Amount_Due", "Amount_Paid"]
                ],
                use_container_width=True
            )

            st.caption(
                "Monthly amount due is grouped by Due Date, "
                "while monthly amount paid is grouped by Payment Date."
            )

        else:

            st.info("Monthly repayment trend is unavailable.")

        st.divider()


        # Branch summary

        st.subheader("Branch Performance")

        branch_summary = kpis.get("branch_summary")

        if branch_summary is not None:

            st.dataframe(
                branch_summary,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("Branch summary is unavailable.")


# --------------------------------------------------
# ASK MANAGEMENT QUESTIONS
# --------------------------------------------------

if page == "Ask Questions":

    st.header("💬 Ask Management Questions")

    if not data_ready:

        st.warning(
            "Please upload and validate your Excel workbook first."
        )

    else:

        kpis = st.session_state.kpis

        st.write(
            "Ask questions about the verified banking indicators."
        )

        question = st.text_input(
            "Enter your management question",
            placeholder="What does the current repayment performance indicate?"
        )

        if st.button("Get Answer"):

            if question.strip():

                with st.spinner("Analysing your question..."):

                    answer = answer_management_question(
                        question,
                        kpis
                    )

                st.subheader("Management Answer")

                st.write(answer)

            else:

                st.warning("Please enter a question.")

        st.divider()

        st.subheader("Suggested Questions")

        suggested_questions = [
            "What does the current repayment performance indicate?",
            "What is the current overdue exposure?",
            "Explain the loan risk distribution.",
            "What is the loan application status?",
            "How many overdue loan accounts are present?"
        ]

        for item in suggested_questions:

            if st.button(item, key=item):

                answer = answer_management_question(
                    item,
                    kpis
                )

                st.write(answer)


# --------------------------------------------------
# GENERATE MANAGEMENT REPORT
# --------------------------------------------------

if page == "Generate Report":

    st.header("📄 Generate Management Report")

    if not data_ready:

        st.warning(
            "Please upload and validate your Excel workbook first."
        )

    else:

        kpis = st.session_state.kpis

        st.write(
            "Generate a downloadable Word report "
            "using verified Python calculations."
        )

        if st.button("Generate Word Management Report"):

            with st.spinner("Preparing management report..."):

                executive_summary = generate_executive_summary(
                    kpis
                )

                financial_insights = generate_financial_insights(
                    kpis
                )

                report_bytes = generate_management_report(
                    kpis,
                    executive_summary,
                    financial_insights
                )

                st.session_state.report_bytes = report_bytes

            st.success("Management report generated successfully!")

        if "report_bytes" in st.session_state:

            st.download_button(
                label="⬇️ Download Word Report",
                data=st.session_state.report_bytes,
                file_name="Banking_Management_Report.docx",
                mime=(
                    "application/vnd.openxmlformats-officedocument."
                    "wordprocessingml.document"
                )
            )



# --------------------------------------------------
# SCENARIO ANALYSIS
# --------------------------------------------------

if page == "Scenario Analysis":

    st.header("🎯 Banking Scenario Analysis")

    if not data_ready:

        st.warning(
            "Please upload and validate your Excel workbook first."
        )

    else:

        kpis = st.session_state.kpis

        st.write(
            "Explore hypothetical financial improvements "
            "using the verified banking indicators."
        )

        st.caption(
            "All scenarios are simulations, not forecasts "
            "or guaranteed financial outcomes."
        )

        st.divider()

        # ------------------------------------------
        # SCENARIO 1: OVERDUE AMOUNT REDUCTION
        # ------------------------------------------

        st.subheader("1. Overdue Amount Reduction")

        overdue_reduction = st.slider(
            "Expected overdue reduction (%)",
            min_value=5,
            max_value=50,
            value=10,
            step=5,
            key="overdue_reduction"
        )

        current_overdue = kpis["total_overdue"]

        overdue_reduction_amount = (
            current_overdue * overdue_reduction / 100
        )

        remaining_overdue = (
            current_overdue - overdue_reduction_amount
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Current Overdue",
            format_inr(current_overdue)
        )

        col2.metric(
            "Potential Reduction",
            format_inr(overdue_reduction_amount)
        )

        col3.metric(
            "Remaining Overdue",
            format_inr(remaining_overdue)
        )

        st.divider()

        # ------------------------------------------
        # SCENARIO 2: REPAYMENT RECOVERY
        # ------------------------------------------

        st.subheader("2. Repayment Recovery Simulation")

        recovery_percentage = st.slider(
            "Percentage of overdue amount recovered (%)",
            min_value=5,
            max_value=50,
            value=20,
            step=5,
            key="recovery_percentage"
        )

        recovery_amount = (
            current_overdue * recovery_percentage / 100
        )

        current_amount_paid = kpis["total_amount_paid"]
        total_amount_due = kpis["total_amount_due"]

        projected_amount_paid = (
            current_amount_paid + recovery_amount
        )

        projected_repayment_rate = (
            projected_amount_paid / total_amount_due * 100
            if total_amount_due > 0 else 0
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Current Amount Paid",
            format_inr(current_amount_paid)
        )

        col2.metric(
            "Additional Recovery",
            format_inr(recovery_amount)
        )

        col3.metric(
            "Projected Amount Paid",
            format_inr(projected_amount_paid)
        )

        st.metric(
            "Projected Repayment Rate",
            f"{projected_repayment_rate:.2f}%"
        )

        st.divider()

        # ------------------------------------------
        # SCENARIO 3: REPAYMENT RATE IMPROVEMENT
        # ------------------------------------------

        st.subheader("3. Repayment Rate Improvement")

        current_repayment_rate = kpis["repayment_rate"]

        rate_improvement = st.slider(
            "Target repayment rate improvement (percentage points)",
            min_value=1,
            max_value=10,
            value=5,
            step=1,
            key="rate_improvement"
        )

        target_repayment_rate = min(
            current_repayment_rate + rate_improvement,
            100
        )

        target_amount_paid = (
            total_amount_due * target_repayment_rate / 100
        )

        additional_payment_required = max(
            0,
            target_amount_paid - current_amount_paid
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Current Repayment Rate",
            f"{current_repayment_rate:.2f}%"
        )

        col2.metric(
            "Target Repayment Rate",
            f"{target_repayment_rate:.2f}%"
        )

        col3.metric(
            "Additional Payment Required",
            format_inr(additional_payment_required)
        )

        st.divider()

        # ------------------------------------------
        # SCENARIO 4: OVERDUE ACCOUNT REDUCTION
        # ------------------------------------------

        st.subheader("4. Overdue Account Reduction")

        account_reduction_percentage = st.slider(
            "Target overdue account reduction (%)",
            min_value=5,
            max_value=50,
            value=20,
            step=5,
            key="account_reduction"
        )

        current_overdue_accounts = kpis["overdue_accounts"]

        accounts_reduced = round(
            current_overdue_accounts
            * account_reduction_percentage / 100
        )

        remaining_overdue_accounts = max(
            0,
            current_overdue_accounts - accounts_reduced
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Current Overdue Accounts",
            f"{current_overdue_accounts:,}"
        )

        col2.metric(
            "Potential Accounts Reduced",
            f"{accounts_reduced:,}"
        )

        col3.metric(
            "Remaining Overdue Accounts",
            f"{remaining_overdue_accounts:,}"
        )

        st.divider()

        # ------------------------------------------
        # MANAGEMENT INTERPRETATION
        # ------------------------------------------

        st.subheader("Management Interpretation")

        st.write(
            f"""
            - **Overdue reduction:** A hypothetical {overdue_reduction}%
              reduction would lower overdue exposure by
              {format_inr(overdue_reduction_amount)}.

            - **Repayment recovery:** Recovering {recovery_percentage}%
              of the current overdue amount would generate an
              additional {format_inr(recovery_amount)}.

            - **Repayment improvement:** The target repayment rate
              is {target_repayment_rate:.2f}%, requiring an additional
              {format_inr(additional_payment_required)} in payments
              under the current amount-due assumption.

            - **Account reduction:** A {account_reduction_percentage}%
              reduction target represents approximately
              {accounts_reduced:,} fewer overdue accounts.
            """
        )

        st.info(
            "Important: These are independent hypothetical scenarios. "
            "They do not modify the original Excel workbook, "
            "verified KPIs, or actual repayment records. "
            "Account reduction is an estimate, not a verified recovery."
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.sidebar.divider()


