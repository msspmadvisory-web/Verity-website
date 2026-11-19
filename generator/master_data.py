"""Generic master content: what the PMO Assistant fills from any SOW/PWS. Placeholders in [brackets]."""
import datetime as dt
import xyz_data as X
D = dt.date

CUSTOMER = "[Agency / customer name]"
SHORT = "[Customer]"
SOW = "[Contract / task order number — SOW or PWS title]"
PROJECT = "[Program or engagement name]"
ASSUMPTION = "Durations are the MSS lifecycle defaults (Phase 1: 4–6 weeks; Phase 2: 3–4 weeks; Phase 3: 6–12 weeks; Phase 4 monthly; Phase 5 quarterly and at option year). On SOW upload the PMO Assistant replaces them with the SOW's dates, frequencies and periods of performance."
HEADER_SCOPE = "PMO as a Service"
LABEL_SCOPE = "MASTER — filled from the SOW / PWS on upload"
GENERATED = "[Generated from the SOW on MM/DD/YYYY by the MSS PMO Assistant; analyst-reviewed]"
FOLDER_HINT = "MSSInc/PMO Support/[Customer] Engagement/"

ROLES = [
    ("EE", "Engagement Executive (Founding Principal)", "MSS", "Accountable for contract performance, quality and the client relationship; escalations."),
    ("SL", "PMO Service Lead", "MSS", "Day-to-day lead; single point of contact for the Federal PMO Director; runs the cadence; approves all outputs before release."),
    ("AN", "PMO Analysts (CPIC, EVM, risk and compliance, reporting)", "MSS", "Prepare packages, schedules, EVM, registers, FITARA evidence and dashboards."),
    ("GS", "Governance Secretariat / Acquisition Support", "MSS", "Board agendas, decision packages, minutes; SOW/PWS technical review; vendor deliverable checks (no contracting authority)."),
    ("CC", "Methodology / CoE Coach", "MSS", "Playbooks, templates, training, FAC-P/PM and GS-2210 coaching."),
    ("AI", "AI Enablement Lead", "MSS", "Installs and runs the local PMO Assistant inside the client boundary; audit log; accuracy monitoring."),
    ("SA", "Security / ATO Liaison", "MSS", "Supports the ISSO with SSP and privacy inputs and monitoring evidence; the agency owns the ATO."),
    ("QA", "QA Reviewer", "MSS", "Independent check of key deliverables before release."),
    ("CI", "Agency CIO / Sponsor", "Federal", "PMO sponsor and charter signatory; FITARA authority; CIO ratings; TechStat."),
    ("PD", "Federal PMO Director", "Federal", "Government lead for the PMO; sets priorities; accepts PMO outputs."),
    ("CR", "COR", "Federal", "Oversees contract performance; formally accepts deliverables."),
    ("CO", "Contracting Officer", "Federal", "Sole authority to change scope or price."),
    ("BD", "Governance boards (IRB / TRB / CCB)", "Federal", "Approve funding gates, architecture decisions and baseline changes."),
    ("AO", "Authorizing Official / ISSO", "Federal", "Owns the ATO and security decisions."),
]
ROLE_NOTE = "On SOW upload, roles not funded by the SOW's labor categories are flagged; client roles are renamed for non-federal clients (for example a prime contractor)."
RACI_KEY = X.RACI_KEY.replace("(XYZ)", "(government)")

