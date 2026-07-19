from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUTPUT = Path(__file__).with_name("European_Bank_Churn_Executive_Summary.docx")
NAVY = "0B2545"
BLUE = "2E74B5"
MUTED = "5B6573"


def set_run(run, size=11, color=NAVY, bold=False, italic=False):
    run.font.name = "Calibri"
    run._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor.from_string(color)
    run.bold = bold
    run.italic = italic


def paragraph(doc, text, style="Normal", align=None, lead=None):
    p = doc.add_paragraph(style=style)
    if align is not None:
        p.alignment = align
    if lead and text.startswith(lead):
        set_run(p.add_run(lead), bold=True)
        set_run(p.add_run(text[len(lead):]))
    else:
        set_run(p.add_run(text))
    return p


def bullets(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        set_run(p.add_run(item))


def setup(doc):
    section = doc.sections[0]
    section.top_margin = Inches(0.78)
    section.bottom_margin = Inches(0.72)
    section.left_margin = Inches(0.9)
    section.right_margin = Inches(0.9)
    section.header_distance = Inches(0.3)
    section.footer_distance = Inches(0.3)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    normal.font.size = Pt(10.8)
    normal.font.color.rgb = RGBColor.from_string(NAVY)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.1

    for name, size, color, before, after in [
        ("Title", 23, NAVY, 0, 8),
        ("Heading 1", 15, BLUE, 12, 5),
        ("Heading 2", 12, NAVY, 8, 3),
    ]:
        style = doc.styles[name]
        style.font.name = "Calibri"
        style._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
        style._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string(color)
        style.font.bold = True
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True

    for name in ("List Bullet", "List Number"):
        style = doc.styles[name]
        style.font.name = "Calibri"
        style.font.size = Pt(10.5)
        style.paragraph_format.space_after = Pt(3)
        style.paragraph_format.line_spacing = 1.08

    h = section.header.paragraphs[0]
    h.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    set_run(h.add_run("European Bank Customer Churn Analytics | Executive Summary"), size=8, color=MUTED)
    f = section.footer.paragraphs[0]
    f.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_run(f.add_run("Government and Stakeholder Brief | July 2026"), size=8, color=MUTED)


def build():
    doc = Document()
    setup(doc)

    # Page 1 - mandate and evidence
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(3)
    set_run(p.add_run("EXECUTIVE SUMMARY"), size=11, color=BLUE, bold=True)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(6)
    set_run(p.add_run("European Bank Customer Churn Analytics"), size=24, color=NAVY, bold=True)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(15)
    set_run(p.add_run("A stakeholder brief on customer retention, responsible analytics, and implementation priorities"), size=11.5, color=MUTED)

    paragraph(doc, "Purpose", "Heading 1")
    paragraph(doc, "This brief summarizes an end-to-end analytics project designed to help a European retail bank understand and reduce customer churn. It is intended for government stakeholders, banking leaders, consumer-protection teams, and delivery partners who need a concise view of the evidence, the public-interest safeguards, and the actions required for responsible adoption.")
    paragraph(doc, "What was analysed", "Heading 1")
    paragraph(doc, "The project examined 10,000 anonymized customer records covering customer geography, age, gender, tenure, balance, product use, credit-card status, active membership, estimated salary, and churn outcome. Data-quality checks found no missing values and no duplicate records. The work combined descriptive analysis, machine-learning comparison, and an interactive Streamlit dashboard for decision support.")
    paragraph(doc, "Headline findings", "Heading 1")
    bullets(doc, [
        "2,037 customers, or 20.37% of the dataset, had exited the bank.",
        "Germany showed the highest observed churn rate at 32.44%, compared with 16.15% in France and 16.67% in Spain.",
        "Inactive members had a churn rate of 26.85%, compared with 14.27% for active members, making engagement a practical retention priority.",
        "Random forest outperformed the logistic-regression baseline, achieving 86.60% accuracy and identifying 183 churned customers in the test data, compared with 79 identified by the baseline model.",
    ])
    paragraph(doc, "Stakeholder message", "Heading 1")
    paragraph(doc, "The project demonstrates that customer data can help focus retention resources where they are most needed. It should be used as a decision-support system, not as an automated mechanism for denying service, changing eligibility, or treating customers unfairly. Human review, transparent communication, privacy controls, and routine fairness monitoring are essential conditions for use.")

    doc.add_page_break()

    # Page 2 - policy and action
    paragraph(doc, "Priority Actions for Banking and Public-Sector Stakeholders", "Heading 1")
    paragraph(doc, "The findings provide a practical basis for targeted action. The recommended approach is to combine model-led prioritization with customer-centered service improvement rather than relying on a generic campaign or a single risk score.")
    paragraph(doc, "1. Strengthen proactive customer engagement", "Heading 2")
    paragraph(doc, "Use the dashboard to identify customers with low activity and elevated churn risk. Appropriate actions include clear product guidance, digital-banking support, service follow-up, and tailored outreach. Interventions should be helpful and proportionate, with opt-out and communication-preference controls.")
    paragraph(doc, "2. Investigate regional churn differences", "Heading 2")
    paragraph(doc, "The higher observed churn in Germany is a prioritization signal, not a causal conclusion. A focused review should examine customer complaints, service performance, pricing, product suitability, channel access, and local market conditions before deciding on corrective action.")
    paragraph(doc, "3. Use the model to allocate attention, not to make final decisions", "Heading 2")
    paragraph(doc, "The random forest model should create a reviewed outreach queue. Relationship managers and service teams should consider the score alongside the customer's history, stated needs, vulnerability indicators where lawfully available, and current service context. This prevents a statistical estimate from becoming an unchallengeable decision.")
    paragraph(doc, "4. Track outcomes and value", "Heading 2")
    bullets(doc, [
        "Monitor retention rate, complaint rate, customer satisfaction, and engagement after each intervention.",
        "Measure false positives, missed churners, and operational workload to set an appropriate outreach threshold.",
        "Run controlled pilots before scaling, comparing contact strategies and documenting customer outcomes.",
        "Report results in a shared dashboard so that executives, regulators, and delivery partners can see both benefits and risks.",
    ])
    paragraph(doc, "Expected public and business value", "Heading 1")
    paragraph(doc, "A responsible churn programme can improve continuity of service, reduce avoidable customer loss, make service resources more targeted, and give management earlier visibility of regional or engagement-related issues. It can also support consumer-protection goals when retention outreach is transparent, respectful, and designed to solve genuine customer problems rather than simply delay exit.")

    doc.add_page_break()

    # Page 3 - governance and delivery
    paragraph(doc, "Governance, Safeguards, and Delivery Roadmap", "Heading 1")
    paragraph(doc, "Strong governance is required because churn prediction uses customer-level information and can influence contact decisions. The project should therefore proceed through a controlled implementation pathway that protects customers, supports accountability, and allows results to be independently reviewed.")
    paragraph(doc, "Minimum safeguards", "Heading 2")
    bullets(doc, [
        "Privacy and security: restrict access to authorized users, minimize data collection, document retention periods, and comply with applicable data-protection requirements.",
        "Fairness: monitor performance and outcomes across relevant customer groups; do not use protected characteristics to disadvantage customers or set unequal service terms.",
        "Human oversight: require staff review before material customer-contact decisions and provide escalation routes for exceptional circumstances.",
        "Transparency: record model purpose, inputs, metrics, limitations, and the responsible owner; communicate the role of analytics clearly to internal users.",
        "Model monitoring: test performance over time, detect data drift, review false-positive and false-negative patterns, and retrain only under documented controls.",
    ])
    paragraph(doc, "Suggested 90-day delivery roadmap", "Heading 2")
    bullets(doc, [
        "Days 1-30: confirm governance ownership, validate data permissions, review the German and inactive-member findings, and set initial outreach rules.",
        "Days 31-60: run a limited pilot using the dashboard, train staff, collect customer-feedback and operational-outcome data, and review fairness indicators.",
        "Days 61-90: evaluate pilot results, refine the risk threshold and contact journey, publish a stakeholder monitoring summary, and decide whether to scale.",
    ])
    paragraph(doc, "Conclusion", "Heading 1")
    paragraph(doc, "The European Bank Customer Churn Analytics project provides a credible starting point for better-targeted retention activity. Its strongest contribution is the combination of transparent descriptive evidence, comparative modelling, and a usable dashboard. The next step is not unrestricted automation; it is a governed pilot that uses the model to support better service, protects customers, and measures results openly.")
    paragraph(doc, "Prepared from the European Bank Customer Churn Analytics research paper and final dashboard. Figures are based on the project dataset and reported model results.", lead="Prepared from ")

    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    build()
