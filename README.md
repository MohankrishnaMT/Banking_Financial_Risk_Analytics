# 🏦 Banking & Financial Risk Analytics Platform

### An End-to-End Financial Analytics, Business Intelligence & AI-Powered Reporting Solution

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow)
![Excel](https://img.shields.io/badge/Microsoft%20Excel-Data%20Analytics-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20Application-red)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-black)
![Status](https://img.shields.io/badge/Project-Completed%20Modules-success)

---

## 📌 1. Project Overview

The **Banking & Financial Risk Analytics Platform** is an end-to-end financial analytics project designed to analyse banking operations, monitor loan portfolio performance, evaluate repayment behaviour, identify financial risks, and generate actionable business insights.

The project combines Python, Microsoft Excel, Power BI, Streamlit, and locally hosted Large Language Models (LLMs) to create a comprehensive financial analytics solution.

It is divided into two major parts:

**Part 1 – Banking Financial Risk Analytics**
- Synthetic banking dataset generation using Python.
- Data cleaning and quality validation using Microsoft Excel.
- Financial KPI calculations and analysis.
- Interactive Power BI dashboards.
- Business insights and financial risk identification.

**Part 2 – AI-Powered Financial Report Generator**
- Excel workbook upload and validation.
- Financial KPI analysis.
- Interactive financial dashboard using Streamlit.
- AI-powered management questions and answers.
- AI-generated executive summaries and financial insights.
- Automated Word management report generation.
- Financial scenario analysis.

---

## 🎯 2. Project Objectives

1. Analyse customer profiles and loan applications.
2. Monitor overall loan portfolio performance.
3. Identify outstanding and overdue loan exposure.
4. Evaluate repayment behaviour and collection performance.
5. Identify high-risk and critical-risk loan accounts.
6. Analyse branch-wise financial performance.
7. Build interactive financial dashboards.
8. Generate automated financial reports using AI.
9. Support management decision-making through data-driven insights.
10. Improve financial monitoring and risk assessment.

---

## 🛠️ 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Data generation and financial analysis |
| Pandas | Data manipulation and processing |
| NumPy | Numerical calculations |
| Faker | Synthetic banking data generation |
| Microsoft Excel | Data cleaning and validation |
| Power BI | Interactive financial dashboards |
| DAX | Financial KPI calculations |
| Streamlit | AI report generator web application |
| Matplotlib | Financial data visualization |
| Ollama | Local LLM execution |
| Qwen 2.5:3B | AI report generation and question answering |
| Nomic Embed Text | Text embeddings |
| OpenPyXL | Excel workbook processing |
| Python-docx | Automated Word report generation |
| Git & GitHub | Version control and project management |

---

# 📂 4. Complete Project Structure

```text
Banking-Financial-Risk-Analytics/
│
├── Documentation/
│   ├── Business_Insights.md
│   └── Data_Quality_Issues.md
│
├── Excel/
│   ├── Banking_Risk_Analysis_Raw.xlsx
│   └── Banking_Risk_Analysis_Final.xlsx
│
├── Power_BI/
│   └── Banking-Financial-Risk-Analytics.pbix
│
├── Python/
│   ├── Generate_Banking_Data.py
│   └── requirements.txt
│
├── Part_2_AI_Report_Generator/
│   │
│   ├── app.py
│   ├── analysis.py
│   ├── validation.py
│   ├── ai_report.py
│   ├── report_builder.py
│   │
│   ├── test_validation.py
│   ├── test_report_builder.py
│   ├── test_ai_report.py
│   │
│   ├── requirements.txt
│   │
│   ├── sample_reports/
│   │   └── Banking_Management_Report.docx
│   │
│   ├── screenshots/
│   │
│   └── .venv/  (Local virtual environment - not committed)
│
├── .gitignore
│
└── README.md
```

---

# 📊 5. Part 1 – Banking Financial Risk Analytics

## 5.1 Synthetic Data Generation

Python was used to generate a synthetic banking dataset using Faker, Pandas, NumPy, and OpenPyXL.

The dataset contains four major tables:

| Dataset | Records |
|---|---:|
| Customer Details | 501 raw records |
| Loan Applications | 700 |
| Repayment History | 3,000 |
| Branch Details | 20 |

The raw customer dataset contained a duplicate record, which was addressed during data cleaning.

## 5.2 Data Cleaning and Validation

Microsoft Excel was used to clean and validate the generated banking dataset.

Key activities:

- Removal of duplicate customer records.
- Identification and correction of data quality issues.
- Standardization of loan and repayment statuses.
- Conversion of text dates into valid Excel dates.
- Handling missing values.
- Validation of customer ages and income values.
- Validation of loan amounts, interest rates, and repayment information.
- Documentation of data corrections.

**Final validated dataset:**

| Dataset | Final Records |
|---|---:|
| Customer Details | 500 |
| Loan Applications | 700 |
| Repayment History | 3,000 |
| Branch Details | 20 |

The cleaned workbook is stored at:

`Excel/Banking_Risk_Analysis_Final.xlsx`

## 5.3 Power BI Financial Dashboard

Power BI was used to develop interactive financial dashboards for banking management.

### Dashboard Components

**1. Executive Financial Overview**
- Total Customers
- Total Loan Applications
- Total Loan Application Amount
- Total Amount Due
- Total Amount Paid
- Outstanding Amount
- Overdue Amount
- Repayment Rate

**2. Loan Portfolio Analysis**
- Loan Application Status
- Loan Risk Distribution
- Loan Amount Analysis
- Loan Portfolio Overview

**3. Repayment and Risk Analysis**
- Repayment Record Status
- Monthly Repayment Trend
- Overdue Loan Analysis
- Risk Category Analysis

**4. Branch Performance**
- Branch-wise Loan Distribution
- Branch-wise Loan Amount
- Outstanding Amount by Branch
- Overdue Amount by Branch
- Branch Performance Comparison

---

# 🤖 6. Part 2 – AI-Powered Financial Report Generator

Part 2 extends the financial analytics platform by integrating Artificial Intelligence and automated report generation.

The application is developed using Python, Streamlit, Pandas, Ollama, and Python-docx.

## 6.1 Application Modules

### 1. Upload Data
- Upload the cleaned banking Excel workbook.
- Validate workbook structure.
- Check required sheets and columns.
- Display validation results.
- Prepare the workbook for financial analysis.

### 2. Financial Dashboard
- Display financial KPI cards.
- Visualize loan application status.
- Analyse loan risk distribution.
- Visualize repayment status.
- Display monthly repayment trends.
- Analyse branch performance.

### 3. Ask Questions
- Ask financial and management-related questions.
- Retrieve relevant financial information.
- Generate AI-powered answers using verified dataset information.
- Support management decision-making.

### 4. Generate Report
- Generate AI-powered executive summaries.
- Identify measurable financial observations.
- Generate financial insights.
- Provide management recommendations.
- Generate downloadable Microsoft Word reports.

### 5. Scenario Analysis
- Explore hypothetical financial situations.
- Analyse potential changes in repayment performance.
- Evaluate overdue exposure scenarios.
- Support financial risk assessment.

## 6.2 AI Integration

The application uses Ollama to run locally hosted language models.

| Model | Purpose |
|---|---|
| Qwen 2.5:3B | AI-generated financial analysis |
| Nomic Embed Text | Text embedding generation |
| Llama 3.2:3B | Alternative local language model |

### AI Accuracy and Validation

The application incorporates strict data accuracy rules to reduce incorrect financial statements.

Key principles:

- Financial totals must come from verified calculations.
- AI-generated reports must use validated financial information.
- Loan application amounts must not be incorrectly represented as approved disbursements.
- Financial interpretations must be supported by actual dataset values.
- Human review is required before using generated reports for business decisions.

## 6.3 Automated Word Report Generation

The application generates downloadable Word management reports.

Report components include:

- Executive Summary
- Financial KPI Overview
- Loan Portfolio Analysis
- Repayment Performance
- Financial Risk Analysis
- Measurable Financial Observations
- Business Insights
- Management Recommendations

Output example:

`sample_reports/Banking_Management_Report.docx`

---

# 📈 7. Key Financial KPIs

The following values represent the validated dataset used in the financial analysis.

| Financial Metric | Verified Value |
|---|---:|
| Total Customers | 500 |
| Loan Applications | 700 |
| Total Loan Application Amount | ₹1,404,544,000.00 |
| Total Amount Due | ₹178,685,051.56 |
| Total Amount Paid | ₹152,954,327.10 |
| Repayment Rate | 85.60% |
| Outstanding Amount | ₹25,730,724.46 |
| Overdue Amount | ₹19,506,499.54 |
| Overdue Accounts | 217 |

**Important:** Total Loan Application Amount represents the combined amount across approved, rejected, and pending applications. It should not be interpreted as total approved or disbursed loan value.

## 7.1 Loan Application Status

| Status | Applications |
|---|---:|
| Approved | 519 |
| Rejected | 112 |
| Pending | 69 |
| **Total** | **700** |

## 7.2 Risk Distribution

| Risk Category | Accounts |
|---|---:|
| Critical Risk | 208 |
| No History | 183 |
| High Risk | 148 |
| Medium Risk | 85 |
| Low Risk | 76 |

## 7.3 Repayment Record Status

| Repayment Status | Records |
|---|---:|
| Paid | 1,780 |
| Late | 648 |
| Partially Paid | 323 |
| Missed | 249 |
| **Total** | **3,000** |

---

# 💡 8. Business Insights

The project provides financial insights to help management understand the banking portfolio.

Major areas of analysis:

1. **Repayment Performance:** Evaluate the overall repayment rate and identify repayment delays.
2. **Overdue Exposure:** Monitor overdue loan amounts and overdue accounts.
3. **Credit Risk:** Identify critical-risk and high-risk loan categories.
4. **Loan Portfolio:** Analyse application volumes and loan amounts.
5. **Branch Performance:** Compare loan exposure, outstanding amounts, and overdue amounts across branches.
6. **Management Decision Support:** Use financial KPIs and AI-generated observations to support monitoring and planning.

---

# ⚙️ 9. Installation and Execution

## 9.1 Prerequisites

Install the following software:

- Python 3.12
- Microsoft Excel
- Power BI Desktop
- Git
- Ollama

## 9.2 Clone the Repository

```bash
git clone https://github.com/MohankrishnaMT/Banking_Financial_Risk_Analytics.git
```

Navigate to the project:

```bash
cd Banking_Financial_Risk_Analytics
```

## 9.3 Run Part 1 – Python Data Generation

Navigate to the Python folder:

```bash
cd Python
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Execute the data generation script:

```bash
python Generate_Banking_Data.py
```

## 9.4 Open the Excel Workbook

Navigate to the `Excel` folder and open:

`Banking_Risk_Analysis_Final.xlsx`

Use the validated workbook for financial analysis and Power BI.

## 9.5 Open Power BI Dashboard

Navigate to:

`Power_BI/Banking-Financial-Risk-Analytics.pbix`

Open the file using Microsoft Power BI Desktop.

## 9.6 Run Part 2 – AI Report Generator

Navigate to the Part 2 folder:

```bash
cd Part_2_AI_Report_Generator
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Pull the required Ollama models:

```bash
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
```

Start Ollama if it is not already running.

Launch the Streamlit application:

```bash
streamlit run app.py
```

Open the local Streamlit URL displayed in the terminal.

Upload `Banking_Risk_Analysis_Final.xlsx` to start the financial analysis.

---

# 🧪 10. Testing and Validation

The Part 2 application includes testing scripts for validating important application components.

| Test File | Purpose |
|---|---|
| test_validation.py | Excel workbook validation |
| test_report_builder.py | Word report generation |
| test_ai_report.py | AI report generation |

Run the tests individually:

```bash
python test_validation.py
python test_report_builder.py
python test_ai_report.py
```

---

# 🔐 11. Data and Security Considerations

- The banking dataset is synthetically generated for demonstration and educational purposes.
- No real customer banking information is intended to be used.
- Local Ollama models provide local AI inference.
- AI-generated financial reports should be reviewed by a human before external or business use.
- Generated insights are analytical outputs, not professional financial or credit decisions.

---

# 🚀 12. Future Enhancements

Potential future improvements include:

- Advanced credit risk prediction using Machine Learning.
- Loan default probability modelling.
- Customer segmentation.
- Advanced financial forecasting.
- Automated PDF report generation.
- More advanced AI-powered management queries.
- Interactive financial scenario modelling.
- Automated data quality monitoring.
- Cloud deployment of the reporting application.
- Role-based access and user authentication.

---

# 👨‍💻 13. Author

**Banking & Financial Risk Analytics Platform**

Developed as an end-to-end data analytics, business intelligence, and AI-powered financial reporting project.

**GitHub Repository:**

https://github.com/MohankrishnaMT/Banking_Financial_Risk_Analytics

---

# 📄 14. Disclaimer

This project is developed for educational, analytical, and demonstration purposes using synthetic banking data.

The financial calculations and AI-generated insights are intended to demonstrate analytical capabilities and should not be treated as actual banking records, financial advice, or production credit-risk decisions.

---

<<<<<<< HEAD
⭐ If you find this project interesting, consider starring the repository on GitHub.
=======
⭐ If you find this project interesting, consider starring the repository on GitHub.
>>>>>>> 28fecbb (Update Banking Financial Risk Analytics Project)
