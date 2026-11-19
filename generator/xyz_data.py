"""Content generated from the sample SOW 001SOW (05-17), National Technology and XYZ, LLC.
Dates follow the timeline written in the sample SOW (FY26 items by 9/25/2026, cutover no later than July 2027),
with a June 1, 2026 start assumed. Re-baseline for a real award."""
import datetime as dt
D = dt.date

CUSTOMER = "National Technology and XYZ, LLC (XYZ)"
SHORT = "XYZ"
SOW = "001SOW (05-17) — subcontract Statement of Work"
PROJECT = "XYZ Oracle EBS 12.2.15 and APEX 24.2 migration to OCI (FedRAMP Moderate, US Government regions)"
ASSUMPTION = ("Dates follow the sample SOW as written (FY26 items by 9/25/2026; production cutover no later than July 2027) "
              "with an assumed start of June 1, 2026. Blackout windows are assumed around quarter-end and year-end; confirm with XYZ.")

# ------------------------------------------------------------------ roles
ROLES = [
    # code, name, org, responsibilities
    ("EE", "Engagement Executive (Founding Principal)", "MSS", "Accountable for contract performance, quality and the XYZ relationship; escalation point; signs SLA reports."),
    ("SL", "PMO Service Lead", "MSS", "Day-to-day lead and single point of contact for the XYZ Project Manager; runs the weekly and monthly cadence; approves every MSS output before release."),
    ("TL", "Technical Lead — OCI / EBS (teaming partner or hire)", "MSS", "Meets the SOW experience requirement (two EBS migrations, two companies, last 5 years); leads assessments, architecture, Cloud Manager, test strategy and cutover runbook."),
    ("PC", "Program Control Analyst", "MSS", "Integrated master schedule, blackout calendar, build-out schedule, milestone tracking and variance reporting."),
    ("RC", "Risk and Compliance Analyst", "MSS", "Risk, issue, dependency and change logs; FedRAMP Moderate and security evidence tracking; SLA measurement."),
    ("TR", "Trainer / Methodology Coach", "MSS", "Training plan, sessions and records; knowledge-transfer packaging."),
    ("AI", "AI Enablement Lead (part-time)", "MSS", "Installs and runs the local PMO Assistant package on XYZ resources; keeps the AI audit log; monitors accuracy."),
    ("QA", "Quality Assurance Reviewer", "MSS", "Independent check of every deliverable before it goes to XYZ."),
    ("SP", "XYZ Executive Sponsor", "XYZ", "Owns the migration outcome; decides go / no-go for production cutover (G4)."),
    ("PM", "XYZ Project Manager", "XYZ", "Directs MSS work; provides access and coordination; reviews and accepts deliverables (G1, G3, G5)."),
    ("TA", "XYZ Technical Approver / Architecture lead", "XYZ", "Approves architecture, DR/HA, data validation and test strategy (G2)."),
    ("EO", "XYZ Engineering and Operations (DBA, apps, network)", "XYZ", "Supplies environment access and data; joins workshops; receives knowledge transfer."),
    ("SE", "XYZ Security / ISSO", "XYZ", "Approves security approach, Entra ID federation and the local AI install."),
    ("CB", "XYZ Change Board", "XYZ", "Approves all scope, cost and schedule changes (SOW Sec 7)."),
]
ROLE_NOTE = "XYZ role titles are assumed; the SOW does not name XYZ approvers (flag 10). Replace with names at kickoff."
RACI_KEY = "R = Responsible (does the work)  |  A = Accountable for MSS delivery  |  C = Consulted  |  I = Informed  |  D = Decides / approves (XYZ)"

# ------------------------------------------------------------------ obligations (from the extraction)
OBL = [
    # id, obligation, sow ref, format, due, phase, template file, owner
    ("D01", "Current EBS environment assessment", "3, 4, 6", "MS Word", "2026-07-17", 1, "XYZ_D01_EBS_Current_Environment_Assessment.docx", "TL"),
    ("D02", "APEX application assessment", "3, 6", "MS Word", "2026-07-17", 1, "XYZ_D02_APEX_Application_Assessment.docx", "TL"),
    ("D03", "Project plan with timeline and milestones (EBS, APEX, Cloud Manager and OCI services setup and training)", "3, 6, 7", "MS Word", "Draft 2026-08-14; final with FY27 planning", 2, "XYZ_2.6_3_Project_Management_Plan.docx", "SL"),
    ("D04", "OCI security, licensing and tooling recommendations", "3, 6, 9", "XYZ template", "2026-09-18", 2, "XYZ_D04_OCI_Security_Licensing_Tooling_Recommendations.docx", "TL"),
    ("D05", "Disaster recovery and high availability recommendations", "3, 8, 11", "XYZ template", "2026-09-18", 2, "XYZ_D05_DR_and_HA_Design_Note.docx", "TL"),
    ("D06", "Target OCI architecture documentation (network topology, connectivity, tenancy, DR, warehouse data transfer) with diagrams and narrative", "3, 6, 8, 21", "XYZ template", "2026-09-18", 2, "XYZ_D06_Target_OCI_Architecture_Document.docx", "TL"),
    ("D07", "Data migration validation and integrity checks (scope to be confirmed)", "6", "TBD", "Approach 2026-09-18 if confirmed", 2, "XYZ_D07_Data_Migration_Validation_Approach.docx", "TL"),
    ("D08", "Configure Oracle Cloud Manager for EBS", "3, 6", "Working configuration + record", "2026-12-18", 3, "XYZ_D08_Oracle_Cloud_Manager_Configuration_Record.docx", "TL"),
    ("D09", "Detailed schedule aligned to XYZ fiscal year, blackout periods and security reviews", "7", "IMS", "2026-08-14", 2, "XYZ_2.6_4_Schedule_and_Cost_Baseline_Standards.docx", "PC"),
    ("D10", "Multi-environment build-out schedule and documentation", "7", "IMS + document", "2026-12-18", 4, "XYZ_2.6_4_Schedule_and_Cost_Baseline_Standards.docx (Phase 2) + IMS", "PC"),
    ("D11", "Testing strategy: functional, performance and load, failover and DR in Phoenix, security and compliance", "7, 12", "XYZ template", "2027-02-26", 4, "XYZ_D11_Test_Strategy.docx", "TL"),
    ("D12", "Readiness reviews", "7", "Checklist + evidence", "Before each gate; final 2027-07-02", 4, "XYZ_3.9_1_Operational_Readiness_Checklist.docx", "SL"),
    ("D13", "Cutover runbook, rollback scenarios and decision gates, mock cutover exercises", "7, 13", "Runbook", "Runbook 2027-04-30; mocks May–Jun 2027", 4, "XYZ_3.9_4_Cutover_Legacy_Retirement_and_Hypercare_Plan.docx", "TL"),
    ("D14", "Risk identification and mitigation strategies (technical, schedule, security)", "18", "Register", "Baseline 2026-07-24; weekly", 1, "XYZ_4.4_1_Enterprise_Risk_and_Issue_Register.docx", "RC"),
    ("D15", "Weekly status report (activity for the week; plan for the following week)", "6", "Report", "Every Friday from 2026-06-05", 4, "XYZ_1.1_4_Weekly_Status_Report.docx", "SL"),
    ("D16", "Monthly executive review meeting", "6", "Deck + minutes", "Monthly, from 2026-06-26", 4, "XYZ_3.8_1_Monthly_Program_Review_Package.docx", "SL"),
    ("D17", "Knowledge transfer to XYZ engineering and operations teams", "6, 19, 20", "Sessions + checklist", "2027-08-20", 5, "XYZ_5.9_2_Knowledge_Transfer_Checklist.docx", "TL"),
    ("D18", "Training (Cloud Manager, OCI services, other topics as required)", "3, 6, 20", "Sessions + records", "Cloud Manager 2026-12; others by 2027-08-20", 3, "XYZ_3.6_1_Training_Plan_and_Curriculum.docx", "TR"),
    ("D19", "Scope, cost and schedule changes through XYZ change management", "7", "XYZ process", "Each change", 4, "XYZ_4.4_2_Change_Log.docx", "SL"),
]