OBL = [
    ("D-01", "PMO maturity assessment and scorecard", "[ ]", "Word", "[from SOW]", 1, "1.6_1_Maturity_Scorecard.docx", "SL"),
    ("D-02", "Gap analysis and quick wins", "[ ]", "Word", "[from SOW]", 1, "1.6_2_Gap_Analysis_and_Quick_Wins.docx", "AN"),
    ("D-03", "KPI baseline report", "[ ]", "Word", "[from SOW]", 1, "1.7_1_KPI_Baseline_Report.docx", "AN"),
    ("D-04", "Assessment report, roadmap and business case", "[ ]", "Word", "[from SOW]", 1, "1.8_1_PMO_Assessment_Report.docx; 1.8_2_Roadmap_and_Business_Case.docx", "SL"),
    ("D-05", "PMO charter", "[ ]", "Word", "[from SOW]", 2, "2.7_1_PMO_Charter.docx", "SL"),
    ("D-06", "Governance framework and board charters", "[ ]", "Word", "[from SOW]", 2, "2.3_1_Governance_Framework.docx; 2.3_2_Governance_Board_Charter.docx", "GS"),
    ("D-07", "RACI and decision rights", "[ ]", "Word", "[from SOW]", 2, "2.4_1_PMO_RACI_and_Decision_Rights_Matrix.docx", "SL"),
    ("D-08", "KPI and performance framework", "[ ]", "Word", "[from SOW]", 2, "2.5_1_KPI_and_Performance_Framework.docx", "AN"),
    ("D-09", "PM methodology playbook and project templates", "[ ]", "Word", "[from SOW]", 2, "2.6_1_PM_Methodology_Playbook.docx", "CC"),
    ("D-10", "Template library and SOPs", "[ ]", "Word", "[from SOW]", 3, "3.2_1_Template_Library_Index_and_Version_Log.docx; 3.2_2_SOP_Template_and_Catalog.docx", "CC"),
    ("D-11", "AI deployment inside the client boundary", "[ ]", "Plan + record", "[from SOW]", 3, "3.4_1_AI_Solution_Design_and_Deployment_Plan.docx", "AI"),
    ("D-12", "Security authorization support (SSP, PIA inputs, 508)", "[ ]", "Inputs", "[from SOW]", 3, "3.5_1_Security_Authorization_Support_Tracker.docx", "SA"),
    ("D-13", "Training plan and records", "[ ]", "Word", "[from SOW]", 3, "3.6_1_Training_Plan_and_Curriculum.docx", "CC"),
    ("D-14", "Weekly status report", "[ ]", "Report", "Weekly", 4, "1.1_4_Weekly_Status_Report.docx", "SL"),
    ("D-15", "Monthly program review (PMR) package", "[ ]", "Deck", "Monthly", 4, "3.8_1_Monthly_Program_Review_Package.docx", "SL"),
    ("D-16", "EVM / CPI-SPI variance analysis and KPI scorecard", "[ ]", "Report", "Monthly", 4, "4.2_1_Variance_Analysis_Report.docx; 4.2_2_KPI_Scorecard_Report.docx", "AN"),
    ("D-17", "Enterprise risk and issue register", "[ ]", "Register", "Continuous", 4, "4.4_1_Enterprise_Risk_and_Issue_Register.docx", "AN"),
    ("D-18", "Board decision packages and minutes", "[ ]", "Package", "Each meeting", 4, "3.7_1_Board_Meeting_Agenda_and_Decision_Package.docx", "GS"),
    ("D-19", "FITARA quarterly checklist and evidence binder", "[ ]", "Binder", "Quarterly", 4, "4.8_1_FITARA_Quarterly_Checklist_and_Evidence_Binder.docx", "AN"),
    ("D-20", "Vendor performance and SLA tracker", "[ ]", "Tracker", "Monthly", 4, "4.8_3_Vendor_Performance_and_SLA_Tracker.docx", "GS"),
    ("D-21", "Benefits realization report", "[ ]", "Report", "Yearly", 5, "5.2_1_Benefits_Realization_Report.docx", "SL"),
    ("D-22", "Lessons learned and updated playbooks", "[ ]", "Register", "Quarterly", 5, "5.4_2_Lessons_Learned_Register.docx", "CC"),
    ("D-23", "Transition-out and knowledge-transfer plan", "[ ]", "Plan", "Option-year end", 5, "5.9_1_Transition_Out_Plan.docx; 5.9_2_Knowledge_Transfer_Checklist.docx", "SL"),
]
ACCEPT_DEFAULT = "[Acceptance criteria from SOW / QASP; COR accepts]"
REG_NOTE = "MASTER. On SOW upload the PMO Assistant replaces these example rows with every 'shall', deliverable and report found in the SOW, each with its paragraph reference."
FLAGS = [
    ("High", "Inherently governmental verbs (approve, accept, decide, obligate, supervise federal staff, assign CIO ratings)", "[ ]", "Rewrite as 'prepare for decision'; raise with CO"),
    ("High", "Conflict of interest: independent review (TechStat, IBR, IV&V) combined with delivery PM support", "[ ]", "Raise with EE and CO"),
    ("High", "Dates in the past or contradicting each other", "[ ]", "Re-baseline with COR"),
    ("High", "Contradictory requirements between SOW sections", "[ ]", "Clarify at kickoff"),
    ("High", "AI-use or data-location limits in SOW or clauses", "[ ]", "Set the AI boundary; local package only"),
    ("Medium", "Deliverable required but no MSS template", "[ ]", "Draft a new template outline"),
    ("Medium", "MSS catalog item not bought by the SOW", "[ ]", "Optional only; CO direction needed"),
    ("Medium", "Missing acceptance criteria or review period", "[ ]", "Propose criteria at kickoff"),
    ("Medium", "Labor categories do not cover an MSS role", "[ ]", "Adjust staffing"),
    ("Low", "Drafting errors and undefined terms", "[ ]", "Glossary and kickoff"),
]
QUESTIONS = ["Period of performance and option dates?", "Names of the sponsor, government lead, COR and board chairs?", "Review period and acceptance criteria per deliverable?",
             "Reporting formats and calendar (fiscal year, blackout periods)?", "Which tools and templates must be used?", "Is a local AI model approved inside the boundary? Which ones?",
             "Which data sources may the PMO Assistant read?", "Security and onboarding requirements for staff?"]

