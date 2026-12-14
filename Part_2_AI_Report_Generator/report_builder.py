
from io import BytesIO
from datetime import datetime

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_SECTION


# ============================================================
# 1. FORMATTING FUNCTIONS
# ============================================================

def format_inr(value):
    """Format a numeric value in Indian Rupees."""

    return f"₹{float(value):,.2f}"


def add_heading(document, text, level=1):
    """Add a formatted heading to the Word document."""

    heading = document.add_heading(text, level=level)

    for run in heading.runs:
        run.font.name = "Arial"
        run.font.color.rgb = RGBColor(31, 78, 121)

    return heading


def add_table(document, headers, rows):
    """Create a formatted table in the Word document."""

    table = document.add_table(
        rows=1,
        cols=len(headers)
    )

    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Header row
    header_cells = table.rows[0].cells

    for index, header in enumerate(headers):

        cell = header_cells[index]
        cell.text = str(header)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.bold = True
                run.font.name = "Arial"
                run.font.size = Pt(9)
                run.font.color.rgb = RGBColor(255, 255, 255)

        # Header background
        shading = cell._tc.get_or_add_tcPr()

        from docx.oxml import parse_xml
        from docx.oxml.ns import nsdecls

        shading.append(
            parse_xml(
                r'<w:shd {} w:fill="1F4E79"/>'.format(
                    nsdecls("w")
                )
            )
        )

    # Data rows
    for row_data in rows:

        cells = table.add_row().cells

        for index, value in enumerate(row_data):

            cells[index].text = str(value)
            cells[index].vertical_alignment = (
                WD_CELL_VERTICAL_ALIGNMENT.CENTER
            )

            for paragraph in cells[index].paragraphs:
                for run in paragraph.runs:
                    run.font.name = "Arial"
                    run.font.size = Pt(8)

    document.add_paragraph()

    return table


def add_text_section(document, heading, text):
    """Add a heading and paragraph."""

    add_heading(document, heading, level=2)
    document.add_paragraph(str(text))


def add_distribution_table(document, title, distribution):
    """Add a distribution table from a dictionary."""

    add_heading(document, title, level=2)

    if distribution:

        rows = [
            [category, count]
            for category, count in distribution.items()
        ]

        add_table(
            document,
            ["Category", "Count"],
            rows
        )

    else:
        document.add_paragraph("Data is not available.")


# ============================================================
# 2. GENERATE MANAGEMENT REPORT
# ============================================================