FLAGS = [
    ("High", "FY26 milestone date (9/25/2026) is past for a real award", "7", "Re-baseline dates with XYZ before pricing"),
    ("High", "DR strategy contradicts itself: Active-Active vs. Active-Passive", "5 vs. 6, 11", "Confirm one model"),
    ("High", "Open drafting question: data migration validation or integrity checks?", "6", "Get a yes / no and acceptance standard"),
    ("High", "Plan-only vs. execute: who builds environments, runs tests and cutover", "1, 12, 13, 17", "Confirm in writing"),
    ("High", "Mandatory experience: two EBS migrations, two companies, last 5 years", "A.i, 2", "Name a qualifying Technical Lead"),
    ("High", "All work on XYZ DaaS / XYZ resources only", "2, 14", "Install the local PMO Assistant package on XYZ resources"),
    ("Medium", "No period of performance, contract type or value", "—", "Ask at kickoff"),
    ("Medium", "Most deliverables have no due date or review period", "6, 7", "Agree the deliverable calendar"),
    ("Medium", "Acceptance criteria are generic", "19", "Agree per-deliverable criteria; 10-business-day review"),
    ("Medium", "XYZ approvers not named", "17", "Name sponsor, technical approver, change board"),
    ("Medium", "Fiscal calendar and blackout dates not provided", "7", "Request the calendar"),
    ("Medium", "Training is open-ended", "6, 20", "Agree a bounded curriculum"),
    ("Medium", "Deliverables must use XYZ-approved templates", "21", "Render MSS content into XYZ templates"),
    ("Low", "Topology TBD; 'AEPX' typo; requirement repeated", "2, 5, 10, 15", "Treat topology as an assessment output"),
]

QUESTIONS = [
    "Re-baselined dates for the FY26 items?",
    "DR model: Active-Active or Active-Passive?",
    "Is data migration validation in scope? Acceptance standard?",
    "Does MSS build environments, run tests and run cutover, or plan and document only?",
    "Period of performance, contract type and value?",
    "Names of the sponsor, technical approver and change board?",
    "Review period and acceptance criteria per deliverable?",
    "XYZ fiscal calendar and blackout dates?",
    "Which XYZ-approved document templates apply?",
    "Training audiences, number of sessions and hours?",
    "May MSS install the PMO Assistant package and an approved open-weight model on an XYZ VM or DaaS image?",
    "When will FastConnect be available?",
]

RISKS = [
    # id, statement, category, L, I, response, owner, due, status
    ("R01", "If the re-baselined FY26 dates are not agreed at kickoff, then design work starts late and squeezes the July 2027 cutover.", "Schedule", 4, 5, "Agree dates in week 1; track weekly", "XYZ PM / MSS SL", "2026-06-12"),
    ("R02", "If the DR model stays unresolved (Active-Active vs. Active-Passive), then architecture, cost and DR testing may be reworked.", "Technical", 4, 4, "Decision at kickoff; record in decision log", "XYZ TA", "2026-06-19"),
    ("R03", "If data validation scope is unconfirmed, then reconciliation work may be missing from the plan.", "Scope", 3, 4, "Confirm yes / no; add D07 if yes", "XYZ PM", "2026-06-19"),
    ("R04", "If FastConnect is not available before build-out, then the 10 TB database move and replication run over site-to-site VPN and take longer.", "Technical", 3, 4, "Plan transfer windows; test throughput early", "XYZ EO", "2026-10-30"),
    ("R05", "If the 10 TB database copy exceeds the cutover window, then cutover overruns or needs a second weekend.", "Technical", 3, 5, "Measure in mock cutovers; incremental sync", "MSS TL", "2027-05-21"),
    ("R06", "If five lifecycle environments are built in sequence without waves, then the build-out schedule slips.", "Schedule", 3, 3, "Wave plan with parallel non-prod builds", "MSS PC", "2026-12-18"),
    ("R07", "If quarter-end or year-end blackout windows overlap planned production changes, then cutover dates move.", "Schedule", 3, 4, "Load blackouts into the IMS; cutover after June quarter-end", "MSS PC", "2026-08-14"),
    ("R08", "If Entra ID SSO federation for internal and external entry points is not tested early, then users or suppliers cannot sign in after cutover.", "Security", 3, 5, "Prove SSO in the first non-prod environment", "XYZ SE", "2027-01-29"),
]

DEPENDENCIES = [
    ("DP01", "All MSS work", "XYZ DaaS accounts for all staff", "Access", "2026-06-05", "Blocks start", "XYZ PM"),
    ("DP02", "Assessments D01, D02", "Access to EBS / APEX environments and documentation", "Data", "2026-06-12", "Assessment slips", "XYZ EO"),
    ("DP03", "Workshops", "XYZ staff availability for workshops and reviews", "People", "2026-06-15", "Findings delayed", "XYZ PM"),
    ("DP04", "Build-out D10", "OCI tenancy and landing zone provisioned", "System", "2026-11-13", "Build waves slip", "XYZ / builder per flag 4"),
    ("DP05", "Data transfer", "FastConnect circuit (desired)", "Network", "2026-12-18", "Slower transfer over VPN", "XYZ EO"),
    ("DP06", "SSO testing", "Entra ID federation configured for OCI", "Security", "2027-01-15", "Testing blocked", "XYZ SE"),
]