S = D(2027, 1, 4)
def w(n):
    return S + dt.timedelta(weeks=n)
RM_REL = S
RM_XMIN, RM_XMAX = S - dt.timedelta(days=10), w(56)
ROWS = [
    ("Phase 1  Assess and diagnose", w(0), w(6), "phase"),
    ("Mobilize, definitions, data call", w(0), w(3), "work"),
    ("Interviews, maturity, gaps, KPI baseline", w(2), w(6), "work"),
    ("Phase 2  Charter and design", w(6), w(10), "phase"),
    ("Charter, governance boards, RACI", w(6), w(9), "work"),
    ("KPIs, methodology, templates", w(7), w(10), "work"),
    ("Phase 3  Stand up and deploy", w(10), w(22), "phase"),
    ("Toolkit and local AI deployment", w(10), w(18), "work"),
    ("Security support, 508, training", w(12), w(22), "work"),
    ("Phase 4  Operate and control", w(22), w(52), "phase"),
    ("Monthly PMR and reporting cycle", w(22), w(52), "work"),
    ("Quarterly FITARA and KPI reviews", w(26), w(52), "work"),
    ("Phase 5  Improve and transition", w(44), w(52), "phase"),
    ("Annual review, benefits, renewal", w(44), w(52), "work"),
]
MILESTONES = [("Kickoff", w(0.3), 1, False), ("G1", w(6), 0, True), ("G2", w(10), 3, True), ("G3", w(22), 6, True), ("First PMR", w(26), 10, False),
              ("G4 monthly", w(30), 9, False), ("G5", w(52), 12, True)]
BLACKOUTS = []
MILESTONE_TABLE = [
    ("M01", "Kickoff; access; AI boundary agreed", "Week 1", "Work plan", "Federal PMO Director", "[ ]"),
    ("M02", "G1 — Findings accepted", "Week 6", "D-01 to D-04", "Agency sponsor", "[ ]"),
    ("M03", "G2 — Charter signed", "Week 10", "D-05 to D-09", "Agency CIO", "[ ]"),
    ("M04", "G3 — Ready to operate", "Week 22", "D-10 to D-13", "Authorizing Official", "[ ]"),
    ("M05", "First monthly PMR released", "Week 26", "D-15, D-16", "Federal PMO Director", "[ ]"),
    ("M06", "G4 — Board decisions (each month)", "Monthly", "D-18", "IRB / CCB / TechStat chair", "[ ]"),
    ("M07", "G5 — Renew or exit", "Week 52 / option year", "D-21 to D-23", "CO and sponsor", "[ ]"),
]
RM_TITLE = "PMO as a Service — engagement roadmap (master)"
RM_SUB = "Default durations; replaced by SOW dates on upload. Navy = phase, light = work stream, diamond = gate (red = gate decided by a federal official)"
RM_RULES = [("SOW dates first: ", "start, due dates, frequencies and review periods come from the SOW; defaults fill gaps and are marked as assumptions."),
            ("Phases switched by the SOW: ", "only phases whose tasks the SOW buys appear; a Phase 4-only task order gets a compressed onboarding."),
            ("Blackouts and fiscal calendar: ", "loaded from the client when provided."),
            ("Dates are code, not AI: ", "the schedule is calculated; AI drafts narrative only.")]

