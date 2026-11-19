"""VA EHRM IDIQ PWS (through Modification P00008, July 16, 2026) — agency-side oversight PMO engagement.
MSS role assumed: PMO support to the VA EHRM Integration Office overseeing the EHRM IDIQ contractor.
Engagement start assumed January 4, 2027."""
import datetime as dt
D = dt.date

CUSTOMER = "Department of Veterans Affairs — EHRM Integration Office (EHRM IO)"
SHORT = "VA"
SOW = "VA EHRM System IDIQ PWS v3.0, through Modification P00008 (July 16, 2026)"
PROJECT = "Agency-side PMO and contractor oversight for the VA EHRM IDIQ (Cerner / Oracle Health)"
ASSUMPTION = ("MSS role assumed: agency-side oversight PMO supporting VA EHRM IO, independent of the EHRM contractor. MSS engagement start assumed "
              "January 4, 2027; contract dates are from the PWS (ordering periods run to May 16, 2031; task orders may run five years beyond).")
HEADER_SCOPE = "EHRM IDIQ Oversight PMO"
LABEL_SCOPE = "Generated from VA EHRM IDIQ PWS (Mod P00008)"
GENERATED = "From the uploaded PWS by the MSS PMO Assistant (Phase 0 intake); analyst-reviewed draft"
FOLDER_HINT = "MSSInc/PMO Support/VA EHRM IDIQ Oversight Engagement/"

ROLES = [
    ("EE", "Engagement Executive (Founding Principal)", "MSS", "Accountable for MSS performance and the VA relationship; escalations; keeps MSS independent of the EHRM contractor."),
    ("SL", "PMO Service Lead", "MSS", "Single point of contact for the EHRM IO program manager; runs the monthly oversight cycle; approves every MSS output."),
    ("AN", "Oversight Analysts (deliverables, schedule, SLA, finance)", "MSS", "Track every contractor obligation; pre-review deliverables and monthly reports; verify SLA data; prepare CPARS input notes."),
    ("GS", "Governance Secretariat", "MSS", "Agendas, decision packages, minutes and action tracking for EHRM IO and joint governance forums."),
    ("WD", "Wave Deployment Analyst", "MSS", "Tracks site deployment events and Go-Live Readiness Assessments across waves."),
    ("AI", "AI Enablement Lead (part-time)", "MSS", "Runs the local PMO Assistant inside the VA boundary; audit log; accuracy."),
    ("SA", "Security / ATO Liaison", "MSS", "Supports the VA ISSO with authorization inputs for MSS tools."),
    ("QA", "QA Reviewer", "MSS", "Independent check of MSS outputs before release to VA."),
    ("ED", "EHRM IO Executive Director (sponsor)", "VA", "Sponsors the oversight PMO; signs the oversight charter."),
    ("PM", "VA EHRM Program Manager", "VA", "Directs MSS work; receives oversight reports; decides escalations."),
    ("CR", "Task Order COR", "VA", "Formally accepts or rejects contractor deliverables; contract surveillance per the QASP."),
    ("CO", "Contracting Officer", "VA", "Sole authority on scope, price, SLA credits, options and CPARS."),
    ("JG", "Joint governance (VA / DoD / FEHRM)", "VA / DoD", "Concurs on decisions affecting the shared MHS GENESIS / EHRM environment."),
    ("AO", "VA Authorizing Official / ISSO", "VA", "Security authorization decisions, including for MSS tools in the VA boundary."),
    ("SD", "VAMC site leadership", "VA", "Owns site readiness and go-live decisions at each facility."),
]
ROLE_NOTE = "The EHRM contractor (Oracle Health / Cerner) is the party being overseen and is not on this RACI; MSS works only for VA. Names to be added at kickoff."
RACI_KEY = "R = Responsible (does the work)  |  A = Accountable for MSS delivery  |  C = Consulted  |  I = Informed  |  D = Decides / approves (VA official)"