# ------------------------------------------------------------------ roadmap
START = D(2026, 6, 1)
ROWS = [
    ("Phase 1  Assess", D(2026, 6, 1), D(2026, 7, 24), "phase"),
    ("Mobilize, kickoff, DaaS onboarding", D(2026, 6, 1), D(2026, 6, 12), "work"),
    ("EBS and APEX assessments (D01, D02)", D(2026, 6, 8), D(2026, 7, 17), "work"),
    ("Phase 2  Plan and design", D(2026, 7, 6), D(2026, 9, 25), "phase"),
    ("Project plan and IMS (D03, D09)", D(2026, 7, 6), D(2026, 8, 14), "work"),
    ("Architecture, security, licensing, DR (D04–D07)", D(2026, 7, 20), D(2026, 9, 18), "work"),
    ("Phase 3  Stand up", D(2026, 10, 5), D(2027, 1, 29), "phase"),
    ("Cloud Manager setup and training (D08, D18)", D(2026, 10, 12), D(2026, 12, 18), "work"),
    ("Landing zone and first non-prod environment", D(2026, 10, 12), D(2027, 1, 22), "work"),
    ("Phase 4  Control and cutover", D(2026, 10, 5), D(2027, 8, 13), "phase"),
    ("Environment build-out waves (D10)", D(2027, 1, 4), D(2027, 4, 16), "work"),
    ("Testing: functional, load, DR, security (D11)", D(2027, 3, 8), D(2027, 5, 28), "work"),
    ("Mock cutovers 1 and 2 (D13)", D(2027, 5, 10), D(2027, 6, 18), "work"),
    ("Production cutover and hypercare", D(2027, 7, 16), D(2027, 8, 13), "work"),
    ("Phase 5  Transition and close", D(2027, 6, 1), D(2027, 8, 27), "phase"),
    ("Knowledge transfer and training (D17, D18)", D(2027, 6, 1), D(2027, 8, 20), "work"),
]
MILESTONES = [
    ("Kickoff", D(2026, 6, 3), 1, False),
    ("G1", D(2026, 7, 24), 0, False),
    ("G2 · FY26 items", D(2026, 9, 25), 3, True),
    ("G3", D(2027, 1, 29), 6, False),
    ("Mock 1", D(2027, 5, 21), 12, False),
    ("Mock 2", D(2027, 6, 17), 12, False),
    ("G4 go/no-go", D(2027, 7, 9), 9, True),
    ("Cutover", D(2027, 7, 17), 13, True),
    ("G5", D(2027, 8, 27), 14, False),
]
BLACKOUTS = [(D(2026, 9, 21), D(2026, 10, 5)), (D(2026, 12, 21), D(2027, 1, 4)), (D(2027, 3, 22), D(2027, 4, 5)), (D(2027, 6, 21), D(2027, 7, 6))]
MILESTONE_TABLE = [
    ("M01", "Kickoff held; DaaS access for all staff", "2026-06-03", "—", "XYZ PM", "2, 14"),
    ("M02", "G1 — EBS and APEX assessments accepted", "2026-07-24", "D01, D02, D14", "XYZ PM", "3, 6"),
    ("M03", "Project plan and IMS baselined", "2026-08-14", "D03, D09", "XYZ PM", "6, 7"),
    ("M04", "G2 — Architecture, security, licensing, DR and plan approved (SOW FY26 milestone)", "2026-09-25", "D04–D07", "XYZ TA", "7"),
    ("M05", "Cloud Manager configured; staff trained", "2026-12-18", "D08, D18", "XYZ PM", "3, 6"),
    ("M06", "G3 — Ready to build (first non-prod environment proven)", "2027-01-29", "D10", "XYZ PM", "7"),
    ("M07", "Test strategy approved", "2027-02-26", "D11", "XYZ TA", "12"),
    ("M08", "Cutover runbook approved", "2027-04-30", "D13", "XYZ TA", "13"),
    ("M09", "Mock cutover 1 and 2 complete", "2027-06-17", "D13", "XYZ PM", "13"),
    ("M10", "Final readiness review", "2027-07-02", "D12", "XYZ PM", "7"),
    ("M11", "G4 — Production go / no-go", "2027-07-09", "D12, D13", "XYZ Sponsor", "7, 13"),
    ("M12", "Production EBS and APEX cutover (no later than July 2027)", "2027-07-16 to 07-18", "D13", "XYZ Sponsor", "1, 3, 7"),
    ("M13", "Hypercare complete", "2027-08-13", "—", "XYZ PM", "13"),
    ("M14", "G5 — Knowledge transfer complete; final acceptance", "2027-08-27", "D17, D18", "XYZ PM", "19"),
]

# ------------------------------------------------------------------ SDLC
SDLC_STAGES = [
    ("Initiate", "Kickoff, DaaS", "Plan, IMS, RACI", None, "PMO Phases 1–2"),
    ("Assess", "EBS 12.2.15, APEX", "DB 19c, ~10 TB", "G1", "Phase 1"),
    ("Design", "Landing zone", "Security, DR, SSO", "G2", "Phase 2"),
    ("Build", "Provision OCI", "Install, configure", "G3", "Phases 3–4"),
    ("Test", "Functional, load", "DR, security", "Test exit", "Phase 4"),
    ("Rehearse", "Mock cutovers", "Rollback drills", "G4", "Phase 4"),
    ("Deploy", "Prod cutover", "Decision gates", None, "Phase 4"),
    ("Transition", "Hypercare, KT", "Acceptance", "G5", "Phase 5"),
]
SDLC_TABLE = [
    ("1 Initiate", "Start under agreed rules and a baselined plan", "Kickoff; DaaS onboarding; confirm scope flags; project plan, IMS with blackouts; RACI; change procedure", "SOW signed; XYZ PM named", "Plan and IMS baselined; decisions logged", "D03, D09, D15, D19", "1–2"),
    ("2 Assess", "Know the current estate and its risks", "Data call; workshops; EBS inventory, customizations, integrations, entry points, performance baseline; APEX app inventory", "Access to environments and documents", "G1: D01, D02 accepted; risk register baselined", "D01, D02, D14", "1"),
    ("3 Design", "Agree the target and how it stays secure and recoverable", "OCI landing zone (single tenancy, prod / non-prod); network and VPN→FastConnect; sizing; Ashburn / Phoenix; encryption; Entra ID; licensing; tooling; DR/HA; data validation approach", "G1 passed; DR model decided", "G2: architecture, security, DR and plan approved by XYZ TA", "D04, D05, D06, D07", "2"),
    ("4 Build", "Stand up environments in waves", "Provision landing zone; configure Cloud Manager; build non-prod environments wave by wave (install / clone EBS 12.2.15, APEX, DB 19c); smoke test each", "G2 passed; builder confirmed (flag 4)", "G3 after first environment; each wave passes smoke test", "D08, D10, D18", "3–4"),
    ("5 Test", "Prove function, performance, recovery and compliance", "Functional tests by module (Financials, SCM, Manufacturing, Projects); load test at 1,000 + 500 concurrent users; DR failover to Phoenix; security and FedRAMP Moderate checks; data validation", "Test strategy approved; test environment ready", "Test exit: no open critical defects; DR test passed", "D11, D07", "4"),
    ("6 Rehearse", "Make cutover predictable", "Cutover runbook; rollback scenarios and decision gates; mock cutover 1 and 2 with timings", "Test exit passed", "G4: go / no-go by XYZ Sponsor", "D12, D13", "4"),
    ("7 Deploy", "Move production with a safe way back", "Freeze; final data sync; cutover by runbook; validation; rollback if a decision gate fails", "G4 go", "Production live on OCI; legacy kept for rollback period", "D13", "4"),
    ("8 Transition", "Stabilize and hand over", "Hypercare; knowledge transfer to engineering and operations; training; handover of documents and access; acceptance", "Cutover complete", "G5: acceptance; knowledge transfer complete", "D17, D18", "5"),
]
ENVIRONMENTS = [
    ("1", "Env 1 — e.g., Development (name per XYZ)", "Build and configuration baseline", "Wave 1 (with G3)", "Smoke test, SSO sign-in"),
    ("2", "Env 2 — e.g., Test", "Functional testing", "Wave 2", "Smoke test, functional suite"),
    ("3", "Env 3 — e.g., UAT", "Business acceptance testing", "Wave 2", "Functional suite, user acceptance"),
    ("4", "Env 4 — e.g., Pre-production / patch", "Load testing and mock cutovers", "Wave 3", "Load test, mock cutovers"),
    ("5", "Env 5 — Production (Ashburn)", "Live system", "Cutover", "Go / no-go checklist"),
    ("DR", "Disaster recovery (Phoenix)", "Recovery site — model to be confirmed (flag 2)", "Wave 3", "Failover and failback test"),
]