SDLC_STAGES = [("Initiate", "Charter, plan", "Governance", None, "M3 Readiness"), ("Assess", "Current state", "Requirements", "Findings", "M3 Readiness"),
               ("Design", "Solution design", "Security, data", "Design", "M3 Selection"), ("Build", "Configure, build", "Integrate, convert", None, "M3 Migration"),
               ("Test", "Functional, load", "Security, 508", "Test exit", "M3 Migration"), ("Readiness", "Mock cutovers", "Training", "Go / no-go", "M3 Migration"),
               ("Deploy", "Cutover", "Rollback gates", None, "M3 Migration"), ("Operate", "Hypercare, O&M", "Benefits, closeout", "Acceptance", "M3 Operations")]
SDLC_TITLE = "Hybrid SDLC the PMO governs (master)"
SDLC_SUB = "Plan-driven gates for design and go-live; iterative build and test; aligned to GSA M3 for financial systems"
SDLC_LOOP = "Iterate per release or environment wave: build → test → fix → promote"
SDLC_NOTE = "Gold diamonds are program gates decided by the government. Top labels show the GSA M3 phase for financial-system programs."
SDLC_PURPOSE = "The delivery method for the program the PMO governs. On SOW upload, stages, environments and gates are tailored to what the SOW buys."
SDLC_METHOD = [("Plan-driven where mistakes are costly: ", "design approval, go / no-go and cutover follow fixed gates and signed checklists."),
               ("Iterative where learning helps: ", "build and test run in releases, sprints or environment waves."),
               ("Kanban for issues and defects: ", "one board reviewed in the weekly status."),
               ("Financial systems: ", "GSA M3 phases nest inside PMO Phases 3–4 (Oracle Federal Financials, CGI Momentum, Oracle EPM).")]
SDLC_TABLE = [
    ("1 Initiate", "Start under agreed rules", "Charter; plan; governance; RACI", "Award; government lead named", "Plan baselined", "PMP, IMS", "M3 Readiness"),
    ("2 Assess", "Know the current state", "Current-state analysis; requirements; data quality", "Access to data", "Findings accepted", "Assessment, RTM", "M3 Readiness"),
    ("3 Design", "Agree the target", "Solution and integration design; security; data conversion approach", "Findings accepted", "Design approved", "Design docs", "M3 Selection"),
    ("4 Build", "Build in increments", "Configure; build; integrate; convert data", "Design approved", "Increment passes smoke test", "Build records", "M3 Migration"),
    ("5 Test", "Prove it works", "Functional; integration; performance; security; Section 508", "Test strategy approved", "Exit criteria met", "Test results", "M3 Migration"),
    ("6 Readiness", "Make go-live predictable", "Mock cutovers; training; readiness reviews", "Test exit", "Go / no-go decided", "Readiness checklist", "M3 Migration"),
    ("7 Deploy", "Go live safely", "Cutover; validation; rollback gates", "Go", "Live", "Runbook", "M3 Migration"),
    ("8 Operate", "Stabilize and realize value", "Hypercare; O&M handover; benefits; closeout", "Live", "Acceptance", "Benefits report", "M3 Operations"),
]
ENV_HEADING = "Environment promotion path (tailored from the SOW)"
ENVIRONMENTS = [("1", "Development", "Build and configure", "Release 1", "Smoke test"), ("2", "Test", "Functional and integration testing", "Release 1", "Test suite"),
                ("3", "UAT / staging", "User acceptance; load", "Release 1", "UAT sign-off"), ("4", "Training", "End-user training", "Before go-live", "Training data check"),
                ("5", "Production", "Live system", "Go-live", "Go / no-go"), ("DR", "Disaster recovery", "Recovery site", "Before go-live", "Failover test")]
SDLC_CONTROLS = ["All changes go through the change control board.", "Each environment has a definition of done.",
                 "Test exit requires no open critical defects.", "Go-live follows the runbook's decision gates.",
                 "AI assist runs locally inside the client boundary; every AI-drafted item is signed by a named analyst."]