OBL = [
    # id, contractor obligation MSS tracks, PWS ref, format, due, MSS phase, MSS template, MSS owner
    ("V01", "Name one primary POC empowered to decide and resolve issues across all supporting entities", "5.1", "Named individual", "Each TO", 1, "VA_1.3_2_Evidence_Register.docx", "AN"),
    ("V02", "Project management functions and reporting (planning, schedule, site tracking, finance, quality, risk, CM, value, governance, security)", "5.1 a–q", "Reports", "Ongoing", 4, "VA_4.8_3_Vendor_Performance_and_SLA_Tracker.docx", "AN"),
    ("V03", "VIP program development and deployment status reporting", "5.1, 8.4", "VIP artifacts", "Per VIP", 4, "VA_4.8_3_Vendor_Performance_and_SLA_Tracker.docx", "AN"),
    ("V04", "Data Migration Plan (ingestion, conversion, validation, integration, continuity, syndication)", "5.1", "Plan", "Per TO", 2, "VA_N02_Data_Migration_Plan_Review_Checklist.docx", "AN"),
    ("V05", "Organize and facilitate a Joint VA / DoD / Cerner Data Governance Board", "5.1 e", "Board", "Per charter", 4, "VA_3.7_1_Board_Meeting_Agenda_and_Decision_Package.docx", "GS"),
    ("V06", "Implementation Plan and briefings (deployment, change management, training, sustainment)", "5.1", "Plan + brief", "Per TO", 2, "VA_2.6_10_SOW_PWS_Technical_Review_Checklist.docx", "AN"),
    ("V07", "Business process workflow diagrams, role definitions and Role Assignment Identification Document", "5.1 f, g", "Documents", "Per TO", 2, "VA_2.6_11_Deliverable_Acceptance_Checklist.docx", "AN"),
    ("V08", "Configuration Management Plan (for EHRM PMO review and comment)", "5.1", "Plan", "Per TO", 2, "VA_2.6_11_Deliverable_Acceptance_Checklist.docx", "AN"),
    ("V09", "Value and performance monitoring and reporting plan; site deployment success standards for VA approval", "5.1", "Plan", "Per TO; reported through PoP", 2, "VA_2.5_1_KPI_and_Performance_Framework.docx", "AN"),
    ("V10", "EHRM Enterprise Release Schedule — provide and update", "5.2.1.1 e", "Schedule", "Ongoing", 4, "VA_4.4_3_Dependency_Register.docx", "AN"),
    ("V11", "Site executive brief", "5.6", "Brief", "Each site", 4, "VA_N03_Wave_and_Site_Deployment_Readiness_Tracker.xlsx", "WD"),
    ("V12", "Site current-state review, including equipment and infrastructure checklist", "5.6", "Assessment", "Each site", 4, "VA_N03_Wave_and_Site_Deployment_Readiness_Tracker.xlsx", "WD"),
    ("V13", "Future-state review and future-state validation", "5.6", "Sessions", "Each site", 4, "VA_N03_Wave_and_Site_Deployment_Readiness_Tracker.xlsx", "WD"),
    ("V14", "Execute the Joint Master Test Plan; provide test artifacts", "5.6", "Test artifacts", "Each wave", 4, "VA_N03_Wave_and_Site_Deployment_Readiness_Tracker.xlsx", "WD"),
    ("V15", "Mock go-live", "5.6", "Event", "Each site", 4, "VA_N03_Wave_and_Site_Deployment_Readiness_Tracker.xlsx", "WD"),
    ("V16", "Go-Live Readiness Assessment (GLRA); resolve site risks and issues", "5.6", "Assessment", "Each site, before go-live", 4, "VA_3.9_1_Operational_Readiness_Checklist.docx", "WD"),
    ("V17", "User competency results and User Experience Satisfaction Survey summary", "5.6 k", "In Monthly Status Report", "Monthly", 4, "VA_N01_Monthly_Progress_Report_Review_Checklist.docx", "AN"),
    ("V18", "Incident Management Plan; incident Technical Reports to the EHRM PMO", "7.1", "Plan + reports", "Per plan", 4, "VA_4.4_1_Enterprise_Risk_and_Issue_Register.docx", "AN"),
    ("V19", "Monthly Progress Report per TO and basic-contract roll-up (18 content items, VA format)", "9.6.1.1", "Report", "By the 15th of each month", 4, "VA_N01_Monthly_Progress_Report_Review_Checklist.docx", "AN"),
    ("V20", "Monthly Status of GFE Report", "9.6.1.2", "Report", "By the 15th", 4, "VA_N01_Monthly_Progress_Report_Review_Checklist.docx", "AN"),
    ("V21", "Monthly Personnel Contractor Manpower Report (Excel, tab per TO)", "9.6.1.3", "Excel", "By the 15th", 4, "VA_N01_Monthly_Progress_Report_Review_Checklist.docx", "AN"),
    ("V22", "Small Business Participation Report (VA template)", "9.6.1.4", "Report", "Quarterly", 4, "VA_4.8_3_Vendor_Performance_and_SLA_Tracker.docx", "AN"),
    ("V23", "Prior written notice and transition plan before replacing a Major Subcontractor", "9.6.1.5", "Notice + plan", "As triggered", 4, "VA_4.5_1_Decision_Log_and_Action_Tracker.docx", "AN"),
    ("V24", "Monthly SLA / SLO report against Section H.8 (user interruptions p99/p90/p50, outage-free time, PD/IF incident-free time, availability, API responsiveness, tickets, HIE and IZ Gateway) with credits", "9.6.1.6", "Report", "By the 20th of each month", 4, "VA_N04_SLA_SLO_Independent_Verification_Worksheet.xlsx", "AN"),
    ("V25", "Deliverable resubmission within 7 business days of rejection (government review 14 business days)", "6.1", "Rule", "Each deliverable", 4, "VA_06_Obligations_Register_and_Traceability.xlsx", "AN"),
    ("V26", "Section 508 conformance of all deliverables and ICT", "8.9, 9.6", "Rule", "Each deliverable", 4, "VA_2.6_11_Deliverable_Acceptance_Checklist.docx", "QA"),
    ("V27", "Transition Plan for 90 days of outgoing support; bi-weekly level-of-effort status", "5.13", "Plan + status", "Before contract end (ordering ends May 16, 2031)", 5, "VA_N05_Transition_Plan_Review_Checklist.docx", "SL"),
    ("V28", "VA approval before any public release of EHRM information", "9.8", "Rule", "Each release", 4, "VA_4.5_1_Decision_Log_and_Action_Tracker.docx", "GS"),
]

FLAGS = [
    ("High", "This is the EHRM contractor's IDIQ PWS, not a PMO contract: specific work, deliverables and dates are set in individual task orders", "1.0, 4.0", "Obtain active TOs, QASPs and Section H.8 before baselining"),
    ("High", "Organizational conflict of interest: the PWS warns of FAR 9.5 conflicts; MSS cannot support VA oversight and the contractor at the same time", "5.0", "Written OCI plan; no work for Oracle Health / Cerner"),
    ("High", "Inherently governmental lines: accepting deliverables, SLA credits, options and CPARS stay with the COR and CO", "6.1, 9.6.1.6", "MSS prepares verification evidence only"),
    ("High", "SLA definitions and credits live in Section H.8, which is not in this PWS", "9.6.1.6", "Request Section H.8 and the basic QASP Appendix A KPIs"),
    ("High", "Joint governance with DoD must concur on shared-environment decisions", "3.0, 5.0", "Map decisions needing joint concurrence"),
    ("Medium", "Base ordering period reads 'May 17, 2008' — likely a typo for 2018", "4.2", "Confirm with CO"),
    ("Medium", "Ordering-period text keeps struck numbers ('ten (10) thirteen (13) years', 'three (3) six (6), one (1)-year')", "4.2", "Confirm the conformed text"),
    ("Medium", "PWS names 'Cerner' throughout; VA may use other sources", "1.0", "Treat as the current EHRM contractor of record"),
    ("Medium", "Monthly Progress Report format is VA-provided; item 17 is blank", "9.6.1.1", "Get the current VA format"),
    ("Medium", "VA PAL / VIP artifacts apply to custom interface work", "3.0, 8.4", "Use VA PAL templates where required"),
    ("Low", "Some referenced standards are dated (e.g., Windows 7 / Office 2010 compatibility, FIPS 140-2)", "3.0, 9.1", "Note for CO; no MSS action"),
]
QUESTIONS = [
    "Which task orders are active, with their periods, QASPs and deliverable schedules?",
    "Can MSS receive Section H.8 (SLAs, SLOs, metrics, credits) and the basic QASP Appendix A?",
    "Who are the EHRM IO program manager, TO CORs and CO for each TO?",
    "Which waves and sites are planned for the engagement period?",
    "Which joint governance forums must MSS support, and in what role?",
    "Which VA systems may MSS read (deliverable repository, SLA data, ticketing, schedules)?",
    "May the PMO Assistant and an approved open-weight model run inside the VA boundary, and under which ATO?",
    "What OCI mitigation plan does the CO require from MSS?",
]

