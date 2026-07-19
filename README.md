# European Bank Customer Churn Analytics

An end-to-end data analytics and machine-learning project that identifies customer-churn patterns in a European bank, compares predictive models, and presents the results through an interactive Streamlit dashboard.

## Project outcomes

- Analysed 10,000 customer records with 14 variables.
- Completed data-quality checks, exploratory data analysis, and customer segmentation.
- Compared Logistic Regression and Random Forest models; Random Forest achieved 86.60% test accuracy.
- Built an interactive Streamlit dashboard for business users.
- Produced a detailed research paper and a three-page executive summary for government and stakeholder audiences.

## Dashboard capabilities

- Overall churn summary with dynamic KPI cards.
- Country, gender, and membership-status filters.
- Geography-wise churn analysis.
- Age and tenure churn comparison.
- Financial-profile analysis.
- High-Value Customer Churn Explorer with customer count, churn rate, balance represented, and geography comparison.
- Filtered customer-data drill-down and CSV download.
- Customer churn-risk prediction using the saved Random Forest model.
- Model-performance comparison and project documentation.

## Key findings

- Overall churn rate: 20.37%.
- Germany has the highest observed churn rate (32.44%).
- Inactive customers have a higher churn rate (26.85%) than active customers (14.27%).
- Random Forest identified 183 churned customers in the test set, compared with 79 identified by Logistic Regression.

## Run locally

1. Install dependencies:

   ```powershell
   py -m pip install -r requirements.txt
   ```

2. Start the dashboard:

   ```powershell
   py -m streamlit run ".\9. STREAMLIT_DASHBOARD\app.py"
   ```

## Deploy on Streamlit Community Cloud

1. Create a GitHub repository and upload this project.
2. Go to [Streamlit Community Cloud](https://share.streamlit.io/), sign in with GitHub, and choose **Create app**.
3. Select the repository, branch, and main file: `9. STREAMLIT_DASHBOARD/app.py`.
4. Click **Deploy** and copy the generated `https://...streamlit.app` URL for the submission form.

## Project structure

- `1. DATASET` - source dataset.
- `7. PYTHON_SCRIPTS` - EDA, visualization, and machine-learning scripts.
- `8. SAVED_MODEL` - trained models and scaler.
- `9. STREAMLIT_DASHBOARD` - Streamlit application.
- `3. RESEARCH_PAPER` - final research paper and executive summary.
- `6. SCREENSHOTS` - project and dashboard screenshots.

## Author

Muskan Rai