LC_TITLE = "Lifecycle management — PMO as a Service (master)"
LC_SUB = "Generated from the uploaded SOW / PWS: intake, five gated phases, governance throughout, human review on every AI output"
LC_INTAKE = ["Upload SOW / PWS", "Extract obligations", "Tailor lifecycle"]
LC_PHASES = [("1  Assess", "4–6 weeks", "Maturity, gaps,", "KPI baseline"), ("2  Charter", "3–4 weeks", "Charter, boards,", "KPIs, playbook"),
             ("3  Stand up", "6–12 weeks", "Toolkit, local AI,", "ATO support"), ("4  Operate", "Monthly", "PMR, EVM, risk,", "FITARA, boards"),
             ("5  Improve", "Quarterly / option yr", "Benefits, lessons,", "renew or transition")]
LC_GATES = [("G1 Findings", "Agency sponsor"), ("G2 Charter signed", "Agency CIO"), ("G3 Ready", "Authorizing Official"), ("G4 Decisions", "IRB / CCB / TechStat"), ("G5 Renew / exit", "CO and sponsor")]
LC_CADENCE = "Throughout: weekly status  ·  monthly PMR  ·  IRB / TRB / CCB secretariat  ·  risk, issue, decision and change logs  ·  quarterly FITARA"
HITL = [("Ingest", "agency-approved sources"), ("AI draft", "local model cites sources"), ("Analyst verifies", "named MSS analyst signs"),
        ("Federal decision", "government owner decides"), ("Log and learn", "audit trail kept locally")]
LC_FOOTER = "Gates belong to the government (FAR Subpart 7.5). The PMO prepares decision packages; it never makes the decision."
GATE_TABLE = [("G1", "Findings accepted", "Agency sponsor", "Maturity scorecard, gap analysis, KPI baseline, roadmap"),
              ("G2", "Charter signed", "Agency CIO", "PMO charter, governance model, KPI set, management plan"),
              ("G3", "Ready to operate", "Authorizing Official", "Toolkit live; local AI deployed in the boundary; ATO; training done"),
              ("G4", "Board decisions", "IRB, CCB, TechStat chair", "Monthly PMR and decision packages"),
              ("G5", "Renew or exit", "CO and agency sponsor", "Benefits report, lessons learned, renewal or transition plan")]
CADENCE_TABLE = [("Weekly status report", "Weekly", "PMO Service Lead", "Federal PMO Director, COR", "1.1_4"),
                 ("Monthly program review (PMR)", "Monthly", "PMO Service Lead", "PMO Director, boards", "3.8_1"),
                 ("Board meetings (IRB / TRB / CCB)", "Per charter", "Governance Secretariat", "Board members", "3.7_1, 3.7_2"),
                 ("Risk, issue, change, dependency review", "Weekly", "PMO Analysts", "PMO Director", "4.4_1–4.4_3"),
                 ("FITARA quarterly checklist", "Quarterly", "PMO Analysts", "CIO (attests)", "4.8_1"),
                 ("SLA report", "Monthly", "PMO Service Lead", "COR", "MASTER_05_SLA_Matrix")]