DEPENDENCIES = [
    ("DP01", "All oversight work", "VA onboarding, PIV and system access for MSS staff", "Access", "2027-01-15", "Blocks start", "VA PM"),
    ("DP02", "Obligations baseline", "Active TOs, QASPs and Section H.8 from the CO", "Data", "2027-01-22", "Baseline incomplete", "CO"),
    ("DP03", "SLA verification", "Read access to SLA source data and ticket system", "Data", "2027-03-31", "Verification limited to contractor report", "VA PM"),
    ("DP04", "Local AI", "VA ATO decision for the PMO Assistant", "Security", "2027-05-28", "Manual mode", "VA AO"),
    ("DP05", "Wave tracking", "Wave schedule and site list from EHRM IO", "Data", "2027-02-12", "Site tracker empty", "VA PM"),
]
RISKS = [
    ("R01", "If Section H.8 and the QASP are not provided, then SLA and KPI verification cannot be independent.", "Oversight", 3, 5, "Request at kickoff; escalate to CO", "VA PM / MSS SL", "2027-01-22"),
    ("R02", "If MSS has any business tie to the EHRM contractor, then an OCI could disqualify MSS.", "Compliance", 2, 5, "OCI plan and annual certification", "MSS EE", "2027-01-15"),
    ("R03", "If deliverable review clocks (14 business days) are missed, then late reviews must be escalated to the CO and acceptance may default in practice.", "Schedule", 3, 4, "Daily clock tracking in the register", "MSS AN", "2027-03-12"),
    ("R04", "If monthly reports arrive late or incomplete, then the VA PM lacks a basis for decisions.", "Performance", 3, 3, "Review checklist; deficiencies to COR within 3 business days", "MSS AN", "Monthly"),
    ("R05", "If site readiness gaps found in GLRA are not closed, then a go-live proceeds with known patient-safety risks.", "Deployment", 3, 5, "Independent GLRA review and go / no-go package", "MSS WD", "Each site"),
    ("R06", "If joint governance decisions are slow, then VA-only changes wait on DoD concurrence.", "Governance", 3, 3, "Track joint decisions separately", "MSS GS", "Monthly"),
]

# ------------------------------------------------------------------ roadmap (first 18 months shown)
def w(y, m, d):
    return D(y, m, d)
RM_XMIN, RM_XMAX = D(2026, 12, 14), D(2028, 6, 26)
ROWS = [
    ("Phase 1  Assess and baseline", w(2027, 1, 4), w(2027, 2, 12), "phase"),
    ("Onboarding, access, TO / QASP / H.8 collection", w(2027, 1, 4), w(2027, 1, 29), "work"),
    ("Obligations baseline and oversight maturity", w(2027, 1, 18), w(2027, 2, 12), "work"),
    ("Phase 2  Charter and design", w(2027, 2, 15), w(2027, 3, 12), "phase"),
    ("Oversight charter, RACI, acceptance procedure", w(2027, 2, 15), w(2027, 3, 5), "work"),
    ("SLA verification method, readiness criteria", w(2027, 2, 22), w(2027, 3, 12), "work"),
    ("Phase 3  Stand up", w(2027, 3, 15), w(2027, 5, 28), "phase"),
    ("Trackers, dashboards, templates", w(2027, 3, 15), w(2027, 4, 30), "work"),
    ("Local AI in the VA boundary (ATO)", w(2027, 3, 22), w(2027, 5, 28), "work"),
    ("Phase 4  Monthly oversight cycle", w(2027, 3, 15), w(2028, 6, 26), "phase"),
    ("Monthly report review (15th) and SLA check (20th)", w(2027, 3, 15), w(2028, 6, 26), "work"),
    ("Wave and site readiness oversight (GLRA)", w(2027, 4, 5), w(2028, 6, 26), "work"),
    ("Phase 5  Annual review and option support", w(2028, 2, 1), w(2028, 5, 16), "phase"),
    ("Value report; option 6 decision support", w(2028, 2, 1), w(2028, 5, 16), "work"),
]
MILESTONES = [("Kickoff", w(2027, 1, 6), 1, False), ("G1", w(2027, 2, 12), 0, False), ("G2", w(2027, 3, 12), 3, False), ("G3", w(2027, 5, 28), 6, False),
              ("First SLA check", w(2027, 4, 20), 10, False), ("OP5 starts", w(2027, 5, 17), 9, True), ("G5 · OP6", w(2028, 5, 16), 12, True)]
