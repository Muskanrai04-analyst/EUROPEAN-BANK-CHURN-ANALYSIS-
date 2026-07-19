"""European Bank Customer Churn Analytics - Streamlit dashboard."""

from pathlib import Path

import joblib
import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(
    page_title="European Bank Churn Analytics",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        background-color: #FFFFFF;
        color: #1F2937;
    }
    /* Subtle bank-building watermark behind the dashboard content. */
    [data-testid="stAppViewContainer"] {
        background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 520 520'%3E%3Cg fill='%230B4EA2' opacity='.045'%3E%3Cpath d='M60 180 260 70l200 110v28H60z'/%3E%3Cpath d='M82 225h356v24H82zM95 410h330v28H95z'/%3E%3Cpath d='M116 250h46v160h-46zM202 250h46v160h-46zM288 250h46v160h-46zM374 250h46v160h-46z'/%3E%3Cpath d='M45 445h430v26H45z'/%3E%3Ccircle cx='260' cy='140' r='20'/%3E%3C/g%3E%3C/svg%3E");
        background-position: center 56%;
        background-repeat: no-repeat;
        background-size: min(58vw, 540px);
        background-attachment: fixed;
    }
    [data-testid="stSidebar"] {
        background-color: #F3F7FC;
        border-right: 1px solid #D7E2F0;
    }
    [data-testid="stSidebar"] * {
        color: #1F2937;
    }
    /* Full-width navigation bars: every page gets its own clear, clickable card. */
    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] label {
        background: #FFFFFF;
        border: 1px solid #CFDDED;
        border-radius: 10px;
        box-shadow: 0 2px 5px rgba(15, 61, 117, 0.07);
        font-size: 16px !important;
        font-weight: 700 !important;
        min-height: 52px;
        padding: 13px 14px !important;
        margin: 9px 0 !important;
        width: 100%;
        box-sizing: border-box;
        display: flex !important;
        align-items: center;
        transition: background-color 0.2s ease, border-color 0.2s ease, transform 0.2s ease;
    }
    [data-testid="stSidebar"] .stRadio > div, [data-testid="stSidebar"] div[role="radiogroup"] {
        width: 100% !important;
    }
    [data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
        background: #2F76DA;
        border-color: #2F76DA;
        box-shadow: 0 4px 10px rgba(47, 118, 218, 0.25);
    }
    [data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p {
        color: #FFFFFF !important;
    }
    [data-testid="stSidebar"] div[role="radiogroup"] label:hover {
        background: #E6F0FD;
        border-color: #8EB7EC;
        transform: translateX(2px);
    }
    [data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked):hover {
        background: #2465C2;
        border-color: #2465C2;
    }
    [data-testid="stSidebar"] h1 {
        color: #0B4EA2;
        font-size: 29px;
    }
    [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: #0B4EA2;
        font-weight: 700;
    }
    h1 { color: #0B4EA2; font-size: 42px !important; }
    h2 { color: #163E6D; font-size: 28px !important; }
    h3 { color: #163E6D; font-size: 22px !important; }
    p, li, .stMarkdown { color: #374151; font-size: 16px; }
    [data-testid="stMetricLabel"] { color: #4B5563 !important; font-size: 16px !important; font-weight: 700; }
    [data-testid="stMetricValue"] { color: #0B4EA2 !important; font-size: 32px !important; }
    [data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        color: #1F2937 !important;
    }
    [data-baseweb="select"] span, [data-baseweb="select"] svg {
        color: #1F2937 !important;
    }
    .kpi-heading { color: #0B4EA2; font-size: 16px; font-weight: 800; margin: 10px 0 14px; }
    .kpi-card { background: #FFFFFF; border: 1px solid #DEE6F0; border-radius: 10px; min-height: 115px; padding: 16px; box-shadow: 0 2px 8px rgba(15, 61, 117, 0.08); display: flex; align-items: center; gap: 14px; }
    .kpi-icon { width: 54px; height: 54px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 27px; flex: 0 0 54px; }
    .kpi-label { color: #334155; font-weight: 700; font-size: 14px; margin-bottom: 5px; }
    .kpi-value { font-weight: 800; font-size: 26px; line-height: 1.1; }
    .kpi-note { color: #64748B; font-size: 13px; margin-top: 5px; }
    </style>
    """,
    unsafe_allow_html=True,
)

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_FOLDER / "1. DATASET" / "European_Bank dataset.csv"
MODEL_FILE = PROJECT_FOLDER / "8. SAVED_MODEL" / "random_forest_model.pkl"
SCALER_FILE = PROJECT_FOLDER / "8. SAVED_MODEL" / "scaler.pkl"


@st.cache_data
def load_data():
    """Load the bank dataset and add useful customer segments."""
    df = pd.read_csv(DATA_FILE)
    df["Age Group"] = pd.cut(
        df["Age"], bins=[0, 30, 45, 60, 100], labels=["Under 30", "30-45", "46-60", "60+"]
    )
    df["Tenure Group"] = pd.cut(
        df["Tenure"], bins=[-1, 2, 6, 10], labels=["New (0-2)", "Mid-term (3-6)", "Long-term (7-10)"]
    )
    df["Balance Segment"] = pd.cut(
        df["Balance"], bins=[-1, 0, 100000, float("inf")], labels=["Zero Balance", "Low Balance", "High Balance"]
    )
    df["High Value Customer"] = pd.cut(
        df["Balance"], bins=[-1, 100000, float("inf")], labels=["Standard Value", "High Value"]
    )
    df["Credit Score Band"] = pd.cut(
        df["CreditScore"], bins=[300, 580, 700, 900], labels=["Low", "Medium", "High"]
    )
    return df


@st.cache_resource
def load_model():
    """Load the saved Random Forest model and scaler only when prediction is used."""
    return joblib.load(MODEL_FILE), joblib.load(SCALER_FILE)


def add_filters(df):
    """Return data selected through the sidebar filters."""
    st.sidebar.header("Customer filters")
    st.sidebar.caption("Select one or more customer groups to update all dashboard results. Leave every option selected to analyse the complete dataset.")
    countries = st.sidebar.multiselect("Country", sorted(df["Geography"].unique()), default=sorted(df["Geography"].unique()), key="country_filter")
    genders = st.sidebar.multiselect("Gender", sorted(df["Gender"].unique()), default=sorted(df["Gender"].unique()), key="gender_filter")
    active_choice = st.sidebar.multiselect("Membership status", ["Active", "Inactive"], default=["Active", "Inactive"], key="activity_filter")
    active_values = []
    if "Active" in active_choice:
        active_values.append(1)
    if "Inactive" in active_choice:
        active_values.append(0)
    return df[
        df["Geography"].isin(countries)
        & df["Gender"].isin(genders)
        & df["IsActiveMember"].isin(active_values)
    ]


def reset_filters(df):
    """Restore the dashboard to the full customer dataset."""
    st.session_state["country_filter"] = sorted(df["Geography"].unique())
    st.session_state["gender_filter"] = sorted(df["Gender"].unique())
    st.session_state["activity_filter"] = ["Active", "Inactive"]


def no_filter_selection_page(df):
    """Show a helpful landing page instead of an empty dashboard when all filters are cleared."""
    st.title("Welcome to European Bank Customer Churn Analytics")
    st.subheader("Customer Segmentation & Churn Pattern Analytics in European Banking")
    st.warning("No customer segments are selected, so there are no results to display yet.")
    st.button("Show all customer records", type="primary", on_click=reset_filters, args=(df,))

    st.divider()
    left, right = st.columns(2)
    with left:
        st.markdown(
            """
### About this dashboard

This application analyses 10,000 European bank customer records to identify groups with a higher risk of leaving the bank. It combines customer segmentation, churn analysis, and a Random Forest prediction model to support better retention decisions.

The dashboard helps answer practical questions such as which country has the greatest churn risk, whether inactive customers are more likely to leave, and which financial customer groups require attention.
"""
        )
    with right:
        st.markdown(
            """
### How to use customer filters

**Country** - Compare customer behaviour in France, Germany, and Spain.  
**Gender** - Explore whether churn differs between gender groups.  
**Membership status** - Compare active and inactive customers; this is an important engagement indicator.

Choose at least one item in each filter to view charts and KPI cards. You can also use the button above to restore the complete dataset at any time.
"""
        )

    st.info("Tip: begin with all customers selected, then narrow one filter at a time to understand how each segment affects churn.")


def show_kpis(df):
    """Display the key churn indicators for the currently filtered data."""
    total_customers = len(df)
    churn_rate = df["Exited"].mean() * 100
    st.markdown('<div class="kpi-heading">▣ &nbsp; KEY METRICS OVERVIEW</div>', unsafe_allow_html=True)
    cards = [
        ("👥", "#E8F2FF", "Total Customers", f"{total_customers:,}", "Filtered customer records", "#0B63CE"),
        ("📉", "#FDEBED", "Churn Rate", f"{churn_rate:.2f}%", "Customers likely to leave", "#E63950"),
        ("🎯", "#E9F8EF", "Model Accuracy", "86.60%", "Random Forest model", "#18A558"),
        ("🏆", "#F2EAFF", "Best Model", "Random Forest", "Selected algorithm", "#7C3AED"),
    ]
    columns = st.columns(4)
    for column, (icon, icon_background, label, value, note, color) in zip(columns, cards):
        column.markdown(
            f'<div class="kpi-card"><div class="kpi-icon" style="background:{icon_background};">{icon}</div>'
            f'<div><div class="kpi-label">{label}</div><div class="kpi-value" style="color:{color};">{value}</div>'
            f'<div class="kpi-note">{note}</div></div></div>',
            unsafe_allow_html=True,
        )


def churn_bar_chart(df, segment_column, title):
    """Build a coloured churn-rate chart with a legend for each customer segment."""
    chart_data = df.groupby(segment_column, observed=False)["Exited"].mean().mul(100).reset_index()
    chart_data.columns = ["Segment", "Churn Rate (%)"]
    fig = px.bar(
        chart_data,
        x="Segment",
        y="Churn Rate (%)",
        color="Segment",
        text="Churn Rate (%)",
        color_discrete_sequence=["#1F77B4", "#E15759", "#59A14F", "#F28E2B", "#9467BD"],
    )
    fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
    fig.update_layout(
        title=title,
        title_font=dict(size=21, color="#163E6D"),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        height=440,
        font=dict(color="#374151", size=14),
        legend=dict(font=dict(color="#374151", size=13), title=dict(text="Customer Segment", font=dict(color="#163E6D", size=14))),
        yaxis=dict(title="Churn rate (%)", gridcolor="#E5E7EB", rangemode="tozero", automargin=True),
        xaxis=dict(title="", automargin=True, tickangle=0),
        margin=dict(l=85, r=35, t=70, b=85),
    )
    return fig


def home_page(df):
    st.title("🏦 European Bank Customer Churn Analytics")
    st.subheader("Customer Segmentation & Churn Pattern Analytics in European Banking")
    st.write(
        "This dashboard identifies customer groups with a higher risk of leaving the bank. "
        "Use the filters in the sidebar to explore different customer segments."
    )
    show_kpis(df)

    st.divider()
    left, right = st.columns(2)
    with left:
        st.plotly_chart(churn_bar_chart(df, "Geography", "Churn by country"), use_container_width=True, theme=None)
        st.caption("Germany has the highest churn rate. This suggests that the bank should investigate local service, pricing, or product-experience issues in the German market.")
    with right:
        activity_df = df.copy()
        activity_df["Customer Activity"] = activity_df["IsActiveMember"].map({0: "Inactive", 1: "Active"})
        st.plotly_chart(churn_bar_chart(activity_df, "Customer Activity", "Churn by customer activity"), use_container_width=True, theme=None)
        st.caption("Inactive customers churn much more than active customers. Improving account engagement is therefore an important retention opportunity.")

    st.info(
        "Main finding: the analysis shows that Germany, inactive customers, older customers, and some high-value customers "
        "should receive priority retention attention."
    )
    st.subheader("Business interpretation")
    insight_left, insight_right = st.columns(2)
    with insight_left:
        st.markdown(
            "**Why churn matters**  \n"
            "When existing customers leave, the bank loses future deposits, product revenue, and the value of long-term relationships. "
            "Retaining a customer is generally more efficient than acquiring a new one."
        )
    with insight_right:
        st.markdown(
            "**How to use these charts**  \n"
            "The country chart identifies regional risk. The activity chart shows whether low engagement is linked to churn. "
            "Use the sidebar filters to focus on a particular customer group."
        )


def prediction_page():
    st.title("Customer Churn Prediction")
    st.write("Enter a customer profile below. The saved Random Forest model will estimate churn risk.")
    st.info("Business use: relationship managers can use this result to prioritise proactive calls, tailored offers, or service follow-ups for higher-risk customers.")

    with st.form("customer_prediction"):
        col1, col2, col3 = st.columns(3)
        with col1:
            credit_score = st.number_input("Credit score", min_value=300, max_value=900, value=650)
            age = st.number_input("Age", min_value=18, max_value=92, value=40)
            tenure = st.number_input("Tenure (years)", min_value=0, max_value=10, value=5)
            products = st.selectbox("Number of products", [1, 2, 3, 4], index=1)
        with col2:
            balance = st.number_input("Account balance", min_value=0.0, max_value=300000.0, value=75000.0)
            salary = st.number_input("Estimated salary", min_value=0.0, max_value=300000.0, value=100000.0)
            geography = st.selectbox("Country", ["France", "Germany", "Spain"])
            gender = st.selectbox("Gender", ["Female", "Male"])
        with col3:
            credit_card = st.selectbox("Has a credit card", ["Yes", "No"])
            active_member = st.selectbox("Is an active member", ["Yes", "No"])
            submitted = st.form_submit_button("Predict churn risk", type="primary")

    if submitted:
        try:
            model, scaler = load_model()
            customer = pd.DataFrame(
                [{
                    "Year": 2025,
                    "CreditScore": credit_score,
                    "Age": age,
                    "Tenure": tenure,
                    "Balance": balance,
                    "NumOfProducts": products,
                    "HasCrCard": int(credit_card == "Yes"),
                    "IsActiveMember": int(active_member == "Yes"),
                    "EstimatedSalary": salary,
                    "Geography_Germany": int(geography == "Germany"),
                    "Geography_Spain": int(geography == "Spain"),
                    "Gender_Male": int(gender == "Male"),
                }]
            )
            churn_probability = model.predict_proba(scaler.transform(customer))[0][1] * 100
            if churn_probability >= 50:
                st.error(f"High churn risk: {churn_probability:.1f}%")
            else:
                st.success(f"Lower churn risk: {churn_probability:.1f}%")
            st.caption("This prediction is based on historical customer patterns and should support, not replace, business decisions.")
        except Exception as error:
            st.error(f"Prediction could not be completed: {error}")


def model_performance_page():
    st.title("Model Performance")
    st.write("Two machine-learning models were evaluated. Random Forest was selected for the dashboard.")
    st.info("Accuracy shows total correct predictions. Precision, recall, and F1-score are especially important because the bank needs to identify customers who are likely to churn.")

    comparison = pd.DataFrame({"Model": ["Logistic Regression", "Random Forest"], "Accuracy (%)": [81.10, 86.60]})
    accuracy_chart = px.bar(comparison, x="Model", y="Accuracy (%)", color="Model", text="Accuracy (%)", color_discrete_sequence=["#F28E2B", "#1F77B4"])
    accuracy_chart.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
    accuracy_chart.update_layout(title="Accuracy comparison", paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFFFF", legend=dict(font=dict(color="#374151"), title=dict(text="Model", font=dict(color="#163E6D"))), yaxis=dict(range=[0, 100], gridcolor="#E5E7EB"), font=dict(color="#374151"))
    st.plotly_chart(accuracy_chart, use_container_width=True, theme=None)
    st.caption("Random Forest has higher overall accuracy, meaning it classifies more customer records correctly than Logistic Regression.")

    st.subheader("Churn-customer metrics")
    metrics = pd.DataFrame(
        {
            "Logistic Regression": [0.55, 0.20, 0.29],
            "Random Forest": [0.76, 0.47, 0.58],
        },
        index=["Precision", "Recall", "F1 Score"],
    )
    metric_chart = px.bar(metrics.reset_index().melt(id_vars="index", var_name="Model", value_name="Score"), x="index", y="Score", color="Model", barmode="group", text="Score", color_discrete_sequence=["#F28E2B", "#1F77B4"])
    metric_chart.update_traces(texttemplate="%{text:.2f}", textposition="outside")
    metric_chart.update_layout(title="Precision, recall and F1-score", paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFFFF", legend=dict(font=dict(color="#374151"), title=dict(text="Model", font=dict(color="#163E6D"))), xaxis_title="Metric", yaxis=dict(range=[0, 1], gridcolor="#E5E7EB"), font=dict(color="#374151"))
    st.plotly_chart(metric_chart, use_container_width=True, theme=None)
    st.caption("Random Forest is more effective at detecting actual churners, as shown by its stronger precision, recall, and F1-score.")
    st.success("Selected model: Random Forest, with 86.60% overall accuracy.")
    st.write("It identified 183 churned customers in the test data, compared with 79 identified by Logistic Regression.")


def visual_analytics_page(df):
    st.title("Visual Analytics")
    st.write("Charts update when you change the filters in the sidebar.")
    show_kpis(df)

    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        ["Geography & Gender", "Age & Tenure", "Financial Profile", "High-Value Explorer", "Customer Data"]
    )
    with tab1:
        st.plotly_chart(churn_bar_chart(df, "Geography", "Churn rate by geography"), use_container_width=True, theme=None)
        st.caption("This chart compares regional churn risk. Higher values indicate markets that should receive more targeted retention effort.")
        st.plotly_chart(churn_bar_chart(df, "Gender", "Churn rate by gender"), use_container_width=True, theme=None)
        st.caption("This chart shows whether churn differs between customer gender groups, helping the bank examine whether service experiences should be reviewed further.")
    with tab2:
        st.plotly_chart(churn_bar_chart(df, "Age Group", "Churn rate by age group"), use_container_width=True, theme=None)
        st.caption("Age-group analysis identifies life-stage segments with greater churn exposure. Older customers have a higher churn tendency in this dataset.")
        st.plotly_chart(churn_bar_chart(df, "Tenure Group", "Churn rate by tenure group"), use_container_width=True, theme=None)
        st.caption("Tenure analysis shows whether newer or longer-standing customers have different churn patterns. In this dataset, tenure has a smaller effect than age and activity.")
    with tab3:
        st.plotly_chart(churn_bar_chart(df, "Balance Segment", "Churn rate by balance segment"), use_container_width=True, theme=None)
        st.caption("Balance segments show the financial exposure of churn. Losing high-balance customers can have a greater impact on deposits and long-term value.")
        st.plotly_chart(churn_bar_chart(df, "Credit Score Band", "Churn rate by credit-score band"), use_container_width=True, theme=None)
        st.caption("Credit score has a weaker relationship with churn than age, geography, and activity, but it remains useful for building a complete customer-risk profile.")
    with tab4:
        st.subheader("High-Value Customer Churn Explorer")
        st.write("This view highlights customers with account balances above 100,000, helping the bank focus retention efforts where the deposit value at risk may be greatest.")
        high_value_data = df[df["High Value Customer"] == "High Value"]
        high_value_count = len(high_value_data)
        high_value_churn = high_value_data["Exited"].mean() * 100 if high_value_count else 0
        high_value_balance = high_value_data["Balance"].sum() if high_value_count else 0
        value_col1, value_col2, value_col3 = st.columns(3)
        value_col1.metric("High-value customers", f"{high_value_count:,}")
        value_col2.metric("High-value churn rate", f"{high_value_churn:.2f}%")
        value_col3.metric("Balance represented", f"{high_value_balance:,.0f}")
        st.plotly_chart(churn_bar_chart(df, "High Value Customer", "Churn rate: high-value vs standard-value customers"), use_container_width=True, theme=None)
        if high_value_data.empty:
            st.warning("No high-value customers match the selected filters. Adjust the filters to explore this segment.")
        else:
            st.plotly_chart(churn_bar_chart(high_value_data, "Geography", "High-value customer churn by geography"), use_container_width=True, theme=None)
            st.caption("Use this chart to identify where the highest-value customer relationships may require additional retention attention.")
    with tab5:
        st.subheader("Filtered customer records")
        display_columns = ["CustomerId", "Geography", "Gender", "Age", "Tenure", "Balance", "NumOfProducts", "IsActiveMember", "EstimatedSalary", "Exited"]
        st.dataframe(df[display_columns], use_container_width=True, hide_index=True)
        st.download_button(
            "Download filtered customer data",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name="filtered_customer_data.csv",
            mime="text/csv",
        )


def about_page():
    st.title("About the Project")
    st.subheader("Customer Segmentation & Churn Pattern Analytics in European Banking")
    st.markdown(
        """
### 1. Background and context

Customer churn is one of the most important hidden costs in retail banking. When a customer leaves, the bank loses not only the current account relationship but also the opportunity for future deposits, lending, card usage, and cross-selling. Acquiring a new customer is usually more costly than retaining an existing one, which makes early identification of churn risk essential.

Banks often monitor one overall churn percentage. However, a single number cannot explain *which* customers are leaving, *where* churn is concentrated, or whether the highest-value customers are at risk. This project therefore uses customer segmentation to convert raw customer data into practical retention insights.

### 2. Problem statement

The European bank has customer-level information but needs a structured way to identify high-risk groups. Without segmentation, retention activity can become generic and reactive. The key business questions are:

- Which customer segments have the highest churn rate?
- How does churn differ across France, Germany, and Spain?
- Are churned customers older, less engaged, or financially more valuable?
- Which customer characteristics should be prioritised in retention strategies?

### 3. Project objectives

The primary objective is to measure customer churn and identify differences across demographic, geographic, behavioural, and financial groups. The dashboard is designed to support business users with interactive visuals and a customer-level risk prediction tool.

The project specifically evaluates overall churn, geography-wise risk, age and tenure patterns, customer activity, balance segments, credit-score bands, number of products, and high-value customer churn.

### 4. Dataset and analytical scope

The analysis uses 10,000 European bank customer records with 14 columns. The data includes country, gender, age, tenure, credit score, account balance, number of banking products, card ownership, activity status, estimated salary, and the churn indicator named `Exited`.

`Exited = 1` means that the customer left the bank, while `Exited = 0` means that the customer remained. Data-quality checks confirmed there are no missing values and no duplicate records.

### 5. Methodology

The project follows a practical analytics workflow:

1. **Data ingestion and validation** - The dataset was loaded and its shape, data types, missing values, duplicate records, and churn labels were checked.
2. **Exploratory data analysis** - Customer distributions and churn behaviour were analysed across the main variables.
3. **Customer segmentation** - Derived groups were created for age, tenure, credit score, and balance, making the results easier for non-technical users to interpret.
4. **Machine learning** - Logistic Regression and Random Forest models were trained and evaluated using an 80:20 train-test split.
5. **Model selection** - Random Forest was selected because it achieved the stronger overall performance.
6. **Dashboard development** - The Streamlit application combines interactive segmentation, KPI reporting, visual analysis, and customer churn prediction.

### 6. Key findings

- The overall churn rate is **20.37%**, meaning approximately one in every five customers left the bank.
- **Germany** has the highest churn rate at **32.44%**, considerably above France and Spain.
- **Inactive customers** churn at **26.85%**, compared with **14.27%** for active customers. This shows the importance of customer engagement.
- Customers who churned were older on average: **44.84 years**, compared with **37.41 years** for retained customers.
- Customers with **two products** have the lowest churn rate, while the churn rate rises sharply for customers with three or four products. This group needs deeper investigation.
- Churned customers have a higher average balance than retained customers, so customer exits can represent a meaningful financial risk.

### 7. Machine-learning results

Two classification models were compared. Logistic Regression achieved **81.10% accuracy**. The selected Random Forest model achieved **86.60% accuracy**, with better precision, recall, and F1-score for the churned-customer class.

Random Forest is therefore used in the Customer Prediction page. Its purpose is to support decision-making by estimating a customer's churn probability from the available profile information. It is not a replacement for human judgement or customer-service decisions.

### 8. Strategic recommendations

- Prioritise retention activity in Germany, where regional churn exposure is highest.
- Re-engage inactive customers through useful digital-banking prompts, service reminders, and relevant product offers.
- Offer personalised support to older and high-balance customers, because their exit may result in greater value loss.
- Review the needs and experience of customers with three or four products to understand why their churn level is unusually high.
- Use the prediction tool to rank customers for proactive outreach, while ensuring decisions remain fair and customer-focused.

### 9. Dashboard usage guide

Use the sidebar filters to focus on a country, gender, or active/inactive member group. The KPI cards and Visual Analytics charts update to reflect the selected customer segment. The Customer Prediction page accepts a new customer profile and produces a churn-risk estimate. The Model Performance page explains why Random Forest was selected.

### 10. Project creator

**Created by: Muskan Rai**  
Financial Analyst Intern  
Unified Mentor Internship Programme  
Project: *Customer Segmentation & Churn Pattern Analytics in European Banking*
"""
    )


data = load_data()

st.sidebar.title("🏦 European Bank")
st.sidebar.caption("Customer Churn Analytics")
st.sidebar.divider()
st.sidebar.markdown("### Navigation")
navigation_labels = {
    "Home": "🏠  Home",
    "Customer Prediction": "👤  Customer Prediction",
    "Model Performance": "📊  Model Performance",
    "Visual Analytics": "📈  Visual Analytics",
    "About Project": "ℹ️  About Project",
}
page = st.sidebar.radio(
    "",
    ["Home", "Customer Prediction", "Model Performance", "Visual Analytics", "About Project"],
    format_func=lambda option: navigation_labels[option],
    label_visibility="collapsed",
)

st.sidebar.divider()
filtered_data = add_filters(data)

if filtered_data.empty:
    no_filter_selection_page(data)
elif page == "Home":
    home_page(filtered_data)
elif page == "Customer Prediction":
    prediction_page()
elif page == "Model Performance":
    model_performance_page()
elif page == "Visual Analytics":
    visual_analytics_page(filtered_data)
else:
    about_page()