PHASES = [
 dict(num=1, name="Assess and diagnose", folder="Phase 1 - Assess", window="Default 4–6 weeks (from SOW on upload)",
  purpose="Build a fact-based picture of current governance, portfolio and PMO practice; agree definitions; set the KPI baseline and roadmap.",
  entry=["Award and kickoff held", "Government lead named", "Scope confirmed"],
  steps=[("1.1", "Mobilize and onboard", "Wk 1", "Onboard staff; agree communications and meeting calendar; record the AI boundary; start the action, decision and risk log.", "Drafts minutes and status", "SL approves", "1.1_1–1.1_4"),
         ("1.2", "Agree definitions and framework", "Wk 1–2", "Agree what portfolio, program, project and investment mean here; tailor the assessment rubric; agree the interview plan.", "Drafts glossary from agency policy", "PMO Director approves framework", "1.2_1–1.2_3"),
         ("1.3", "Data call", "Wk 1–3", "Issue the data call; log every artifact in the evidence register.", "Indexes artifacts; extracts fields", "Analyst verifies against source", "1.3_1, 1.3_2"),
         ("1.4", "Interviews and survey", "Wk 2–3", "Interview CIO office, CFO, CAO, CISO, boards, PMs; run the survey.", "Groups themes", "Analyst confirms", "1.4_1–1.4_3"),
         ("1.5", "Analyze current state", "Wk 3–4", "Inventory the portfolio; map governance; align to the strategic plan; assess data quality.", "Cross-references plan to projects", "Analyst verifies", "1.5_1–1.5_4"),
         ("1.6", "Score maturity and gaps", "Wk 3–4", "Score maturity; list gaps and quick wins.", "Pre-scores against rubric", "SL validates", "1.6_1, 1.6_2"),
         ("1.7", "Set the KPI baseline", "Wk 4", "Measure baseline KPIs with available data.", "Calculates metrics", "Analyst verifies", "1.7_1"),
         ("1.8", "Report and roadmap", "Wk 4–5", "Write the assessment report, roadmap and business case; brief executives.", "Drafts report sections", "QA reviews; SL releases", "1.8_1–1.8_3"),
         ("1.9", "Validate and Gate G1", "Wk 5–6", "Resolve comments; sponsor accepts findings in writing.", "Drafts comment responses", "Sponsor decides", "1.9_1–1.9_3")],
  exit=["Report and roadmap accepted", "Gate G1 signed"], gate=("G1", "Findings accepted", "Agency sponsor"),
  raci=[("Mobilize and AI boundary", "SL:R EE:A AI:C PD:D AO:C"), ("Definitions and framework", "SL:R AN:C PD:D"), ("Data call and evidence", "AN:R SL:A PD:I"),
        ("Interviews and analysis", "AN:R SL:A CI:C PD:C"), ("Maturity, gaps, KPI baseline", "AN:R SL:A QA:C PD:I"), ("Report, roadmap, G1", "SL:R EE:A QA:C CI:D PD:C")]),
 dict(num=2, name="Charter and design", folder="Phase 2 - Charter and Design", window="Default 3–4 weeks",
  purpose="Formally establish PMO scope, authority and governance.",
  entry=["G1 passed"],
  steps=[("2.1", "Plan the design work", "Wk 1", "Set the Phase 2 work plan.", "—", "SL approves", "2.1_1"),
         ("2.2", "Operating model and service catalog", "Wk 1–2", "Choose PMO functions and services.", "Drafts from catalog", "PD decides", "2.2_1"),
         ("2.3", "Governance framework", "Wk 1–3", "Draft board charters, stage gates and policy crosswalk.", "Drafts charters from templates", "CIO approves", "2.3_1–2.3_4"),
         ("2.4", "RACI and decision rights", "Wk 2", "Agree who decides what.", "Pre-fills RACI", "PD agrees", "2.4_1"),
         ("2.5", "KPIs and reporting", "Wk 2–3", "Define KPIs, formulas, calendar and dashboard needs.", "Drafts definitions", "PD agrees", "2.5_1, 2.5_2"),
         ("2.6", "Methodology and templates", "Wk 2–4", "Publish the playbook and project templates.", "Tailors templates", "CC approves", "2.6_1–2.6_12"),
         ("2.7", "PMO charter and plan", "Wk 3–4", "Draft the charter and first-year schedule.", "Drafts charter", "SL tailors", "2.7_1, 2.7_2"),
         ("2.8", "Change management", "Wk 3–4", "Plan rollout communications.", "Drafts messages", "PD approves", "2.8_1"),
         ("2.9", "Gate G2", "Wk 4", "CIO signs the charter.", "—", "CIO decides", "2.9_1, 2.9_2")],
  exit=["Charter signed", "Governance and KPIs agreed"], gate=("G2", "Charter signed", "Agency CIO"),
  raci=[("Operating model", "SL:R EE:A PD:D"), ("Governance and boards", "GS:R SL:A BD:C CI:D"), ("RACI and KPIs", "SL:R AN:C PD:D"),
        ("Methodology and templates", "CC:R SL:A PD:C"), ("Charter and G2", "SL:R EE:A QA:C CI:D")]),
 dict(num=3, name="Stand up and deploy", folder="Phase 3 - Stand Up", window="Default 6–12 weeks",
  purpose="Deploy the PMO toolkit and the local AI assistant inside the client environment.",
  entry=["G2 passed"],
  steps=[("3.1", "Stand-up plan", "Wk 1", "Plan tasks; track readiness; record tool ownership and IP.", "—", "SL approves", "3.1_1, 3.1_2"),
         ("3.2", "Template library and SOPs", "Wk 1–4", "Load templates with version control; write SOPs.", "Indexes library", "CC approves", "3.2_1, 3.2_2"),
         ("3.3", "Tools and data integration", "Wk 2–8", "Configure tools and data sources; test dashboards; migrate data.", "—", "AN verifies", "3.3_1–3.3_4"),
         ("3.4", "Local AI deployment", "Wk 2–8", "Install the PMO Assistant and an approved open-weight model inside the boundary; test accuracy and security.", "—", "ISSO approves", "3.4_1–3.4_5"),
         ("3.5", "Security support", "Wk 2–10", "Support SSP, PTA / PIA, Section 508 and supply chain checks.", "Drafts inputs", "AO decides", "3.5_1–3.5_4"),
         ("3.6", "Training", "Wk 6–10", "Train users; record results; publish quick reference.", "Drafts guide", "CC delivers", "3.6_1–3.6_3"),
         ("3.7", "First board cycle", "Wk 8–10", "Run the first board meeting with packages and minutes.", "Drafts package", "Board decides", "3.7_1, 3.7_2"),
         ("3.8", "First PMR cycle", "Wk 9–11", "Produce the first PMR and review the cycle.", "Drafts PMR", "SL releases", "3.8_1, 3.8_2"),
         ("3.9", "Readiness and G3", "Wk 11–12", "Operational readiness review; AO approves; plan Phase 4.", "—", "AO decides", "3.9_1–3.9_4")],
  exit=["Toolkit live", "AI running inside the boundary", "G3 signed"], gate=("G3", "Ready to operate", "Authorizing Official"),
  raci=[("Template library and tools", "CC:R SL:A AN:C PD:I"), ("Local AI deployment", "AI:R SL:A SA:C AO:D"), ("Security support", "SA:R SL:A AO:D"),
        ("Training", "CC:R SL:A PD:C"), ("First board and PMR cycle", "GS:R SL:A BD:D PD:C"), ("Readiness and G3", "SL:R EE:A QA:C AO:D")]),
 dict(num=4, name="Operate and control", folder="Phase 4 - Operate and Control", window="Monthly cycle (frequencies from the SOW)",
  purpose="Run governance, performance and compliance oversight every month.",
  entry=["G3 passed"],
  steps=[("4.1", "Collect status", "Days 1–3", "Collect monthly status; check data quality; log ad hoc requests.", "Pre-fills from systems", "AN verifies", "4.1_1–4.1_3"),
         ("4.2", "Analyze performance", "Days 3–5", "Variance analysis (CPI/SPI); KPI scorecard; budget execution.", "Explains variances (math is code)", "AN verifies", "4.2_1–4.2_3"),
         ("4.3", "Review and release the PMR", "Days 5–6", "QA and release the PMR.", "Drafts narrative", "SL releases", "4.3_1"),
         ("4.4", "Risks, issues, changes, dependencies", "Weekly", "Maintain the registers; escalate.", "Flags recurring risks", "AN maintains", "4.4_1–4.4_3"),
         ("4.5", "Decisions, boards, intake", "Per board", "Run the board calendar; track decisions and actions; manage intake.", "Drafts packages", "Boards decide", "4.5_1–4.5_3"),
         ("4.6", "TechStat and corrective action", "As triggered", "Prepare TechStat packages; track corrective actions.", "Drafts package", "CIO decides", "4.6_1, 4.6_2"),
         ("4.7", "OMB portfolio reporting", "Per OMB", "Prepare portfolio submissions and business case updates.", "Pre-checks against A-11 text", "CIO approves", "4.7_1, 4.7_2"),
         ("4.8", "Compliance and vendor oversight", "Continuous / quarterly", "FITARA binder; acquisition reviews; SLA tracking; CPARS input; monitoring logs; audits.", "Pre-checks evidence", "COR / CIO decide", "4.8_1–4.8_7"),
         ("4.9", "Coaching and improvement", "Quarterly", "PMO performance review; AI monitoring; coaching; satisfaction.", "Summarizes metrics", "SL approves", "4.9_1–4.9_7")],
  exit=["Each monthly cycle released on time"], gate=("G4", "Board decisions", "IRB / CCB / TechStat chair"),
  raci=[("Status collection and analysis", "AN:R SL:A PD:I"), ("PMR review and release", "SL:R EE:A QA:C PD:C"), ("Registers and escalation", "AN:R SL:A PD:I"),
        ("Board packages and decisions", "GS:R SL:A BD:D"), ("TechStat", "AN:R SL:A CI:D"), ("FITARA and vendor oversight", "AN:R GS:C SL:A CR:D CI:C"), ("SLA report", "SL:R EE:A CR:I")]),
 dict(num=5, name="Improve and transition", folder="Phase 5 - Improve and Transition", window="Quarterly and at option year",
  purpose="Prove value, capture knowledge and renew or transition.",
  entry=["A year of operation or option-year notice"],
  steps=[("5.1", "Plan the annual review", "Wk 1", "Plan the review; prepare contingency for extension or termination.", "—", "SL approves", "5.1_1, 5.1_2"),
         ("5.2", "Measure benefits", "Wk 1–3", "Report benefits, KPIs and value; validate claims.", "Summarizes benefits", "Analyst validates", "5.2_1–5.2_3"),
         ("5.3", "Re-assess maturity", "Wk 2–4", "Compare maturity with the baseline.", "Pre-scores", "SL validates", "5.3_1"),
         ("5.4", "Feedback and lessons", "Wk 2–4", "Summarize stakeholder feedback; log lessons.", "Groups themes", "SL approves", "5.4_1, 5.4_2"),
         ("5.5", "Portfolio review", "Wk 2–5", "Operational analysis; duplication review.", "Cross-references portfolio", "AN verifies", "5.5_1, 5.5_2"),
         ("5.6", "Update charter, standards, AI", "Wk 4–6", "Annual charter, standards and AI review.", "—", "PD approves", "5.6_1, 5.6_2"),
         ("5.7", "Year-ahead plan", "Wk 5–6", "Roadmap and service plan.", "Drafts plan", "SL approves", "5.7_1"),
         ("5.8", "Renewal and G5", "Wk 6–8", "Brief renewal options; CO and sponsor decide.", "—", "CO decides", "5.8_1, 5.8_2"),
         ("5.9", "Transition (if ending)", "60–90 days", "Transition-out, knowledge transfer, handover, closeout, AI decommissioning.", "—", "COR accepts", "5.9_1–5.9_8")],
  exit=["Renewal or transition decided", "Knowledge transferred if ending"], gate=("G5", "Renew or exit", "CO and agency sponsor"),
  raci=[("Benefits and value", "SL:R AN:C EE:A PD:C"), ("Maturity re-assessment", "AN:R SL:A PD:I"), ("Lessons and updates", "CC:R SL:A PD:D"),
        ("Renewal briefing and G5", "EE:R SL:C CO:D CI:D"), ("Transition and knowledge transfer", "SL:R EE:A AI:C CR:D")]),
]