BLACKOUTS = []
RM_TITLE = "VA EHRM IDIQ oversight PMO — first 18 months"
RM_SUB = "Red = dates fixed by the contract (option periods). Phase 4 and 5 then repeat through the ordering period ending May 16, 2031."
MILESTONE_TABLE = [
    ("M01", "Kickoff with EHRM IO, CO and CORs; OCI plan accepted", "2027-01-06", "OCI plan", "VA PM / CO", "5.0"),
    ("M02", "G1 — Obligations baseline and oversight findings accepted", "2027-02-12", "Register, findings", "EHRM IO Exec. Director", "5.1, 6, 9.6"),
    ("M03", "G2 — Oversight charter signed", "2027-03-12", "Charter, RACI, procedures", "EHRM IO Exec. Director", "—"),
    ("M04", "First independent SLA / SLO verification", "2027-04-20", "Verification worksheet", "CO / VA PM", "9.6.1.6"),
    ("M05", "Option Ordering Period 5 begins", "2027-05-17", "—", "CO", "4.2"),
    ("M06", "G3 — Oversight tools ready (local AI under VA ATO)", "2027-05-28", "Readiness record", "VA AO", "7.1"),
    ("M07", "Monthly: report review by the 15th + 3 business days; SLA check by the 20th + 3 business days", "Monthly", "Review checklists", "VA PM / COR", "9.6"),
    ("M08", "G5 — Annual value report; Option Ordering Period 6 decision support", "2028-05-16", "Value report", "CO and sponsor", "4.2"),
    ("M09", "Contract ordering period ends (Option 8)", "2031-05-16", "Transition plan review (90 days)", "CO", "4.2, 5.13"),
]
RM_RULES = [
    ("Fixed by the contract: ", "option ordering periods 5–8 begin May 17, 2027, 2028, 2029 and 2030; ordering ends May 16, 2031; task orders may run five more years."),
    ("Monthly clock: ", "contractor reports due by the 15th; SLA / SLO report by the 20th; MSS review packages three business days after each."),
    ("Deliverable clock: ", "VA reviews within 14 business days; contractor resubmits within 7; re-review within 7 (PWS 6.1). MSS tracks every clock."),
    ("Site events: ", "dates come from the EHRM IO wave schedule once received."),
]

# ------------------------------------------------------------------ SDLC = the contractor's wave deployment lifecycle that MSS oversees
SDLC_TITLE = "EHRM site deployment lifecycle that the oversight PMO tracks"
SDLC_SUB = "From PWS 5.6: each wave and site moves through these events; MSS checks evidence at each gate for VA"
SDLC_STAGES = [
    ("Executive brief", "Goals, team", "Value objectives", None, "Wave start"),
    ("Current state", "Site assessment", "Infra checklist", "Assessed", "Site prep"),
    ("Future state", "Workflow review", "Validation (FSV)", "Workflows", "Design"),
    ("Build & test", "Local build", "Joint Master Test", None, "Build"),
    ("Train", "End users", "Competency tests", "Trained", "Readiness"),
    ("Mock go-live", "Simulated flow", "Super users", None, "Readiness"),
    ("GLRA", "Readiness review", "Risks closed", "Go / no-go", "Go-live"),
    ("Go-live & support", "Post-deployment", "To sustainment", "Sustain", "Sustainment"),
]
SDLC_LOOP = "Repeat for every site in each wave; lessons feed the next wave"
SDLC_NOTE = "Gold diamonds are checkpoints where MSS gives VA an evidence check; VA site leadership and EHRM IO decide go-live."
SDLC_PURPOSE = "The contractor's deployment lifecycle from PWS 5.6, with the checkpoints where the oversight PMO verifies evidence for VA decision-makers."
SDLC_METHOD = [
    ("Contractor runs the lifecycle: ", "Oracle Health (Cerner) performs each event under its task orders."),
    ("MSS verifies, VA decides: ", "MSS checks each event's evidence against the PWS and TO; VA site leadership and EHRM IO decide."),
    ("Wave by wave: ", "findings from each site feed the next site's checklist."),
    ("Joint governance: ", "shared-environment changes need VA / DoD concurrence."),
]
SDLC_TABLE = [
    ("1 Executive brief", "Align site leadership", "Goals, methodology, governance, team introductions", "Site in wave", "Brief held; value objectives started", "V11", "4"),
    ("2 Current state", "Know the site", "Operations, service lines, site risks, process change level, equipment / infrastructure checklist, stakeholders, local governance", "Brief held", "Assessment and checklist complete", "V12", "4"),
    ("3 Future state", "Agree workflows", "Standard workflows, cross-department flows, gap mitigation; future-state validation hands-on", "Current state done", "Workflows validated", "V13", "4"),
    ("4 Build & test", "Prove the local build", "Local configuration; Joint Master Test Plan tests and artifacts", "FSV done", "Test results accepted", "V14", "4"),
    ("5 Train", "Ready the users", "Training, competency tests, satisfaction surveys", "Build ready", "Competency pass rates reported", "V17", "4"),
    ("6 Mock go-live", "Rehearse patient flow", "Facility-led simulation with super users", "Training underway", "Issues logged and closed", "V15", "4"),
    ("7 GLRA", "Confirm readiness", "Review and mitigate site risks and issues before go-live", "Mock done", "Go / no-go decided by VA", "V16", "4"),
    ("8 Go-live & support", "Stabilize", "Go-live, post-deployment support, transition to sustainment", "Go", "Sustainment handover", "V16", "4"),
]
ENV_HEADING = "What MSS checks at each checkpoint"
ENVIRONMENTS = [
    ("1", "Assessed", "Current-state assessment and infrastructure checklist delivered", "Each site", "Completeness vs. PWS 5.6 a–i"),
    ("2", "Workflows", "Future-state review and validation evidence", "Each site", "Gaps and mitigations logged"),
    ("3", "Trained", "Competency and satisfaction results in the monthly report", "Each site", "Pass rates vs. agreed standards"),
    ("4", "Go / no-go", "GLRA findings closed or accepted by VA", "Each site", "Open risk list; go / no-go package"),
    ("5", "Sustain", "Post-go-live issues and handover", "Each site", "Ticket trends; SLA data"),
]
SDLC_CONTROLS = ["Every checkpoint result goes to VA as evidence; VA decides.", "Joint governance concurrence tracked for shared-environment items.",
                 "Section 508 checked on every deliverable.", "Local AI only inside the VA boundary; analyst sign-off on every AI-drafted item."]