# ------------------------------------------------------------------ lifecycle diagram
LC_INTAKE = ["Upload SOW", "Extract 19 obligations", "Flags + plan"]
LC_PHASES = [
    ("1  Assess", "Jun–Jul 2026", "EBS and APEX", "assessments"),
    ("2  Plan, design", "Jul–Sep 2026", "Plan, architecture,", "security, DR"),
    ("3  Stand up", "Oct 2026–Jan 2027", "Cloud Manager,", "first environment"),
    ("4  Control, cutover", "Oct 2026–Aug 2027", "Build, test, mock,", "cutover by Jul 2027"),
    ("5  Transition", "Jun–Aug 2027", "Knowledge transfer,", "acceptance"),
]
LC_GATES = [("G1 Assessed", "XYZ Project Manager"), ("G2 Design approved", "XYZ Technical Approver"), ("G3 Ready to build", "XYZ Project Manager"),
            ("G4 Go / no-go", "XYZ Executive Sponsor"), ("G5 Accepted", "XYZ Project Manager")]
LC_CADENCE = "Throughout: weekly status (Fri)  ·  monthly executive review  ·  risk, issue, decision and change logs  ·  XYZ change management for scope, cost, schedule"
HITL = [("Ingest", "XYZ-approved sources only"), ("AI draft", "local model cites sources"), ("Analyst verifies", "named MSS analyst signs"),
        ("XYZ decides", "approver accepts or rejects"), ("Log and learn", "audit trail kept locally")]
LC_FOOTER = "All work on XYZ DaaS / XYZ resources (SOW Sec 2, 14). Gate approvers are role titles until XYZ names them. Dates assume a June 1, 2026 start as written in the sample SOW."