def _gen(t):
    return (t.replace("XYZ_3.8_1", "3.8_1").replace("XYZ_", "").replace("XYZ Sponsor", "Agency sponsor / CIO").replace("XYZ PM / TA", "COR / technical board")
             .replace("XYZ PM", "COR / Federal PMO Director").replace("XYZ Change Board", "CCB").replace("XYZ Security", "ISSO").replace("XYZ DaaS / XYZ resources", "client-approved resources")
             .replace("XYZ", "client").replace("06_Obligations_Register", "MASTER_06_Obligations_Register").replace("(D01–D19)", ""))
SLAS = [tuple(_gen(v) if isinstance(v, str) else v for v in s[:10]) + ("[ ]", "Proposed") for s in X.SLAS]
SLAS = [s if s[0] not in ("SLA-13", "SLA-14") else s[:1] + (s[1] + " (use if the SOW includes a cutover)",) + s[2:] for s in SLAS]
SLA_NOTE = "MASTER. On SOW upload: SOW-stated service levels are loaded as 'Agreed'; these defaults are proposed only where the SOW is silent; rows the SOW makes irrelevant are removed."
SLA_MONTHS = [f"Month {i}" for i in range(1, 13)]
SEVERITY = [tuple(_gen(v) for v in s) for s in X.SEVERITY]