LC_TITLE = "Lifecycle management — VA EHRM IDIQ oversight PMO"
LC_SUB = "Generated from the uploaded PWS: intake, five gated phases, monthly oversight cycle, human review on every AI output"
LC_INTAKE = ["Upload PWS", "Extract 28 obligations", "Oversight plan"]
LC_PHASES = [("1  Assess", "Jan–Feb 2027", "Obligations baseline,", "TOs, QASP, H.8"), ("2  Charter", "Feb–Mar 2027", "Oversight charter,", "RACI, procedures"),
             ("3  Stand up", "Mar–May 2027", "Trackers, dashboards,", "local AI (ATO)"), ("4  Oversee", "Monthly", "Reports, SLAs,", "deliverables, waves"),
             ("5  Improve", "Yearly / options", "Value report,", "option support")]
LC_GATES = [("G1 Baseline", "EHRM IO Exec. Director"), ("G2 Charter", "EHRM IO Exec. Director"), ("G3 Ready", "VA Authorizing Official"),
            ("G4 Decisions", "COR / CO / PM"), ("G5 Option", "CO and sponsor")]
LC_CADENCE = "Throughout: report review by the 15th + 3 days  ·  SLA check by the 20th + 3 days  ·  14-day deliverable clocks  ·  joint governance packages"
HITL = [("Ingest", "VA-approved sources only"), ("AI draft", "local model cites sources"), ("Analyst verifies", "named MSS analyst signs"),
        ("VA decides", "COR, CO or PM decides"), ("Log and learn", "audit trail kept locally")]
LC_FOOTER = "MSS works only for VA. Acceptance, SLA credits, options and CPARS are VA decisions (inherently governmental)."
GATE_TABLE = [
    ("G1", "Baseline accepted", "EHRM IO Executive Director", "Obligations register from PWS and TOs; oversight findings; data access confirmed"),
    ("G2", "Oversight charter signed", "EHRM IO Executive Director", "Charter, RACI, deliverable acceptance procedure, SLA verification method, readiness criteria"),
    ("G3", "Ready to operate", "VA Authorizing Official", "Trackers and dashboards live; local AI authorized or manual mode; first cycle run"),
    ("G4", "Monthly decisions", "COR / CO / VA PM", "Report reviews, SLA verification, deliverable recommendations, site go / no-go packages"),
    ("G5", "Option decision support", "CO and sponsor", "Annual value report; lessons learned; option-year recommendation"),
]
CADENCE_TABLE = [
    ("Monthly Progress Report review", "Monthly (15th + 3 BD)", "Oversight Analysts", "VA PM, COR", "VA_N01"),
    ("SLA / SLO independent verification", "Monthly (20th + 3 BD)", "Oversight Analysts", "CO, VA PM", "VA_N04"),
    ("Deliverable review support", "Each deliverable (14 BD clock)", "Oversight Analysts", "COR", "VA_2.6_11"),
    ("Wave and site readiness status", "Bi-weekly", "Wave Deployment Analyst", "VA PM, site leadership", "VA_N03"),
    ("Oversight status to VA PM", "Weekly", "PMO Service Lead", "VA PM", "VA_1.1_4"),
    ("Joint governance packages", "Per forum", "Governance Secretariat", "Joint governance", "VA_3.7_1"),
]