def generate_management_report(
    kpis,
    executive_summary,
    financial_insights
):
    """
    Generate a complete Banking Financial Risk
    Management Report in Microsoft Word format.

    Returns:
        Word document as bytes.
    """

    document = Document()

    # --------------------------------------------------------
    # DOCUMENT PAGE SETTINGS
    # --------------------------------------------------------

    section = document.sections[0]

    section.top_margin = Inches(0.65)
    section.bottom_margin = Inches(0.65)
    section.left_margin = Inches(0.65)
    section.right_margin = Inches(0.65)

    # Default font
    styles = document.styles

    styles["Normal"].font.name = "Arial"
    styles["Normal"].font.size = Pt(10)

    # --------------------------------------------------------
    # COVER PAGE
    # --------------------------------------------------------

    title = document.add_paragraph()

    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    run = title.add_run(
        "BANKING & FINANCIAL RISK ANALYTICS"
    )

    run.bold = True
    run.font.name = "Arial"
    run.font.size = Pt(24)
    run.font.color.rgb = RGBColor(31, 78, 121)

    subtitle = document.add_paragraph()

    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

    run = subtitle.add_run(
        "AI-Powered Financial Analysis & Management Report"
    )

    run.font.size = Pt(15)
    run.italic = True

    document.add_paragraph()
    document.add_paragraph()

    metadata = [
        [
            "Report Generated",
            datetime.now().strftime("%d-%m-%Y %H:%M")
        ],
        [
            "Data Source",
            "Banking_Risk_Analysis_Final.xlsx"
        ],
        [
            "Currency",
            "Indian Rupees (INR)"
        ]
    ]

    add_table(
        document,
        ["Report Information", "Details"],
        metadata
    )

    document.add_page_break()

    # --------------------------------------------------------
    # 1. EXECUTIVE SUMMARY
    # --------------------------------------------------------

    add_heading(document, "1. Executive Summary")

    document.add_paragraph(
        str(executive_summary)
    )

    # --------------------------------------------------------
    # 2. LOAN PORTFOLIO OVERVIEW
    # --------------------------------------------------------

    add_heading(document, "2. Loan Portfolio Overview")

    portfolio_rows = [
        ["Total Customers", kpis["total_customers"]],
        ["Total Loan Applications", kpis["total_loans"]],
        [
            "Total Loan Application Amount",
            format_inr(kpis["total_loan_amount"])
        ],
        [
            "Total Outstanding Amount",
            format_inr(kpis["total_outstanding"])
        ],
        [
            "Total Overdue Amount",
            format_inr(kpis["total_overdue"])
        ],
        [
            "Overdue Loan Accounts",
            kpis["overdue_accounts"]
        ]
    ]

    add_table(
        document,
        ["Financial Indicator", "Verified Value"],
        portfolio_rows
    )

    document.add_paragraph(
        "Note: Total loan application amount includes approved, "
        "rejected and pending applications. It is not the same "
        "as approved loan disbursement."
    )

    # --------------------------------------------------------
    # 3. REPAYMENT PERFORMANCE
    # --------------------------------------------------------

    add_heading(document, "3. Repayment Performance")

    repayment_rows = [
        [
            "Total Amount Due",
            format_inr(kpis["total_amount_due"])
        ],
        [
            "Total Amount Paid",
            format_inr(kpis["total_amount_paid"])
        ],
        [
            "Repayment Rate",
            f'{kpis["repayment_rate"]:.2f}%'
        ]
    ]

    add_table(
        document,
        ["Repayment Indicator", "Verified Value"],
        repayment_rows
    )

    document.add_paragraph(
        "Repayment rate = Total Amount Paid / "
        "Total Amount Due × 100."
    )

    document.add_paragraph(
        "Repayment status counts represent repayment records, "
        "not unique loans or customers."
    )

    # --------------------------------------------------------
    # 4. LOAN APPLICATION STATUS
    # --------------------------------------------------------

    add_heading(document, "4. Loan Application Status")

    add_distribution_table(
        document,
        "Application Status Distribution",
        kpis.get("loan_status_distribution", {})
    )

    # --------------------------------------------------------
    # 5. LOAN RISK DISTRIBUTION
    # --------------------------------------------------------

    add_heading(document, "5. Loan Risk Distribution")

    add_distribution_table(
        document,
        "Risk Category Distribution",
        kpis.get("risk_distribution", {})
    )

    document.add_paragraph(
        "Note: Risk distribution represents loan applications, "
        "not unique customers."
    )

    # --------------------------------------------------------
    # 6. REPAYMENT RECORD STATUS
    # --------------------------------------------------------

    add_heading(document, "6. Repayment Record Status")

    add_distribution_table(
        document,
        "Repayment Status Distribution",
        kpis.get("repayment_status_distribution", {})
    )

    # --------------------------------------------------------
    # 7. BRANCH PERFORMANCE
    # --------------------------------------------------------

    add_heading(document, "7. Branch Performance")

    branch_summary = kpis.get("branch_summary")

    if branch_summary is not None and not branch_summary.empty:

        # Actual column names from analysis.py
        column_aliases = {
            "Branch ID": ["Branch_ID", "branch_id"],
            "Branch Name": ["Branch_Name", "branch_name"],
            "City": ["City", "city"],
            "Total Loans": ["Total_Loans", "total_loans"],
            "Loan Amount": [
                "Total_Loan_Amount",
                "loan_amount"
            ],
            "Outstanding Amount": [
                "Outstanding_Amount",
                "outstanding"
            ],
            "Overdue Amount": [
                "Overdue_Amount",
                "overdue"
            ]
        }

        selected_columns = {}

        # Find the actual columns
        for display_name, possible_names in column_aliases.items():

            for column in possible_names:

                if column in branch_summary.columns:

                    selected_columns[display_name] = column
                    break

        headers = list(selected_columns.keys())

        branch_rows = []

        # Prepare all branch records
        for _, branch in branch_summary.iterrows():

            row = []

            for display_name, column in selected_columns.items():

                value = branch[column]

                if display_name in [
                    "Loan Amount",
                    "Outstanding Amount",
                    "Overdue Amount"
                ]:

                    value = format_inr(value)

                elif display_name == "Total Loans":

                    value = int(value)

                row.append(value)

            branch_rows.append(row)

        # Generate branch performance table
        if headers and branch_rows:

            add_table(
                document,
                headers,
                branch_rows
            )

        else:

            document.add_paragraph(
                "Branch performance columns are not available."
            )

    else:

        document.add_paragraph(
            "Branch performance data is not available."
        )

    # --------------------------------------------------------
    # 8. FIVE MEASURABLE FINANCIAL OBSERVATIONS
    # --------------------------------------------------------

    add_heading(
        document,
        "8. Five Measurable Financial Observations"
    )

    for index, insight in enumerate(
        financial_insights,
        start=1
    ):

        add_heading(
            document,
            f"OBSERVATION {index}",
            level=2
        )

        if isinstance(insight, dict):

            document.add_paragraph(
                "Verified Evidence:",
                style="Heading 3"
            )

            evidence = insight.get("evidence", [])

            if isinstance(evidence, list):

                for item in evidence:
                    document.add_paragraph(
                        str(item),
                        style="List Bullet"
                    )

            elif evidence:
                document.add_paragraph(str(evidence))

            document.add_paragraph(
                "Interpretation:",
                style="Heading 3"
            )

            document.add_paragraph(
                str(insight.get("interpretation", ""))
            )

            document.add_paragraph(
                "Recommended Action:",
                style="Heading 3"
            )

            document.add_paragraph(
                str(insight.get("recommendation", ""))
            )

        else:

            document.add_paragraph(str(insight))

    # --------------------------------------------------------
    # 9. MANAGEMENT RECOMMENDATIONS
    # --------------------------------------------------------

    add_heading(
        document,
        "9. Management Recommendations"
    )

    recommendations = [
        "Monitor overdue loan accounts and repayment performance.",
        "Review loan applications classified under higher-risk categories.",
        "Examine late, partially paid and missed repayment records.",
        "Monitor branch-level outstanding and overdue exposure.",
        "Ensure management reviews findings before taking action."
    ]

    for recommendation in recommendations:

        document.add_paragraph(
            recommendation,
            style="List Bullet"
        )

    # --------------------------------------------------------
    # 10. METHODOLOGY AND LIMITATIONS
    # --------------------------------------------------------

    add_heading(
        document,
        "10. Methodology and Limitations"
    )

    methodology = [
        "Python and Pandas are used as the source of truth "
        "for financial calculations.",

        "Loan application measures are calculated from "
        "the Loan_Applications sheet.",

        "Repayment measures are calculated from "
        "the Repayment_History sheet.",

        "Loan-level and repayment-level measures are "
        "calculated separately to avoid duplicate counting.",

        "Loan risk distribution represents loan applications.",

        "Repayment status distribution represents repayment records.",

        "Overdue loan accounts represent unique loans with "
        "an overdue amount greater than zero.",

        "The total loan application amount includes all "
        "application statuses.",

        "The available aggregate data does not establish "
        "risk-category-specific overdue exposure.",

        "Branch names and city values are presented as supplied "
        "in the source workbook and have not been silently corrected."
    ]

    for item in methodology:

        document.add_paragraph(
            item,
            style="List Bullet"
        )

    # --------------------------------------------------------
    # 11. DATA DISCLAIMER AND HUMAN REVIEW
    # --------------------------------------------------------

    add_heading(
        document,
        "11. Data Disclaimer and Human Review"
    )

    document.add_paragraph(
        "This project uses synthetic banking data for "
        "educational and analytical purposes. It must not be "
        "interpreted as actual customer or banking information."
    )

    document.add_paragraph(
        "The report provides analytical observations and "
        "management support. It does not make automated loan "
        "approval, rejection or fraud decisions."
    )

    document.add_paragraph(
        "All risk classifications, overdue cases and management "
        "recommendations must be reviewed by authorized personnel "
        "before operational decisions are taken."
    )

    # --------------------------------------------------------
    # SAVE DOCUMENT TO MEMORY
    # --------------------------------------------------------

    output = BytesIO()

    document.save(output)

    output.seek(0)

    return output.getvalue()