# ------------------------------------------------------------------ phases
PHASES = [
 dict(num=1, name="Assess", folder="Phase 1 - Assess", window="June 1 – July 24, 2026 (8 weeks)",
  purpose="Build a fact-based picture of the EBS 12.2.15 and APEX 24.2 estate and its risks, and agree definitions, scope and acceptance with XYZ.",
  entry=["Subcontract and SOW signed", "XYZ Project Manager named", "DaaS accounts requested for all MSS staff (US citizens, CONUS)"],
  steps=[
   ("1.1", "Mobilize and kick off", "Wk 1–2", "Complete XYZ onboarding and DaaS access. Hold kickoff with the agenda template; walk XYZ through the flags and the 12 kickoff questions; agree the Friday status time and the monthly review date. Record the AI boundary: local package on XYZ resources only.", "Drafts kickoff minutes from analyst notes", "SL approves minutes; XYZ PM confirms decisions", "XYZ_0.9_2, XYZ_1.1_1, XYZ_1.1_2"),
   ("1.2", "Confirm scope and definitions", "Wk 1–2", "Resolve flags 1–4 (dates, DR model, data validation, plan vs. execute). Confirm the five environment names, in-scope modules and entry points. Log every answer as a decision.", "Compares SOW sections for contradictions", "XYZ PM decides; SL logs", "XYZ_1.2_1, XYZ_1.1_3"),
   ("1.3", "Issue the data call", "Wk 1–3", "Request topology and node sizing, customization (CEMLI) list, APEX application inventory, interfaces, license entitlements, network diagrams, security policies, clone and patch procedures, DR runbooks. Track every item to receipt.", "Indexes received artifacts into the evidence register", "PC verifies against the request list", "XYZ_1.3_1, XYZ_1.3_2"),
   ("1.4", "Run technical workshops", "Wk 2–5", "Hold workshops with DBA, applications, APEX developers, network, security and operations. Use the interview guide; capture notes in the standard form.", "Groups notes into themes", "TL confirms themes", "XYZ_1.4_1, XYZ_1.4_2"),
   ("1.5", "Assess the EBS environment (D01)", "Wk 3–7", "Document versions, topology, sizing, customizations, integrations, entry points, user load, performance baseline, cloning and patching, and migration risks per component.", "Drafts inventory sections from evidence; flags gaps", "TL writes findings; QA reviews", "XYZ_D01"),
   ("1.6", "Assess APEX applications (D02)", "Wk 3–7", "Inventory APEX 24.2 applications, ORDS and Apache / Tomcat setup, dependencies on EBS schemas, authentication and external access.", "Drafts the inventory table", "TL writes findings; QA reviews", "XYZ_D02"),
   ("1.7", "Identify risks (D14)", "Wk 2–8", "Start the register with the eight seeded risks; add risks from workshops; score likelihood and impact; agree owners.", "Suggests risks from findings", "RC scores; SL approves", "XYZ_4.4_1 (Phase 4 folder)"),
   ("1.8", "Review findings with XYZ", "Wk 7", "Walk XYZ through D01 and D02; log comments; resolve within the SLA.", "Drafts comment responses", "TL and SL approve responses", "XYZ_1.9_1"),
   ("1.9", "Gate G1 — assessments accepted", "Wk 8", "Present the acceptance package; XYZ PM signs the G1 record.", "—", "XYZ PM decides", "XYZ_1.9_2"),
  ],
  exit=["D01 and D02 accepted", "Risk register baselined", "Flags 1–4 decided or logged as open decisions"],
  gate=("G1", "Assessments accepted", "XYZ Project Manager"),
  raci=[("Kickoff and DaaS onboarding", "SL:R EE:A TL:C AI:C PM:D EO:C SE:C SP:I"),
        ("Scope and definition decisions", "SL:R EE:C TL:C PM:D TA:C SP:I"),
        ("Data call and evidence register", "PC:R SL:A TL:C EO:C PM:I"),
        ("Technical workshops", "TL:R SL:A EO:C SE:C TA:C"),
        ("EBS and APEX assessments (D01, D02)", "TL:R SL:A QA:C AI:C EO:C TA:C PM:I"),
        ("Risk identification (D14)", "RC:R SL:A TL:C PM:I"),
        ("G1 acceptance", "SL:R EE:C QA:C PM:D TA:C SP:I")]),
 dict(num=2, name="Plan and design", folder="Phase 2 - Plan and Design", window="July 6 – September 25, 2026 (12 weeks)",
  purpose="Baseline the plan and schedule, set governance, and get XYZ approval of the target OCI architecture, security, licensing, tooling and DR design.",
  entry=["G1 passed", "DR model and data validation scope decided"],
  steps=[
   ("2.1", "Build the project plan and IMS (D03, D09)", "Wk 6–11", "Build the IMS with XYZ's fiscal calendar, blackout windows and security reviews. Cover EBS, APEX, Cloud Manager and OCI services setup and training. Baseline with XYZ PM.", "Drafts plan sections from the obligations register", "PC builds dates (code, not AI); SL approves", "XYZ_2.6_3, XYZ_2.6_4"),
   ("2.2", "Set governance", "Wk 6–8", "Agree RACI, communications plan, issue escalation and change request procedure aligned to XYZ change management, deliverable acceptance checklist and the SLA matrix.", "Pre-fills RACI and SLA drafts", "EE approves; XYZ PM and Change Board agree", "XYZ_2.4_1, XYZ_2.6_5, XYZ_2.6_9, XYZ_2.6_11, XYZ_05_SLA_Matrix"),
   ("2.3", "Design the target architecture (D06)", "Wk 8–15", "Design the landing zone (single tenancy, prod / non-prod compartments), network topology, VPN now and FastConnect later, sizing for two entry points and stated concurrency, Ashburn primary and Phoenix DR, warehouse data transfer. Diagram and narrative for each topic.", "Checks design against Oracle public reference architectures in the public pack", "TL designs; XYZ TA approves", "XYZ_D06"),
   ("2.4", "Define security for FedRAMP Moderate (D04)", "Wk 8–15", "Encryption at rest and in transit, Entra ID federation, boundary, logging and monitoring, privileged access; map to FedRAMP Moderate and NIST SP 800-53 controls.", "Maps design items to control text in the public pack", "RC checks evidence; XYZ Security decides", "XYZ_D04"),
   ("2.5", "Recommend licensing and tooling (D04)", "Wk 10–14", "State the license position for EBS, database and APEX on OCI and the tooling set (Cloud Manager, monitoring, backup, automation).", "Summarizes Oracle public licensing guidance", "TL recommends; XYZ PM decides", "XYZ_D04"),
   ("2.6", "Design DR and high availability (D05)", "Wk 10–15", "Design database and application HA, Phoenix DR per the decided model, RPO / RTO targets and DR test approach.", "—", "TL designs; XYZ TA approves", "XYZ_D05"),
   ("2.7", "Define data validation (D07, if in scope)", "Wk 12–15", "Define reconciliation checks: row counts, control totals, balances by ledger and module, open documents, attachments.", "Drafts check list from module inventory", "TL and XYZ EO agree", "XYZ_D07"),
   ("2.8", "Trace requirements", "Wk 12–16", "Link every SOW requirement to design items and planned tests.", "Proposes trace links", "SL verifies 100%", "XYZ_2.6_6"),
   ("2.9", "Gate G2 — design and plan approved", "Wk 16 (Sep 25)", "Run the stage-gate checklist; XYZ TA signs the G2 record. This meets the SOW's FY26 milestone.", "—", "XYZ TA decides", "XYZ_2.3_3, XYZ_2.9_1"),
  ],
  exit=["D03–D07 and D09 approved", "IMS baselined", "Governance and SLAs agreed"],
  gate=("G2", "Design and plan approved", "XYZ Technical Approver"),
  raci=[("Project plan and IMS (D03, D09)", "PC:R SL:A TL:C PM:D TA:I"),
        ("Governance, RACI, change procedure, SLAs", "SL:R EE:A PM:D CB:C"),
        ("Target architecture (D06)", "TL:R SL:A QA:C EO:C TA:D"),
        ("Security and FedRAMP Moderate (D04)", "TL:R SL:A RC:C SE:D TA:C"),
        ("Licensing and tooling (D04)", "TL:R SL:A EO:C PM:D"),
        ("DR and HA design (D05)", "TL:R SL:A EO:C TA:D SP:I"),
        ("Data validation approach (D07)", "TL:R SL:A EO:C TA:D"),
        ("G2 approval", "SL:R EE:C QA:C TA:D PM:C SP:I")]),
 dict(num=3, name="Stand up", folder="Phase 3 - Stand Up", window="October 5, 2026 – January 29, 2027",
  purpose="Stand up the OCI foundation and tools: landing zone, Cloud Manager, the local PMO Assistant, training, and the first non-production environment.",
  entry=["G2 passed", "Builder confirmed (flag 4)", "XYZ approval to install the local package"],
  steps=[
   ("3.1", "Plan the stand-up", "Wk 1", "List every stand-up task with owner and date; track readiness weekly.", "—", "SL approves", "XYZ_3.1_1"),
   ("3.2", "Install the local PMO Assistant", "Wk 1–3", "Install the package and an XYZ-approved open-weight model on an XYZ VM or DaaS image with no outbound calls; load templates, rules and the public knowledge pack; set the review procedure.", "—", "XYZ Security approves the install", "XYZ_3.4_1, XYZ_3.4_4"),
   ("3.3", "Coordinate the landing zone", "Wk 2–6", "Track provisioning of tenancy, compartments, network, VPN and identity federation against the D06 design.", "—", "TL verifies against design; XYZ TA approves", "XYZ_3.3_1"),
   ("3.4", "Configure Oracle Cloud Manager (D08)", "Wk 2–11", "Install and configure Cloud Manager for EBS; record settings, credentials ownership and runbooks.", "Drafts the configuration record from setup notes", "TL verifies; XYZ TA approves", "XYZ_D08"),
   ("3.5", "Train staff (D18)", "Wk 8–11", "Train XYZ support staff on Cloud Manager and required OCI services; record attendance and evaluation; publish a quick reference guide.", "Drafts the quick reference guide", "TR delivers; XYZ PM accepts", "XYZ_3.6_1, XYZ_3.6_2, XYZ_3.6_3"),
   ("3.6", "Build the first non-prod environment", "Wk 6–16", "Build Env 1; prove SSO sign-in for internal and external entry points; smoke test.", "—", "TL verifies; XYZ EO confirms", "XYZ_D10 schedule (IMS)"),
   ("3.7", "Gate G3 — ready to build", "Wk 17", "Confirm the foundation works and the wave plan is realistic; XYZ PM signs.", "—", "XYZ PM decides", "XYZ_3.9_2"),
  ],
  exit=["Cloud Manager configured and staff trained", "Env 1 built and smoke tested", "Local PMO Assistant running on XYZ resources"],
  gate=("G3", "Ready to build", "XYZ Project Manager"),
  raci=[("Local PMO Assistant install", "AI:R SL:A EO:C SE:D"),
        ("Landing zone coordination", "TL:R SL:A EO:C SE:C TA:D"),
        ("Cloud Manager configuration (D08)", "TL:R SL:A EO:C TA:D"),
        ("Training (D18)", "TR:R SL:A TL:C EO:C PM:D"),
        ("First environment build and smoke test", "TL:R SL:A PC:C EO:C TA:D"),
        ("G3 readiness", "SL:R QA:C PM:D TA:C")]),
 dict(num=4, name="Control and cutover", folder="Phase 4 - Control and Cutover", window="October 5, 2026 – August 13, 2027 (status and reviews run from June 2026)",
  purpose="Run the weekly and monthly control cycle, build the remaining environments, test, rehearse and cut over production by July 2027.",
  entry=["G3 passed (for build-out)", "Weekly and monthly cadence already running from Phase 1"],
  steps=[
   ("4.1", "Report weekly (D15)", "Every Friday", "Send the status report with this week's activity, next week's plan, milestones and help needed from XYZ.", "Drafts the report from the IMS, logs and notes", "Analyst checks; SL releases", "XYZ_1.1_4 (Phase 1 folder)"),
   ("4.2", "Hold the monthly executive review (D16)", "Monthly", "Present milestones, risks, decisions needed, change requests and SLA results; send minutes within one business day.", "Drafts deck narrative and minutes", "SL releases; EE presents", "XYZ_3.8_1, XYZ_4.9_5"),
   ("4.3", "Schedule and track build-out waves (D10)", "Jan–Apr 2027", "Run waves 1–3 for Env 2–4 and DR; update the IMS weekly; report critical-path variance.", "Flags variance over 10 business days", "PC verifies; XYZ PM approves wave dates", "IMS; XYZ_4.4_3"),
   ("4.4", "Manage risks, issues, dependencies and changes (D14, D19)", "Weekly", "Review the registers weekly; escalate per SLA; send every scope, cost or schedule change through XYZ change management.", "Suggests new risks from status inputs", "RC maintains; XYZ Change Board decides", "XYZ_4.4_1, XYZ_4.4_2, XYZ_4.4_3, XYZ_4.5_1"),
   ("4.5", "Oversee testing (D11)", "Mar–May 2027", "Approve the test strategy; track functional, load, DR failover and security test results; manage defects to exit criteria.", "Summarizes test results and open defects", "TL verifies; XYZ TA approves test exit", "XYZ_D11"),
   ("4.6", "Validate data (D07)", "With mocks", "Run reconciliation checks in each mock and at cutover.", "Compares reconciliation outputs", "XYZ EO signs results", "XYZ_3.3_3"),
   ("4.7", "Run readiness reviews (D12)", "Before G3, test exit, G4", "Complete the readiness checklist with evidence three business days before each gate.", "Pre-checks evidence completeness", "SL and QA verify; XYZ PM decides", "XYZ_3.9_1"),
   ("4.8", "Rehearse cutover (D13)", "May–Jun 2027", "Finish the runbook with rollback decision gates; run mock cutover 1 and 2; record timings and fixes.", "Drafts runbook steps from mock notes", "TL verifies; XYZ TA approves", "XYZ_3.9_4"),
   ("4.9", "Gate G4, cutover and hypercare", "Jul 9 – Aug 13, 2027", "XYZ Sponsor decides go / no-go; cut over July 16–18 by the runbook; status every 2 hours; hypercare for four weeks.", "—", "XYZ Sponsor decides go / no-go", "XYZ_3.9_4, XYZ_4.5_1"),
  ],
  exit=["Production live on OCI by July 2027", "Hypercare exit criteria met", "SLA results reported monthly"],
  gate=("G4", "Production go / no-go", "XYZ Executive Sponsor"),
  raci=[("Weekly status (D15)", "PC:R SL:A RC:C AI:C PM:I"),
        ("Monthly executive review (D16)", "SL:R EE:A PC:C RC:C PM:C SP:I"),
        ("Build-out schedule (D10)", "PC:R SL:A TL:C EO:C PM:D"),
        ("Risks, issues, dependencies", "RC:R SL:A TL:C PM:I"),
        ("Change requests (D19)", "SL:R EE:A PC:C TL:C PM:C CB:D"),
        ("Test strategy and oversight (D11)", "TL:R SL:A QA:C EO:C SE:C TA:D"),
        ("Readiness reviews (D12)", "SL:R TL:C QA:C TA:C PM:D"),
        ("Cutover runbook and mocks (D13)", "TL:R SL:A PC:C EO:C TA:D"),
        ("G4 go / no-go", "SL:R EE:C TL:C PM:C TA:C SP:D"),
        ("Production cutover and hypercare", "TL:R SL:A EO:C PM:C SP:I"),
        ("SLA measurement and report", "RC:R SL:A EE:C QA:C PM:I")]),
 dict(num=5, name="Transition and close", folder="Phase 5 - Transition and Close", window="June 1 – August 27, 2027",
  purpose="Hand over knowledge, documents and access to XYZ engineering and operations, capture lessons learned and close with formal acceptance.",
  entry=["Cutover plan approved", "Knowledge-transfer audiences named"],
  steps=[
   ("5.1", "Plan the transition", "Jun 2027", "List what moves to XYZ: runbooks, architecture, configurations, credentials ownership, open risks; set dates.", "—", "SL approves; XYZ PM agrees", "XYZ_5.9_1"),
   ("5.2", "Transfer knowledge (D17)", "Jun–Aug 2027", "Run sessions by topic for engineering and operations; tick each checklist item with an XYZ signature.", "Drafts session summaries", "TL delivers; XYZ PM signs items", "XYZ_5.9_2"),
   ("5.3", "Finish training (D18)", "Jun–Aug 2027", "Deliver remaining sessions; record attendance and evaluations.", "—", "TR delivers; XYZ PM accepts", "XYZ_3.6_2 (Phase 3 folder)"),
   ("5.4", "Hand over assets and access", "Aug 2027", "Return documents in XYZ templates, remove MSS access, hand over the AI audit log and decommission the local package if XYZ asks.", "—", "XYZ Security confirms", "XYZ_5.9_3"),
   ("5.5", "Capture lessons learned", "Aug 2027", "Record what worked and what to change, with owners.", "Groups lessons into themes", "SL approves", "XYZ_5.4_2"),
   ("5.6", "Gate G5 — final acceptance", "Aug 27, 2027", "Confirm all deliverables approved and knowledge transfer complete; XYZ PM signs.", "—", "XYZ PM decides", "XYZ_5.8_2"),
   ("5.7", "Close out", "After G5", "Close the engagement and subcontract records.", "—", "EE signs", "XYZ_5.9_4, XYZ_5.9_6"),
  ],
  exit=["All deliverables approved", "Knowledge transfer checklist signed", "Access removed; records closed"],
  gate=("G5", "Final acceptance", "XYZ Project Manager"),
  raci=[("Transition plan", "SL:R EE:A TL:C PM:D"),
        ("Knowledge transfer (D17)", "TL:R SL:A TR:C EO:C PM:D"),
        ("Training wrap-up (D18)", "TR:R SL:A PM:D"),
        ("Asset and access handover", "SL:R TL:C AI:C SE:C PM:D"),
        ("Lessons learned", "SL:R EE:A QA:C PM:C"),
        ("G5 final acceptance", "SL:R EE:A PM:D SP:I"),
        ("Engagement closeout", "EE:R SL:C PM:D")]),
]