PHASES = [
 dict(num=1, name="Assess and baseline", folder="Phase 1 - Assess and Baseline", window="January 4 – February 12, 2027 (6 weeks, assumed)",
  purpose="Build the full picture of what the EHRM contractor owes VA, how VA oversees it today, and where oversight is weak.",
  entry=["MSS task order awarded", "OCI plan accepted by the CO", "VA PM named"],
  steps=[("1.1", "Mobilize and agree boundaries", "Wk 1–2", "Onboard (PIV, access, VA training); kickoff with EHRM IO, CO and CORs; record the OCI plan and AI boundary.", "Drafts minutes", "SL approves; CO accepts OCI plan", "VA_0.9_2, VA_1.1_2"),
         ("1.2", "Collect the contract set", "Wk 1–3", "Collect active TOs, QASPs, Section H.8, wave schedule, governance charters and the last 6 monthly reports.", "Indexes documents into the evidence register", "Analyst verifies", "VA_1.3_1, VA_1.3_2"),
         ("1.3", "Build the obligations register", "Wk 2–4", "Load the 28 PWS obligations, then add each TO's deliverables with dates, review clocks and acceptance criteria.", "Extracts obligations with source quotes", "Analyst checks every row", "VA_06_Obligations_Register"),
         ("1.4", "Interview the oversight team", "Wk 2–4", "Interview EHRM IO, CORs, CO, finance and site leads on how acceptance, SLAs and readiness are handled today.", "Groups themes", "SL confirms", "VA_1.4_1, VA_1.4_2"),
         ("1.5", "Assess oversight maturity", "Wk 4–5", "Score acceptance timeliness, SLA verification, report review, risk tracking and wave readiness oversight; list gaps.", "Pre-scores against rubric", "SL validates", "VA_1.6_1, VA_1.6_2"),
         ("1.6", "Gate G1", "Wk 6", "Present the baseline and findings; Executive Director accepts.", "—", "EHRM IO Exec. Director decides", "VA_1.9_2")],
  exit=["Obligations register baselined", "Findings accepted"], gate=("G1", "Baseline accepted", "EHRM IO Executive Director"),
  raci=[("Mobilize, OCI plan, AI boundary", "SL:R EE:A AI:C PM:C CO:D AO:C"), ("Contract set collection", "AN:R SL:A CO:C CR:C"), ("Obligations register", "AN:R SL:A QA:C PM:I CR:C"),
        ("Interviews and maturity", "SL:R AN:C PM:C CR:C"), ("G1 baseline", "SL:R EE:A QA:C ED:D PM:C")]),
 dict(num=2, name="Charter and design", folder="Phase 2 - Charter and Design", window="February 15 – March 12, 2027 (4 weeks)",
  purpose="Set how oversight works: who decides, how deliverables and SLAs are checked, and what readiness means for each site.",
  entry=["G1 passed"],
  steps=[("2.1", "Oversight charter and RACI", "Wk 1–2", "Define MSS scope, VA decision rights and the inherently governmental boundary.", "Drafts charter", "Exec. Director signs", "VA_2.4_1"),
         ("2.2", "Deliverable acceptance procedure", "Wk 1–3", "Set the 14 / 7 / 7 business-day clock, checklist and escalation to the CO.", "Drafts procedure from PWS 6.1", "COR agrees", "VA_2.6_11, VA_2.6_9"),
         ("2.3", "SLA verification method", "Wk 2–3", "Define how each H.8 measure is independently checked and which data VA can read.", "Maps H.8 measures to data sources", "CO agrees", "VA_N04"),
         ("2.4", "KPI and value framework", "Wk 2–4", "Align contractor value metrics (5.1) with VA's own KPIs and reporting calendar.", "Drafts KPI definitions", "VA PM agrees", "VA_2.5_1"),
         ("2.5", "Site readiness criteria", "Wk 3–4", "Set the evidence VA needs at each deployment checkpoint and for go / no-go.", "Drafts criteria from PWS 5.6", "VA PM agrees", "VA_2.3_3"),
         ("2.6", "Gate G2", "Wk 4", "Executive Director signs the oversight charter.", "—", "Exec. Director decides", "VA_2.9_1")],
  exit=["Charter signed", "Procedures agreed"], gate=("G2", "Oversight charter signed", "EHRM IO Executive Director"),
  raci=[("Charter and RACI", "SL:R EE:A ED:D PM:C CO:C"), ("Acceptance procedure", "AN:R SL:A CR:D CO:C"), ("SLA verification method", "AN:R SL:A CO:D PM:C"),
        ("KPI and readiness criteria", "AN:R WD:R SL:A PM:D SD:C"), ("G2", "SL:R EE:A ED:D")]),
 dict(num=3, name="Stand up", folder="Phase 3 - Stand Up", window="March 15 – May 28, 2027",
  purpose="Put the oversight tools in place inside the VA boundary and run the first monthly cycle.",
  entry=["G2 passed"],
  steps=[("3.1", "Trackers and dashboards", "Wk 1–7", "Load the register, wave and site tracker, SLA worksheet and executive dashboard (Power BI where VA approves).", "—", "AN verifies data", "VA_3.3_1, VA_N03"),
         ("3.2", "Local AI in the VA boundary", "Wk 2–11", "Install the PMO Assistant and an approved open-weight model on VA infrastructure; seek authorization; else run manual mode.", "—", "VA AO decides", "VA_3.4_1, VA_3.4_4, VA_3.5_1"),
         ("3.3", "Train the COR team", "Wk 5–8", "Train CORs on the checklists, clocks and dashboard.", "Drafts quick reference", "VA PM accepts", "VA_3.6_1, VA_3.6_3"),
         ("3.4", "First monthly cycle", "Wk 5–9", "Review the monthly report and SLA report; run first deliverable checks.", "Drafts review findings", "SL releases", "VA_N01, VA_N04"),
         ("3.5", "Gate G3", "Wk 11", "Readiness review; AO decision on tools.", "—", "VA AO decides", "VA_3.9_2")],
  exit=["Tools live", "First cycle complete"], gate=("G3", "Ready to operate", "VA Authorizing Official"),
  raci=[("Trackers and dashboards", "AN:R SL:A PM:C"), ("Local AI and authorization", "AI:R SA:R SL:A AO:D"), ("COR training", "SL:R AN:C CR:C PM:D"),
        ("First cycle", "AN:R SL:A QA:C PM:I"), ("G3", "SL:R EE:A AO:D")]),
 dict(num=4, name="Monthly oversight cycle", folder="Phase 4 - Monthly Oversight", window="Monthly from March 2027 through the ordering period",
  purpose="Every month: check what the contractor reported and delivered against the contract, and give VA decision-ready evidence.",
  entry=["G3 passed (first cycle may start earlier)"],
  steps=[("4.1", "Review the Monthly Progress Report", "15th + 3 BD", "Check all 18 required items, GFE and manpower reports; send deficiencies to the COR.", "Pre-checks completeness and cross-checks schedule", "Analyst signs; COR decides", "VA_N01"),
         ("4.2", "Verify SLA / SLO performance", "20th + 3 BD", "Check each H.8 measure against VA-readable data; compute expected credits for the CO.", "Recalculates measures (code); explains variances", "Analyst signs; CO decides credits", "VA_N04, VA_4.8_3"),
         ("4.3", "Run deliverable clocks", "Daily", "Track every submission against the 14 / 7 / 7 clock; pre-review against acceptance criteria and Section 508.", "Checks deliverable against criteria", "COR accepts or rejects", "VA_2.6_11, register"),
         ("4.4", "Oversee wave and site readiness", "Bi-weekly", "Track site events; review GLRA findings; build go / no-go evidence packages.", "Summarizes open site risks", "Site leadership and VA PM decide", "VA_N03, VA_3.9_1"),
         ("4.5", "Risks, issues, decisions", "Weekly", "Maintain registers; escalate; track joint governance concurrence.", "Flags recurring issues", "VA PM decides", "VA_4.4_1, VA_4.4_3, VA_4.5_1"),
         ("4.6", "Governance packages", "Per forum", "Prepare agendas, decision packages and minutes.", "Drafts packages", "Forum decides", "VA_3.7_1, VA_3.7_2"),
         ("4.7", "Contractor performance record", "Per CPARS period", "Assemble evidence for CPARS from the month-by-month record.", "Drafts input notes", "COR / CO finalize", "VA_4.8_4"),
         ("4.8", "Monthly oversight report", "Monthly", "One page for the VA PM: performance, SLAs, clocks, sites, decisions needed.", "Drafts narrative", "SL releases", "VA_3.8_1, VA_4.9_5")],
  exit=["Each cycle delivered on time"], gate=("G4", "Monthly decisions", "COR / CO / VA PM"),
  raci=[("Monthly report review", "AN:R SL:A QA:C CR:D PM:I"), ("SLA / SLO verification", "AN:R SL:A QA:C CO:D PM:I"), ("Deliverable clocks and pre-review", "AN:R SL:A CR:D"),
        ("Wave and site readiness", "WD:R SL:A SD:D PM:C JG:I"), ("Risks and decisions", "AN:R SL:A PM:D"), ("Governance packages", "GS:R SL:A JG:D PM:C"),
        ("CPARS evidence", "AN:R SL:A CR:C CO:D")]),
 dict(num=5, name="Improve and transition", folder="Phase 5 - Improve and Transition", window="Yearly before each option date (May 17); contract end May 16, 2031",
  purpose="Show the value of oversight, support option decisions, and prepare the 90-day contractor transition at contract end.",
  entry=["A year of operation, or option / transition notice"],
  steps=[("5.1", "Annual value report", "Feb–Mar", "Report acceptance timeliness, SLA findings, credits identified, site outcomes and hours saved.", "Summarizes metrics", "Analyst validates", "VA_5.2_1"),
         ("5.2", "Lessons learned", "Mar–Apr", "Capture lessons by wave and by process.", "Groups themes", "SL approves", "VA_5.4_2"),
         ("5.3", "Option support", "Apr–May", "Brief the CO and sponsor on contractor performance ahead of the option date.", "—", "CO decides", "VA_5.8_1, VA_5.8_2"),
         ("5.4", "Contractor transition oversight", "Before contract end", "Review the contractor's 90-day Transition Plan against PWS 5.13 a–g; track bi-weekly LOE status.", "Pre-checks the plan", "VA PM approves", "VA_N05"),
         ("5.5", "MSS transition and closeout", "End of MSS order", "Hand over trackers, data and the AI audit log; close out.", "—", "COR accepts", "VA_5.9_1, VA_5.9_2, VA_5.9_4")],
  exit=["Option decision supported", "Transition plan reviewed when due"], gate=("G5", "Option decision support", "CO and sponsor"),
  raci=[("Annual value report", "AN:R SL:A EE:C ED:I PM:C"), ("Option support", "EE:R SL:C CO:D ED:C"), ("Contractor transition plan review", "AN:R SL:A PM:D CO:C"),
        ("MSS closeout", "SL:R EE:A CR:D")]),
]

