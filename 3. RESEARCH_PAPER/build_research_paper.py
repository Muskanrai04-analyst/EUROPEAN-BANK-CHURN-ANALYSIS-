from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
SCREENSHOTS = ROOT / "6. SCREENSHOTS"
OUTPUT = Path(__file__).with_name("European_Bank_Customer_Churn_Research_Paper_Final.docx")

NAVY = "0B2545"
BLUE = "2E74B5"
LIGHT_BLUE = "E8EEF5"
LIGHT_GRAY = "F2F4F7"
MUTED = "5B6573"


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shade = tc_pr.find(qn("w:shd"))
    if shade is None:
        shade = OxmlElement("w:shd")
        tc_pr.append(shade)
    shade.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=80, left=120, bottom=80, right=120):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    # Use left/right rather than start/end for compatibility with desktop Word.
    for side, value in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        node = tc_mar.find(qn(f"w:{side}"))
        if node is None:
            node = OxmlElement(f"w:{side}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    element = OxmlElement("w:tblHeader")
    element.set(qn("w:val"), "true")
    tr_pr.append(element)


def set_fixed_table_layout(table, widths):
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    grid = table._tbl.tblGrid
    for grid_col, width in zip(grid.gridCol_lst, widths):
        grid_col.set(qn("w:w"), str(width))
    for row in table.rows:
        for cell, width in zip(row.cells, widths):
            cell.width = Inches(width / 1440)
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_w = tc_pr.find(qn("w:tcW"))
            if tc_w is None:
                tc_w = OxmlElement("w:tcW")
                tc_pr.append(tc_w)
            tc_w.set(qn("w:w"), str(width))
            tc_w.set(qn("w:type"), "dxa")


def set_font(run, size=11, color=NAVY, bold=False, italic=False):
    run.font.name = "Calibri"
    run._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor.from_string(color)
    run.bold = bold
    run.italic = italic


def add_text(doc, text, style="Normal", align=None, bold_lead=None):
    p = doc.add_paragraph(style=style)
    if align is not None:
        p.alignment = align
    if bold_lead and text.startswith(bold_lead):
        set_font(p.add_run(bold_lead), bold=True)
        set_font(p.add_run(text[len(bold_lead):]))
    else:
        set_font(p.add_run(text))
    return p


def add_bullets(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        set_font(p.add_run(item))


def add_numbered(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Number")
        set_font(p.add_run(item))


def add_figure(doc, filename, caption, width=6.15):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(7)
    p.paragraph_format.space_after = Pt(3)
    p.add_run().add_picture(str(SCREENSHOTS / filename), width=Inches(width))
    c = doc.add_paragraph()
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    c.paragraph_format.space_before = Pt(0)
    c.paragraph_format.space_after = Pt(9)
    r = c.add_run(caption)
    set_font(r, size=9, color=MUTED, italic=True)


def add_table(doc, headers, rows, widths):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    set_fixed_table_layout(table, widths)
    hdr = table.rows[0]
    set_repeat_table_header(hdr)
    for cell, text in zip(hdr.cells, headers):
        set_cell_shading(cell, LIGHT_BLUE)
        set_cell_margins(cell)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        set_font(p.add_run(str(text)), size=9.5, color=NAVY, bold=True)
    for row in rows:
        cells = table.add_row().cells
        for cell, value in zip(cells, row):
            set_cell_margins(cell)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            set_font(p.add_run(str(value)), size=9.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return table


def add_heading(doc, text, level=1):
    return doc.add_heading(text, level=level)


def configure_document(doc):
    section = doc.sections[0]
    section.top_margin = Inches(0.9)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    section.header_distance = Inches(0.35)
    section.footer_distance = Inches(0.35)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    normal.font.size = Pt(11)
    normal.font.color.rgb = RGBColor.from_string(NAVY)
    normal.paragraph_format.space_after = Pt(7)
    normal.paragraph_format.line_spacing = 1.15

    for name, size, color, before, after in [
        ("Title", 25, NAVY, 0, 9),
        ("Heading 1", 16, BLUE, 16, 7),
        ("Heading 2", 13, BLUE, 12, 5),
        ("Heading 3", 11.5, NAVY, 8, 3),
    ]:
        style = styles[name]
        style.font.name = "Calibri"
        style._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
        style._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor.from_string(color)
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True

    for style_name in ("List Bullet", "List Number"):
        style = styles[style_name]
        style.font.name = "Calibri"
        style.font.size = Pt(11)
        style.paragraph_format.space_after = Pt(4)
        style.paragraph_format.line_spacing = 1.15

    header = section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    header.paragraph_format.space_after = Pt(0)
    set_font(header.add_run("European Bank Customer Churn Analytics"), size=8.5, color=MUTED)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.paragraph_format.space_after = Pt(0)
    set_font(footer.add_run("Academic Project Report | European Bank Customer Churn Analytics"), size=8, color=MUTED)


def make_cover(doc):
    doc.add_paragraph().paragraph_format.space_after = Pt(48)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("RESEARCH PAPER")
    set_font(r, size=12, color=BLUE, bold=True)
    p.paragraph_format.space_after = Pt(16)
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_after = Pt(11)
    set_font(title.add_run("European Bank Customer Churn Analytics"), size=28, color=NAVY, bold=True)
    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.paragraph_format.space_after = Pt(30)
    set_font(subtitle.add_run("Customer Segmentation, Churn Pattern Analysis, and Predictive Modelling"), size=15, color=MUTED)
    add_figure(doc, "42_Final_Streamlit_Home_Page.png", "Figure 1. Final Streamlit dashboard developed for interactive customer-churn analysis.", width=6.1)
    meta = doc.add_paragraph()
    meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    meta.paragraph_format.space_before = Pt(20)
    set_font(meta.add_run("Prepared for Academic Project Submission\nJuly 2026"), size=11, color=MUTED)
    doc.add_page_break()


def build():
    doc = Document()
    configure_document(doc)
    make_cover(doc)

    add_heading(doc, "Abstract", 1)
    add_text(doc, "Customer churn directly affects a bank's revenue stability, customer lifetime value, and cost of acquisition. This study examines a European retail-bank customer dataset containing 10,000 customer records to identify the customer characteristics associated with attrition and to compare two supervised learning approaches for predicting churn. The workflow combines data-quality checks, exploratory data analysis, feature preparation, logistic regression, random forest modelling, and deployment through an interactive Streamlit dashboard. The dataset contained no missing values and no duplicate records. Overall, 20.37% of customers had exited the bank. Churn was notably higher among customers in Germany (32.44%), inactive members (26.85%), and female customers (25.07%). On a fixed 80:20 train-test split, the random forest model achieved 86.60% accuracy, compared with 81.10% for logistic regression, and identified 183 churned customers versus 79 for logistic regression. The findings show that demographic, geographic, activity, and product-use signals can support targeted retention actions when used alongside human review and responsible data-governance practices.")
    add_text(doc, "Keywords: customer churn, banking analytics, machine learning, random forest, logistic regression, customer segmentation.", bold_lead="Keywords: ")

    add_heading(doc, "1. Introduction", 1)
    add_text(doc, "Retail banks compete not only to acquire customers but also to retain them. When an existing customer closes or abandons their relationship with a bank, the institution can lose deposits, fee income, cross-selling opportunities, and future lifetime value. Because replacement acquisition is often costly, early identification of customers who may leave is a practical decision-support problem for relationship managers and retention teams.")
    add_text(doc, "This research paper presents an end-to-end customer churn analytics project for a European banking context. It moves from descriptive analysis to predictive modelling and then to a dashboard that supports interactive exploration. The emphasis is not simply on producing a high accuracy score; it is on identifying interpretable churn patterns, comparing models on the minority churn class, and translating evidence into operational recommendations.")

    add_heading(doc, "1.1 Research objectives", 2)
    add_bullets(doc, [
        "Measure the prevalence of customer churn in the dataset and verify the quality of the available records.",
        "Identify meaningful churn patterns across geography, gender, age, account activity, products, balance, credit score, and tenure.",
        "Develop and compare logistic regression and random forest classification models using a consistent train-test split.",
        "Translate the analytical findings into retention recommendations and an accessible Streamlit decision-support dashboard.",
    ])

    add_heading(doc, "1.2 Research questions", 2)
    add_numbered(doc, [
        "Which customer segments demonstrate the highest observed churn rates?",
        "Which customer characteristics provide useful information for churn prediction?",
        "Does a random forest classifier outperform logistic regression for this dataset, particularly when identifying churned customers?",
        "How can the findings guide responsible, targeted customer-retention activities?",
    ])

    add_heading(doc, "2. Background and Related Work", 1)
    add_text(doc, "Churn prediction is a well-established application of data mining in subscription and relationship-based businesses. In banking, the class of greatest interest is typically the smaller group of customers who are likely to leave. This means that overall accuracy alone may be misleading: a model can predict most non-churners correctly while missing many customers who actually churn. Precision, recall, F1-score, and the confusion matrix therefore provide essential complementary evidence.")
    add_text(doc, "Logistic regression is a useful baseline because it is relatively simple, transparent, and suited to binary outcomes. Random forests combine many decision trees and can capture non-linear relationships and interactions without requiring a single rigid decision boundary. Breiman (2001) describes random forests as ensembles that reduce variance through aggregation; in customer churn settings, their ability to accommodate diverse feature effects makes them a valuable benchmark. This project uses both methods so that the selected model is supported by comparison rather than chosen by assumption.")
    add_text(doc, "Previous churn research also highlights the need to address imbalanced outcome classes and to focus on actionable performance measures. Burez and Van den Poel (2009) discuss class-imbalance challenges in churn modelling, while Verbeke et al. (2012) emphasize comprehensible customer-churn models that can be used in practice. These considerations inform the evaluation approach in this project.")

    add_heading(doc, "3. Data and Study Design", 1)
    add_heading(doc, "3.1 Dataset", 2)
    add_text(doc, "The study uses the project dataset, European_Bank dataset.csv, which contains 10,000 customer-level records and 14 variables. The target variable is Exited, where 1 indicates a customer who exited the bank and 0 indicates a customer who remained. Personal identifier fields (CustomerId and Surname) are excluded from modelling because they do not represent meaningful behavioural or financial drivers of churn.")
    add_table(doc, ["Item", "Description"], [
        ("Records", "10,000 customer observations"),
        ("Outcome", "Exited: 1 = churned, 0 = retained"),
        ("Churn prevalence", "2,037 churned customers (20.37%)"),
        ("Geographies", "France, Germany, and Spain"),
        ("Quality checks", "0 missing values; 0 duplicate rows"),
        ("Train-test split", "80% training / 20% testing; random_state = 42"),
    ], [2200, 7160])
    add_heading(doc, "3.2 Variables", 2)
    add_table(doc, ["Variable group", "Variables", "Analytical role"], [
        ("Demographic", "Age, Gender, Geography", "Identify segment-level differences in churn exposure."),
        ("Relationship", "Tenure, NumOfProducts, IsActiveMember, HasCrCard", "Measure engagement and product relationship depth."),
        ("Financial", "CreditScore, Balance, EstimatedSalary", "Describe financial profile and potential value/exposure."),
        ("Outcome", "Exited", "Binary target for descriptive and predictive analysis."),
    ], [1900, 3300, 4160])
    add_heading(doc, "3.3 Data preparation", 2)
    add_text(doc, "The preparation workflow first checked data types, missing values, and duplicate records. The source data required no missing-value imputation and contained no duplicate rows. CustomerId and Surname were removed before modelling. Geography and Gender were converted to model-ready dummy variables using one-hot encoding with one reference category dropped. The data was then split into training and test sets. StandardScaler was fitted on the training data and applied to both partitions; while tree-based models do not require scaling, the common preparation pipeline ensures consistent treatment when comparing models.")
    add_figure(doc, "04_Churn_Analysis.png", "Figure 2. Overall distribution of retained and churned customers (project exploratory analysis).", width=5.8)

    add_heading(doc, "4. Exploratory Data Analysis", 1)
    add_text(doc, "Exploratory data analysis was used to turn the raw customer table into business-relevant questions. The central pattern is that churn is not evenly distributed across the portfolio. The descriptive charts were examined before model building to identify segments that warrant targeted investigation rather than broad, untargeted retention campaigns.")
    add_heading(doc, "4.1 Geographic pattern", 2)
    add_text(doc, "Germany showed the highest observed churn rate at 32.44%, approximately double the levels for France (16.15%) and Spain (16.67%). This large gap suggests that the German portfolio deserves priority investigation. The dataset does not establish causation, so the result should not be interpreted as evidence of a specific local service failure. Instead, it is a strong prioritization signal for reviewing market-specific pricing, service processes, product fit, and customer communications.")
    add_figure(doc, "06_Churn_By_Geography.png", "Figure 3. Churn rate by geography (project exploratory analysis).", width=6.0)
    add_heading(doc, "4.2 Activity and demographic patterns", 2)
    add_text(doc, "Account activity is one of the most actionable descriptive signals. Inactive members had a churn rate of 26.85%, compared with 14.27% for active members. Gender also showed a difference: female customers had an observed churn rate of 25.07%, compared with 16.46% for male customers. These differences should guide diagnostic analysis and service design, not automated discriminatory treatment. Any retention program should be based on individual risk, customer needs, and fair-treatment controls.")
    add_figure(doc, "11_Active_Member_Churn.png", "Figure 4. Churn pattern by active-membership status (project exploratory analysis).", width=6.0)
    add_heading(doc, "4.3 Age, financial profile, and product relationship", 2)
    add_text(doc, "Age-based analysis indicates that churn changes across life-stage groups, with older customer segments showing higher churn tendency in the project visualizations. The financial variables provide additional context but should not be treated as isolated explanations. For example, balance may indicate the value at risk when a customer leaves, while product count and activity status can signal relationship depth. The most useful retention strategy combines these measures: prioritize customers who have elevated risk together with meaningful relationship value or a clear opportunity for re-engagement.")
    add_figure(doc, "09_Age_vs_Churn.png", "Figure 5. Churn relationship across customer age groups (project exploratory analysis).", width=5.9)

    add_heading(doc, "5. Predictive Modelling Methodology", 1)
    add_heading(doc, "5.1 Candidate models", 2)
    add_text(doc, "Two binary classifiers were trained using the same 80:20 split with random_state = 42. Logistic regression was selected as an interpretable baseline. Random forest was configured with 100 estimators and random_state = 42. Both models used the same engineered feature set, making the comparison focused on modelling approach rather than inconsistent inputs.")
    add_table(doc, ["Model", "Configuration", "Purpose in study"], [
        ("Logistic Regression", "Binary classifier; random_state = 42", "Transparent baseline for comparing predictive performance."),
        ("Random Forest", "100 decision trees; random_state = 42", "Non-linear ensemble model used to capture interactions and rank feature importance."),
    ], [1900, 3400, 4060])
    add_heading(doc, "5.2 Evaluation measures", 2)
    add_bullets(doc, [
        "Accuracy: the proportion of all test records classified correctly.",
        "Precision: among customers predicted to churn, the proportion who actually churned.",
        "Recall: among customers who actually churned, the proportion identified by the model.",
        "F1-score: the harmonic mean of precision and recall, useful when the churn class is less common.",
        "Confusion matrix: counts of true negatives, false positives, false negatives, and true positives, making model errors concrete for business users.",
    ])

    add_heading(doc, "6. Results", 1)
    add_heading(doc, "6.1 Model comparison", 2)
    add_text(doc, "The random forest model outperformed logistic regression on the reported test-set measures. Its accuracy was 86.60%, an improvement of 5.50 percentage points over the 81.10% logistic-regression result. More importantly for retention operations, random forest achieved higher churn-class precision (0.76), recall (0.47), and F1-score (0.58). Logistic regression achieved precision of 0.55, recall of 0.20, and F1-score of 0.29.")
    add_table(doc, ["Measure", "Logistic Regression", "Random Forest", "Interpretation"], [
        ("Accuracy", "81.10%", "86.60%", "Random forest classified more records correctly overall."),
        ("Precision (churn)", "0.55", "0.76", "Random forest's positive predictions were more reliable."),
        ("Recall (churn)", "0.20", "0.47", "Random forest found a much larger share of actual churners."),
        ("F1-score (churn)", "0.29", "0.58", "Random forest achieved a better precision-recall balance."),
    ], [1600, 1900, 1700, 4160])
    add_figure(doc, "37_ML_15_Accuracy_Comparison.png", "Figure 6. Accuracy comparison between logistic regression and random forest.", width=5.9)
    add_figure(doc, "38_ML_16_Precision_Recall_F1_Comparison.png", "Figure 7. Churn-class precision, recall, and F1-score comparison.", width=5.9)
    add_heading(doc, "6.2 Confusion-matrix interpretation", 2)
    add_text(doc, "The random forest model correctly identified 183 churned customers in the test set, compared with 79 identified by logistic regression. It reduced false negatives from 314 to 210, meaning 104 additional churned customers were flagged for potential retention action. It also reduced false positives slightly, from 64 to 58. This improvement matters because false negatives are missed opportunities to intervene before an at-risk customer exits.")
    add_table(doc, ["Outcome", "Logistic Regression", "Random Forest"], [
        ("True negative", "1,543", "1,549"),
        ("False positive", "64", "58"),
        ("False negative", "314", "210"),
        ("True positive", "79", "183"),
    ], [3000, 3180, 3180])
    add_figure(doc, "39_ML_17_Confusion_Matrix_Comparison.png", "Figure 8. Confusion-matrix component comparison on the held-out test data.", width=6.0)
    add_heading(doc, "6.3 Feature importance", 2)
    add_text(doc, "The random forest feature-importance visualization helps explain which inputs contributed most to splitting decisions across the ensemble. Importance is not causal proof and does not indicate the direction of an effect. It should be interpreted with the exploratory results and used to prioritize further business investigation. In practice, the result supports a combination of engagement, customer-profile, and geographic context rather than reliance on a single attribute.")
    add_figure(doc, "32_Feature_Importance.png", "Figure 9. Random forest feature-importance visualization (project analysis).", width=5.9)

    add_heading(doc, "7. Discussion", 1)
    add_text(doc, "The evidence supports random forest as the selected project model because it performs better both overall and on the churn class. The most meaningful difference is recall: the model identifies nearly half of actual churners, whereas the baseline identifies only one fifth. Even so, the result is not a fully automated decision system. A recall of 0.47 still leaves many churners unidentified, and a precision of 0.76 means some contacted customers would not have churned without intervention. Model output should therefore prioritize a queue for human-led outreach rather than determine eligibility, pricing, or service treatment by itself.")
    add_text(doc, "The descriptive patterns reinforce this approach. The German portfolio and inactive members are high-priority segments for investigation. Segment patterns should be paired with appropriate business actions: re-engagement campaigns for inactive customers, service-quality reviews in high-churn regions, and tailored product conversations for customers with shallow relationships or changing needs. Customer gender should be treated as a monitoring and fairness variable; it should not be used to disadvantage customers or produce unequal outcomes.")

    add_heading(doc, "8. Business Recommendations", 1)
    add_numbered(doc, [
        "Create a retention watchlist using the random forest probability score, with a conservative operating threshold set by the bank's outreach capacity and false-positive cost.",
        "Prioritize inactive members for engagement actions such as onboarding reminders, relevant digital-feature education, and relationship-manager follow-up.",
        "Conduct a focused diagnostic review of the German portfolio, including product usage, complaints, pricing, service levels, and channel experience.",
        "Pair churn risk with customer value indicators such as balance and product relationship so that interventions are proportionate and commercially meaningful.",
        "Run controlled retention experiments, record outcomes, and feed response data back into a regularly monitored model-development cycle.",
        "Establish fairness, privacy, and human-review checks before deploying individual-level model scores in customer-contact decisions.",
    ])

    add_heading(doc, "9. Dashboard Deployment", 1)
    add_text(doc, "The final Streamlit dashboard makes the project accessible to non-technical users. It was developed in Python with Streamlit, Pandas, Plotly, scikit-learn, joblib, and custom CSS. The application uses the saved random forest model and scaler, while the charts and customer filters are powered by the same prepared dataset used in the analysis. The dashboard does not replace professional judgment; it makes analytical evidence easier to explore and communicate.")
    add_heading(doc, "9.1 Dashboard workflow", 2)
    add_numbered(doc, [
        "Open the dashboard and use the navigation bars in the left sidebar to choose a page.",
        "Use Country, Gender, and Membership Status filters to narrow the customer segment. The key metrics and visual charts update for the selected group.",
        "Review the Home page first for the high-level churn story, then use Visual Analytics to investigate the drivers behind a segment pattern.",
        "Enter a customer profile on the Customer Prediction page to obtain an indicative churn-risk result from the saved random forest model.",
        "Use Model Performance to interpret the selected model and About Project to understand scope, data, objectives, and responsible use.",
    ])
    add_heading(doc, "9.2 Home page: executive overview", 2)
    add_text(doc, "The Home page is the starting point for the application. It presents a concise project introduction, a key metrics overview, and the core business charts for churn by country and customer activity. The sidebar uses separate full-width navigation bars so that the main dashboard pages are easy to distinguish. The goal of this page is to give a manager an immediate view of the portfolio, the overall churn rate, the selected model, and the most important retention signals before moving into deeper analysis.")
    add_figure(doc, "42_Final_Streamlit_Home_Page.png", "Figure 10. Final dashboard Home page with navigation, filters, KPI cards, and initial churn insights.", width=6.1)
    add_heading(doc, "9.3 Customer Prediction page: individual risk assessment", 2)
    add_text(doc, "The Customer Prediction page provides a structured input form for credit score, age, tenure, number of products, balance, estimated salary, country, gender, credit-card status, and active-membership status. When the user selects Predict Churn Risk, the application prepares the input in the same feature order used for training and sends it to the saved random forest classifier. The output is presented as a practical risk signal that can help a relationship manager prioritize a call, offer, or service follow-up. It should be reviewed with customer context and not used as an automatic decision.")
    add_figure(doc, "43_Final_Streamlit_Customer_Prediction.png", "Figure 11. Final Customer Prediction page for entering a customer profile and estimating churn risk.", width=6.1)
    add_heading(doc, "9.4 Model Performance page: transparent model selection", 2)
    add_text(doc, "The Model Performance page explains why random forest was selected. It presents the accuracy comparison alongside churn-class precision, recall, and F1-score. It also gives business interpretation: accuracy measures total correct predictions, while precision and recall describe the reliability and coverage of customers flagged as potential churners. This page helps users understand that a useful churn model must identify likely churners, not merely classify the majority of retained customers correctly.")
    add_figure(doc, "44_Final_Streamlit_Model_Performance.png", "Figure 12. Final Model Performance page showing the logistic-regression and random-forest comparison.", width=6.1)
    add_heading(doc, "9.5 Visual Analytics page: segment investigation", 2)
    add_text(doc, "Visual Analytics contains the exploratory charts used to investigate churn across geography and gender, age and tenure, financial profile, and filtered customer records. The tabs organize the analysis so that users can move from broad segment patterns to specific customer data. The dashboard charts update with the sidebar filters, allowing a user to test focused questions such as whether inactivity, geography, or a particular age group changes the churn pattern for the selected portfolio.")
    add_figure(doc, "45_Final_Streamlit_Visual_Analytics.png", "Figure 13. Final Visual Analytics page with interactive segment charts and customer records.", width=6.1)
    add_heading(doc, "9.6 About Project page: scope and responsible use", 2)
    add_text(doc, "The About Project page documents the business problem, dataset, modelling workflow, findings, and conclusion. It gives users enough context to interpret the dashboard responsibly and clarifies that the project is designed to support customer-retention decisions. Including this page strengthens transparency by connecting each dashboard feature to the underlying analytical work rather than presenting model outputs without explanation.")
    add_figure(doc, "46_Final_Streamlit_About_Project.png", "Figure 14. Final About Project page summarizing objectives, methods, findings, and project context.", width=6.1)

    add_heading(doc, "10. Limitations and Ethical Considerations", 1)
    add_bullets(doc, [
        "The dataset is a historical snapshot. It cannot prove that any variable causes churn, and relationships may change over time.",
        "Only the variables available in the dataset were modelled. Important drivers such as service interactions, complaints, product pricing, and digital engagement are not represented.",
        "The project reports performance on one train-test split. Cross-validation, calibration checks, threshold optimization, and monitoring on future data would strengthen production readiness.",
        "Sensitive or protected characteristics must not be used to produce unfair treatment. Segment differences should be monitored for bias and used carefully in governance reviews.",
        "Customer data must be managed under applicable privacy, security, consent, and data-retention requirements. Model outputs should be access-controlled and auditable.",
    ])

    add_heading(doc, "11. Conclusion", 1)
    add_text(doc, "This study demonstrates how customer churn analytics can combine descriptive segmentation with predictive modelling to support retention decisions in a European banking context. The analysis found a churn rate of 20.37%, with especially elevated rates among German and inactive customers. Random forest provided the strongest reported predictive performance, achieving 86.60% accuracy and materially better churn-class recall and F1-score than logistic regression. The accompanying dashboard gives stakeholders a practical way to explore segments and obtain indicative risk estimates. Future work should add richer behavioural data, calibrate decision thresholds to intervention cost, validate performance over time, and maintain robust fairness and privacy controls.")

    add_heading(doc, "References", 1)
    refs = [
        "Breiman, L. (2001). Random forests. Machine Learning, 45(1), 5-32. https://doi.org/10.1023/A:1010933404324",
        "Burez, J., & Van den Poel, D. (2009). Handling class imbalance in customer churn prediction. Expert Systems with Applications, 36(3), 4626-4636. https://doi.org/10.1016/j.eswa.2008.05.027",
        "Pedregosa, F., Varoquaux, G., Gramfort, A., et al. (2011). Scikit-learn: Machine learning in Python. Journal of Machine Learning Research, 12, 2825-2830.",
        "Project dataset and analysis scripts. (2026). European Bank Customer Churn Analytics project repository. Internal academic project material.",
        "Verbeke, W., Martens, D., Mues, C., & Baesens, B. (2012). Building comprehensible customer churn prediction models with advanced rule induction techniques. Expert Systems with Applications, 38(3), 2354-2364. https://doi.org/10.1016/j.eswa.2010.08.023",
    ]
    for ref in refs:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.25)
        p.paragraph_format.first_line_indent = Inches(-0.25)
        p.paragraph_format.space_after = Pt(5)
        set_font(p.add_run(ref), size=10.5)

    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    build()