# master templates copied (renamed with XYZ_ prefix) into each phase folder
COPIES = {
 1: ["0.9_2_Kickoff_Meeting_Agenda_and_Minutes.docx", "1.1_1_Communication_Plan_and_Meeting_Calendar.docx", "1.1_2_AI_Use_Boundary_Record.docx",
     "1.1_3_Action_Decision_Risk_Log.docx", "1.1_4_Weekly_Status_Report.docx", "1.2_1_Definitions_Glossary.docx", "1.3_1_Data_Call_Request_and_Tracker.docx",
     "1.3_2_Evidence_Register.docx", "1.4_1_Interview_Guide.docx", "1.4_2_Interview_Notes.docx", "1.9_1_Comment_Resolution_Matrix.docx", "1.9_2_G1_Acceptance_Record.docx"],
 2: ["2.3_3_Stage_Gate_Framework_and_Gate_Checklist.docx", "2.4_1_PMO_RACI_and_Decision_Rights_Matrix.docx", "2.6_3_Project_Management_Plan.docx",
     "2.6_4_Schedule_and_Cost_Baseline_Standards.docx", "2.6_5_Project_Communications_and_Stakeholder_Plan.docx", "2.6_6_Requirements_Traceability_Matrix.docx",
     "2.6_8_Risk_Management_Plan_and_Register_Standard.docx", "2.6_9_Issue_Escalation_and_Change_Request_Procedure.docx", "2.6_11_Deliverable_Acceptance_Checklist.docx",
     "2.9_1_G2_Approval_Record.docx"],
 3: ["3.1_1_Stand_Up_Plan_and_Readiness_Tracker.docx", "3.3_1_Tool_Configuration_and_Data_Integration_Plan.docx", "3.4_1_AI_Solution_Design_and_Deployment_Plan.docx",
     "3.4_4_AI_Review_Procedure_and_Audit_Log.docx", "3.6_1_Training_Plan_and_Curriculum.docx", "3.6_2_Training_Record_and_Evaluation.docx",
     "3.6_3_Quick_Reference_Guide.docx", "3.9_2_G3_Readiness_Approval_Record.docx"],
 4: ["3.8_1_Monthly_Program_Review_Package.docx", "3.3_3_Data_Migration_and_Reconciliation_Checklist.docx", "3.9_1_Operational_Readiness_Checklist.docx",
     "3.9_4_Cutover_Legacy_Retirement_and_Hypercare_Plan.docx", "4.4_1_Enterprise_Risk_and_Issue_Register.docx", "4.4_2_Change_Log.docx",
     "4.4_3_Dependency_Register.docx", "4.5_1_Decision_Log_and_Action_Tracker.docx", "4.8_3_Vendor_Performance_and_SLA_Tracker.docx",
     "4.9_2_AI_Monitoring_Report.docx", "4.9_5_MSS_Monthly_Contract_Status_Report.docx"],
 5: ["5.4_2_Lessons_Learned_Register.docx", "5.8_2_G5_Decision_Record.docx", "5.9_1_Transition_Out_Plan.docx", "5.9_2_Knowledge_Transfer_Checklist.docx",
     "5.9_3_Asset_Data_and_Access_Handover_Record.docx", "5.9_4_Engagement_Closeout_Report.docx", "5.9_6_Contract_Closeout_Checklist.docx"],
}