COPIES = {
 1: ["0.9_2_Kickoff_Meeting_Agenda_and_Minutes.docx", "1.1_1_Communication_Plan_and_Meeting_Calendar.docx", "1.1_2_AI_Use_Boundary_Record.docx", "1.1_4_Weekly_Status_Report.docx",
     "1.3_1_Data_Call_Request_and_Tracker.docx", "1.3_2_Evidence_Register.docx", "1.4_1_Interview_Guide.docx", "1.4_2_Interview_Notes.docx",
     "1.6_1_Maturity_Scorecard.docx", "1.6_2_Gap_Analysis_and_Quick_Wins.docx", "1.9_2_G1_Acceptance_Record.docx"],
 2: ["2.3_3_Stage_Gate_Framework_and_Gate_Checklist.docx", "2.4_1_PMO_RACI_and_Decision_Rights_Matrix.docx", "2.5_1_KPI_and_Performance_Framework.docx",
     "2.6_9_Issue_Escalation_and_Change_Request_Procedure.docx", "2.6_10_SOW_PWS_Technical_Review_Checklist.docx", "2.6_11_Deliverable_Acceptance_Checklist.docx", "2.9_1_G2_Approval_Record.docx"],
 3: ["3.3_1_Tool_Configuration_and_Data_Integration_Plan.docx", "3.4_1_AI_Solution_Design_and_Deployment_Plan.docx", "3.4_4_AI_Review_Procedure_and_Audit_Log.docx",
     "3.5_1_Security_Authorization_Support_Tracker.docx", "3.6_1_Training_Plan_and_Curriculum.docx", "3.6_3_Quick_Reference_Guide.docx", "3.9_2_G3_Readiness_Approval_Record.docx"],
 4: ["3.7_1_Board_Meeting_Agenda_and_Decision_Package.docx", "3.7_2_Board_Minutes_and_Decision_Memo.docx", "3.8_1_Monthly_Program_Review_Package.docx",
     "3.9_1_Operational_Readiness_Checklist.docx", "4.4_1_Enterprise_Risk_and_Issue_Register.docx", "4.4_3_Dependency_Register.docx", "4.5_1_Decision_Log_and_Action_Tracker.docx",
     "4.8_3_Vendor_Performance_and_SLA_Tracker.docx", "4.8_4_CPARS_Input_Notes.docx", "4.9_2_AI_Monitoring_Report.docx", "4.9_5_MSS_Monthly_Contract_Status_Report.docx"],
 5: ["5.2_1_Benefits_Realization_Report.docx", "5.4_2_Lessons_Learned_Register.docx", "5.8_1_Renewal_Option_Year_Briefing.docx", "5.8_2_G5_Decision_Record.docx",
     "5.9_1_Transition_Out_Plan.docx", "5.9_2_Knowledge_Transfer_Checklist.docx", "5.9_4_Engagement_Closeout_Report.docx"],
}