# ------------------------------------------------------------------ labels used by the builders
HEADER_SCOPE = "EBS-to-OCI Migration Engagement"
LABEL_SCOPE = "Generated from SOW 001SOW (05-17)"
GENERATED = "From the uploaded SOW by the MSS PMO Assistant (Phase 0 intake); analyst-reviewed draft"
FOLDER_HINT = "MSSInc/PMO Support/XYZ EBS-OCI Migration Engagement/"
RM_XMIN, RM_XMAX = D(2026, 5, 18), D(2027, 9, 13)
RM_TITLE = "XYZ EBS and APEX to OCI — engagement roadmap"
RM_SUB = "Navy = phase, light = work stream, diamond = gate / milestone (red = fixed by SOW), shaded = assumed blackout window"
RM_RULES = [
    ("Fixed by the SOW: ", "FY26 items (assessment, architecture, security review, tool selection, draft plan) by 9/25/2026; production cutover no later than July 2027; hosting end-of-life April 2028."),
    ("Blackouts: ", "no production change inside quarter-end or year-end windows; cutover planned after the June quarter-end window."),
    ("Security reviews: ", "XYZ security review held before G2 and before G4."),
    ("Waves: ", "non-production environments built in three waves so build and testing overlap."),
    ("Dates are code, not AI: ", "the IMS calculates dates from the SOW anchors and durations; AI only drafts narrative."),
]
SDLC_TITLE = "Hybrid SDLC for the XYZ EBS and APEX move to OCI"
SDLC_SUB = "Plan-driven gates for design and cutover; iterative environment waves for build and test"
SDLC_LOOP = "Iterate per environment wave: build → test → fix → promote"
SDLC_NOTE = "Gold diamonds are gates approved by XYZ. Top labels show the PMO lifecycle phase each stage sits in."
SDLC_PURPOSE = "The delivery method for the migration: eight stages with quality gates, an environment promotion path, and the controls that keep changes inside XYZ change management."
SDLC_METHOD = [
    ("Plan-driven where a mistake is costly: ", "architecture approval (G2), go / no-go (G4) and production cutover follow fixed gates and signed checklists."),
    ("Iterative where learning helps: ", "environments are built and tested in waves; each wave feeds fixes into the next and into the cutover runbook."),
    ("Kanban for issues and defects: ", "one board for build issues and test defects, reviewed in the weekly status."),
    ("Lift and shift, not redevelopment: ", "custom application redevelopment and non-EBS integrations are out of scope (SOW Sec 16)."),
]
ENV_HEADING = "Environment promotion path (5 lifecycle environments + DR)"
SDLC_CONTROLS = [
    "Every environment change goes through XYZ change management (SOW Sec 7).",
    "Each environment has a definition of done: built to D06, smoke tested, SSO proven, documented in XYZ templates.",
    "Test exit requires no open critical defects and a passed DR failover to Phoenix.",
    "Cutover uses the runbook's decision gates; any failed gate triggers the rollback scenario.",
    "All work on XYZ DaaS / XYZ resources; AI assist runs locally and every AI-drafted item is signed by a named analyst.",
]
LC_TITLE = "Lifecycle management — XYZ EBS and APEX to OCI"
LC_SUB = "Generated from the uploaded SOW: intake, five gated phases, governance throughout, human review on every AI output"
GATE_TABLE = [
    ("G1", "Assessments accepted", "XYZ Project Manager", "D01, D02 approved; risk register baselined; flags 1–4 decided"),
    ("G2", "Design and plan approved (SOW FY26 milestone)", "XYZ Technical Approver", "D03–D07, D09 approved; IMS baselined; governance and SLAs agreed; security review held"),
    ("G3", "Ready to build", "XYZ Project Manager", "Cloud Manager configured (D08); staff trained; Env 1 built and smoke tested; wave plan realistic"),
    ("G4", "Production go / no-go", "XYZ Executive Sponsor", "Test exit passed; DR failover passed; mock cutovers within window; readiness checklist complete; rollback ready"),
    ("G5", "Final acceptance", "XYZ Project Manager", "All deliverables approved; knowledge-transfer checklist signed; access removed"),
]
CADENCE_TABLE = [
    ("Weekly status report (D15)", "Every Friday", "PMO Service Lead", "XYZ Project Manager", "XYZ_1.1_4"),
    ("Monthly executive review (D16)", "Monthly", "Engagement Executive", "XYZ Sponsor, PM, TA", "XYZ_3.8_1"),
    ("Risk, issue, dependency review", "Weekly", "Risk and Compliance Analyst", "XYZ Project Manager", "XYZ_4.4_1, XYZ_4.4_3"),
    ("Change requests (D19)", "As raised", "PMO Service Lead", "XYZ Change Board", "XYZ_4.4_2"),
    ("Decision and action log", "Continuous", "PMO Service Lead", "All", "XYZ_4.5_1, XYZ_1.1_3"),
    ("SLA report", "Monthly", "Risk and Compliance Analyst", "XYZ Project Manager", "XYZ_05_SLA_Matrix"),
]
ACCEPT_DEFAULT = "Agreed format; reviewed and approved by XYZ (SOW Sec 19); per-deliverable criteria to agree"
REG_NOTE = "Extracted from SOW 001SOW (05-17). Each row traces to a SOW section. Due dates follow the sample SOW timeline (June 1, 2026 start assumed)."
SLA_NOTE = "PROPOSED service levels — the SOW states none. MSS proposes these at kickoff; they apply only once XYZ agrees (status 'Agreed')."
SLA_MONTHS = [f"{m} {y}" for y, ms in ((2026, ["Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]), (2027, ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug"])) for m in ms]
SLAS = [
    ("SLA-01", "Reporting", "Weekly status report delivered (activity this week, plan next week, milestones, help needed)", "By 3:00 pm ET every Friday; 100%", "Send timestamp vs. due time", "Weekly", "XYZ_1.1_4", "PMO Service Lead", "XYZ PM", "Send within 1 business day; note in monthly review", "6", "Proposed"),
    ("SLA-02", "Reporting", "Monthly executive review package sent before the meeting", "≥ 2 business days before; 100%", "Send date vs. meeting date", "Monthly", "XYZ_3.8_1", "Engagement Executive", "XYZ Sponsor", "Reschedule or brief verbally; root cause in minutes", "6", "Proposed"),
    ("SLA-03", "Reporting", "Meeting minutes and action items distributed", "Within 1 business day; ≥ 95%", "Send date vs. meeting date", "Each meeting", "XYZ_4.5_1", "PMO Service Lead", "XYZ PM", "Catch up next day; flag in weekly status", "6", "Proposed"),
    ("SLA-04", "Deliverables", "Deliverables submitted by the agreed calendar date (D01–D19)", "≥ 95% on time", "Submission date vs. register due date", "Monthly", "XYZ_06_Obligations_Register", "PMO Service Lead", "XYZ PM", "Recovery date in 2 business days; EE informed", "6, 7", "Proposed"),
    ("SLA-05", "Deliverables", "Deliverables accepted on first submission with minor comments only", "≥ 90%", "XYZ review outcome per deliverable", "Monthly", "XYZ_2.6_11, XYZ_1.9_1", "QA Reviewer", "XYZ PM / TA", "QA root-cause review; checklist update", "19", "Proposed"),
    ("SLA-06", "Deliverables", "XYZ comments resolved and deliverable resubmitted", "Within 5 business days; ≥ 95%", "Comment log dates", "Per review", "XYZ_1.9_1", "Deliverable owner", "XYZ PM", "Escalate to SL; agree new date", "19", "Proposed"),
    ("SLA-07", "Risk", "Risk register updated; new high risks reported to XYZ PM", "Weekly update; high risks within 1 business day; 100%", "Register version dates; notification log", "Weekly", "XYZ_4.4_1", "Risk and Compliance Analyst", "XYZ PM", "Immediate update; noted in status", "18", "Proposed"),
    ("SLA-08", "Risk", "Issue escalation by severity", "Critical within 4 business hours; High within 1 business day; 100%", "Issue log timestamps", "Per issue", "XYZ_4.4_1", "PMO Service Lead", "XYZ PM", "EE contacts XYZ Sponsor", "18", "Proposed"),
    ("SLA-09", "Change", "Change request impact assessment (scope, cost, schedule) delivered", "Within 5 business days of request; ≥ 95%", "Change log dates", "Per change", "XYZ_4.4_2", "PMO Service Lead", "XYZ Change Board", "Interim assessment; date agreed with Change Board", "7", "Proposed"),
    ("SLA-10", "Schedule", "IMS updated; critical-path slip over 10 business days reported", "Weekly update; slips reported in next status; 100%", "IMS baseline vs. current", "Weekly", "IMS / XYZ_2.6_4", "Program Control Analyst", "XYZ PM", "Recovery plan within 5 business days", "7", "Proposed"),
    ("SLA-11", "Actions", "MSS-owned action items closed by due date", "≥ 90%", "Action tracker", "Monthly", "XYZ_4.5_1", "PMO Service Lead", "XYZ PM", "Reprioritize; report in monthly review", "—", "Proposed"),
    ("SLA-12", "Readiness", "Readiness checklist and evidence package ready before each gate (G1–G5)", "≥ 3 business days before gate; 100%", "Package date vs. gate date", "Per gate", "XYZ_3.9_1, XYZ_2.3_3", "PMO Service Lead", "Gate approver", "Gate moves; EE informed", "7", "Proposed"),
    ("SLA-13", "Cutover", "Status updates during mock and production cutover", "Every 2 hours and at each decision gate; 100%", "Cutover communication log", "Per cutover", "XYZ_3.9_4", "Technical Lead", "XYZ Sponsor", "Immediate call to XYZ PM", "13", "Proposed"),
    ("SLA-14", "Hypercare", "Hypercare issue triage and routing", "P1 acknowledged in 30 min; P2 in 4 hours (hypercare hours)", "Hypercare log", "Daily during hypercare", "XYZ_3.9_4", "Technical Lead", "XYZ PM", "Escalate per severity table", "13", "Proposed"),
    ("SLA-15", "Training", "Training sessions delivered as scheduled with positive evaluation", "100% delivered; average ≥ 4 of 5", "Training record and evaluations", "Per session", "XYZ_3.6_2", "Trainer", "XYZ PM", "Repeat session within 10 business days", "20", "Proposed"),
    ("SLA-16", "Knowledge transfer", "Knowledge-transfer checklist items signed by XYZ before G5", "100%", "Signed checklist", "At G5", "XYZ_5.9_2", "Technical Lead", "XYZ PM", "G5 waits until complete", "19, 20", "Proposed"),
    ("SLA-17", "AI quality", "AI-assisted content reviewed and signed by a named analyst before release", "100%; zero unreviewed AI content released", "AI audit log", "Monthly", "XYZ_3.4_4, XYZ_4.9_2", "AI Enablement Lead", "XYZ PM", "Withdraw item; re-review; report in monthly review", "—", "Proposed"),
    ("SLA-18", "Data handling", "All work on XYZ DaaS / XYZ resources; no XYZ data leaves the boundary", "100%; incidents reported within 1 hour", "Access logs; incident log", "Continuous", "XYZ_1.1_2, XYZ_4.9_2", "Engagement Executive", "XYZ Security", "Stop work; incident procedure per XYZ policy", "2, 14", "Proposed"),
]
SEVERITY = [
    ("Critical (P1)", "Production down, data at risk, security incident, or cutover decision gate failed", "30 minutes", "Every hour", "MSS EE → XYZ Sponsor", "Cutover step fails with no workaround"),
    ("High (P2)", "Milestone or gate at risk; major function unavailable in a test environment", "4 business hours", "Daily", "MSS SL → XYZ PM", "DR failover test fails"),
    ("Medium (P3)", "Workaround exists; deliverable date at risk by under 5 business days", "1 business day", "Weekly status", "MSS SL", "Late data-call item"),
    ("Low (P4)", "Minor; no schedule effect", "2 business days", "Weekly status", "Owner", "Formatting fix in a deliverable"),
]