ACCEPT_DEFAULT = "Per TO and QASP; COR accepts within 14 business days (PWS 6.1); Section 508 conformant"
REG_NOTE = "Contractor obligations extracted from the VA EHRM IDIQ PWS (Mod P00008), each traced to its paragraph. Add each active task order's deliverables below these rows."
SLA_NOTE = "Two parts: (1) contractor SLA / SLO measures from PWS 9.6.1.6 that MSS verifies — targets and credits are in Section H.8 (not in the PWS); (2) MSS's own proposed service levels to VA."
SLA_MONTHS = [f"{m} {y}" for y, ms in ((2027, ["Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]), (2028, ["Jan", "Feb", "Mar", "Apr", "May"])) for m in ms]
SLAS = [
    ("C-01", "Contractor SLA (verify)", "User interruptions — p99, p90 and p50", "Per Section H.8", "Recompute from VA-readable telemetry; compare to contractor report", "Monthly (20th)", "VA_N04", "Oversight Analyst", "CO", "Discrepancy memo to CO", "9.6.1.6 A", "Verify"),
    ("C-02", "Contractor SLA (verify)", "Outage-free time", "Per Section H.8", "Compare outage log to report", "Monthly (20th)", "VA_N04", "Oversight Analyst", "CO", "Discrepancy memo to CO", "9.6.1.6 B", "Verify"),
    ("C-03", "Contractor SLA (verify)", "PD/IF incident-free time", "Per Section H.8", "Compare incident records to report", "Monthly (20th)", "VA_N04", "Oversight Analyst", "CO", "Discrepancy memo to CO", "9.6.1.6 C", "Verify"),
    ("C-04", "Contractor SLA (verify)", "System availability", "Per Section H.8", "Recompute from monitoring data", "Monthly (20th)", "VA_N04", "Oversight Analyst", "CO", "Discrepancy memo to CO", "9.6.1.6 D", "Verify"),
    ("C-05", "Contractor SLA (verify)", "Responsiveness of API calls", "Per Section H.8", "Sample API response data", "Monthly (20th)", "VA_N04", "Oversight Analyst", "CO", "Discrepancy memo to CO", "9.6.1.6 E", "Verify"),
    ("C-06", "Contractor SLA (verify)", "Critical, high, moderate and minor tickets", "Per Section H.8", "Reconcile ticket system counts and times", "Monthly (20th)", "VA_N04", "Oversight Analyst", "CO", "Discrepancy memo to CO", "9.6.1.6 F", "Verify"),
    ("C-07", "Contractor SLA (verify)", "Joint HIE and IZ Gateway", "Per Section H.8", "Compare gateway metrics to report", "Monthly (20th)", "VA_N04", "Oversight Analyst", "CO", "Discrepancy memo to CO", "9.6.1.6 G", "Verify"),
    ("C-08", "Contractor reporting (verify)", "Monthly Progress, GFE and Manpower reports delivered complete", "By the 15th", "Receipt date; 18-item completeness check", "Monthly", "VA_N01", "Oversight Analyst", "COR", "Deficiency notice via COR", "9.6.1.1–3", "Verify"),
    ("C-09", "Contractor deliverables (verify)", "Rejected deliverables resubmitted on time", "Within 7 business days of rejection", "Register clock", "Each deliverable", "Register", "Oversight Analyst", "COR", "Escalate to CO", "6.1", "Verify"),
    ("M-01", "MSS to VA", "Monthly Progress Report review package delivered", "Within 3 business days of receipt; 100%", "Send date", "Monthly", "VA_N01", "PMO Service Lead", "VA PM", "Same-week catch-up; EE informed", "—", "Proposed"),
    ("M-02", "MSS to VA", "SLA / SLO verification worksheet delivered", "Within 3 business days of the 20th; 100%", "Send date", "Monthly", "VA_N04", "PMO Service Lead", "CO / VA PM", "Same-week catch-up", "—", "Proposed"),
    ("M-03", "MSS to VA", "Deliverable pre-review findings to the COR", "By day 10 of the 14-business-day clock; ≥ 95%", "Register clock", "Each deliverable", "VA_2.6_11", "Oversight Analyst", "COR", "Flag to COR on day 10", "6.1", "Proposed"),
    ("M-04", "MSS to VA", "Late government reviews flagged before the clock expires", "100% flagged by day 12", "Register clock", "Each deliverable", "Register", "Oversight Analyst", "COR / CO", "Escalation note to CO", "6.1", "Proposed"),
    ("M-05", "MSS to VA", "Site go / no-go evidence package", "≥ 5 business days before each go-live; 100%", "Package date vs. go-live", "Each site", "VA_N03, VA_3.9_1", "Wave Deployment Analyst", "Site leadership / VA PM", "Brief VA PM same day", "5.6", "Proposed"),
    ("M-06", "MSS to VA", "Risk register updated; new high risks reported", "Weekly; high risks within 1 business day", "Register dates", "Weekly", "VA_4.4_1", "Oversight Analyst", "VA PM", "Immediate update", "—", "Proposed"),
    ("M-07", "MSS to VA", "Governance minutes and actions distributed", "Within 1 business day; ≥ 95%", "Send date", "Per forum", "VA_3.7_2", "Governance Secretariat", "VA PM", "Catch up next day", "—", "Proposed"),
    ("M-08", "MSS to VA", "AI-assisted content reviewed and signed before release", "100%", "AI audit log", "Monthly", "VA_3.4_4", "AI Enablement Lead", "VA PM", "Withdraw and re-review", "—", "Proposed"),
    ("M-09", "MSS to VA", "No VA data outside the VA boundary; OCI kept", "100%; incidents in 1 hour", "Access and incident logs", "Continuous", "VA_1.1_2", "Engagement Executive", "VA ISSO / CO", "Stop work; incident process", "5.0, 7.0", "Proposed"),
]
SEVERITY = [
    ("Critical", "Patient-safety risk at a site, major outage, or security incident", "30 minutes", "Hourly", "MSS EE → VA PM and CO", "Go-live blocker found in GLRA"),
    ("High", "Contract deadline or SLA breach likely; site event at risk", "4 business hours", "Daily", "MSS SL → VA PM", "SLA report missing on the 20th"),
    ("Medium", "Report incomplete; review clock at risk", "1 business day", "Weekly", "MSS SL", "Monthly report missing items"),
    ("Low", "Minor formatting or naming issue", "2 business days", "Weekly", "Owner", "File naming convention"),
]
