"""Builds the XYZ engagement folder. Existing master templates are only read, never changed."""
import os, re, shutil, sys, docx
from docx.shared import Pt
import common as cm
import builders as bd
import xyz_data as C

OUT = "/home/claude/out/XYZ EBS-OCI Migration Engagement"
OV = os.path.join(OUT, "00 Engagement Overview")
ROLE = {r[0]: r[1] for r in C.ROLES}
MAP_NOTE = ("Role mapping for this engagement: government roles named in this template map to XYZ roles — COR or Federal PMO Director → XYZ Project Manager; "
            "CIO, sponsor or boards → XYZ Executive Sponsor / XYZ Change Board; ISSO or AO → XYZ Security.")


def deliverables_for(fname):
    ids = [o for o in C.OBL if fname in o[6]]
    return ids


# ------------------------------------------------------------------ copy + prefill a master
def set_cell(cell, text, size=9.5):
    cell.text = ""
    cm.run(cell.paragraphs[0], text, size)


def prefill(src_name, dst_path):
    d = docx.Document(cm.master(src_name))
    sec = d.sections[0]
    for p in sec.header.paragraphs:
        for r in p.runs:
            r.text = r.text.replace("[Agency name]", "XYZ").replace("Millenium Software Solutions Inc.", "XYZ — Millenium Software Solutions Inc.")
    for p in sec.footer.paragraphs:
        for r in p.runs:
            r.text = r.text.replace("[Handling marking per agency policy]", "[Handling marking per XYZ policy]")
    ids = deliverables_for("XYZ_" + src_name)
    owner = ROLE[ids[0][7]] if ids else "PMO Service Lead"
    # engagement line after Purpose
    purpose = next((p for p in d.paragraphs if p.text.startswith("Purpose")), d.paragraphs[min(2, len(d.paragraphs) - 1)])
    newp = d.add_paragraph()
    txt = f"XYZ engagement: {C.SOW}. "
    if ids:
        txt += "Deliverable " + "; ".join(f"{o[0]} (SOW Sec {o[2]})" for o in ids) + f". MSS owner: {owner}. "
    txt += MAP_NOTE
    cm.run(newp, txt, 9, italic=True, color=cm.GREY)
    purpose._p.addnext(newp._p)
    for p in d.paragraphs:
        if "Owner [Name]" in p.text:
            for r in p.runs:
                r.text = r.text.replace("Owner [Name]", f"Owner {owner}")
    # fill identity rows in key-value tables
    for t in d.tables[:2]:
        if len(t.columns) != 2:
            continue
        for row in t.rows:
            k = row.cells[0].text.strip().lower()
            v = row.cells[1].text.strip()
            if v and v != "[Enter text]":
                continue
            if k.startswith("agency") or k.startswith("customer") or k.startswith("organization"):
                set_cell(row.cells[1], C.CUSTOMER)
            elif k.startswith("contract"):
                set_cell(row.cells[1], C.SOW)
            elif k.startswith("project") or k.startswith("investment") or k.startswith("program") or k.startswith("engagement"):
                set_cell(row.cells[1], C.PROJECT)
            elif k.startswith("prepared by"):
                set_cell(row.cells[1], "MSS " + owner)
    seed(src_name, d)
    d.save(dst_path)


def seed(name, d):
    T = d.tables
    if name.startswith("1.1_4"):
        mt = next(t for t in T if t.rows[0].cells[0].text.startswith("Milestone"))
        for i, m in enumerate(C.MILESTONE_TABLE[:len(mt.rows) - 1], 1):
            set_cell(mt.rows[i].cells[0], f"{m[0]} {m[1]}")
            set_cell(mt.rows[i].cells[1], m[2])
    elif name.startswith("4.4_1"):
        rt = T[0]
        for i, r in enumerate(C.RISKS, 1):
            if i >= len(rt.rows):
                rt.add_row()
            vals = [r[0], r[1], "EBS / APEX to OCI", r[2], str(r[3]), str(r[4]), str(r[3] * r[4]), r[5], r[6], r[7], "", "Open"]
            for c, v in enumerate(vals):
                set_cell(rt.rows[i].cells[c], v, 8.5)
    elif name.startswith("4.4_3"):
        dt_ = T[0]
        for i, r in enumerate(C.DEPENDENCIES, 1):
            vals = [r[0], r[1], r[2], r[3], r[4], "Not started", r[5], r[6], ""]
            for c, v in enumerate(vals):
                set_cell(dt_.rows[i].cells[c], v, 8.5)
    elif name.startswith("1.1_2"):
        at = next(t for t in T if t.rows[0].cells[0].text.startswith("Tool"))
        vals = ["MSS PMO Assistant (local package) on an XYZ VM / DaaS image, with an XYZ-approved open-weight model; no outbound calls",
                "SOW extraction; drafting status reports and minutes; indexing evidence; grouping workshop themes",
                "SOW; XYZ project documents held on XYZ resources; public knowledge pack",
                "Any copy outside the XYZ boundary; Entra ID, network or security configuration without written XYZ approval",
                "[XYZ Security — name / date]"]
        for c, v in enumerate(vals):
            set_cell(at.rows[1].cells[c], v, 8.5)
    elif name.startswith("3.9_4"):
        kv = T[0]
        vals = ["July 16–18, 2027 (target; after the June quarter-end blackout)", "July 19 – August 13, 2027 (4 weeks)", "MSS Technical Lead", "XYZ Executive Sponsor at G4 (July 9, 2027)"]
        for i, v in enumerate(vals):
            set_cell(kv.rows[i].cells[1], v)
        set_cell(kv.rows[3].cells[0], "Go / no-go approval")
        st = T[1]
        steps = ["Change freeze; final backups of EBS, APEX and database", "Final database sync to OCI (≈10 TB; incremental since last mock)",
                 "Application tier cutover: Concurrent Manager, Forms, internal and external web, ORDS", "Validation: smoke tests, data reconciliation (D07), Entra ID SSO for both entry points",
                 "Go-live decision gate; open to employees and trading partners"]
        for i, s in enumerate(steps, 1):
            set_cell(st.rows[i].cells[1], s, 8.5)
        for p in d.paragraphs:
            if p.text.startswith("If the new process cannot"):
                for r in p.runs[1:]:
                    r.text = ""
                p.runs[0].text = ("Rollback: if any runbook decision gate fails and cannot be fixed inside the window, the XYZ Executive Sponsor may order rollback to the "
                                  "on-premises environment, which stays intact until hypercare ends. Rollback scenarios and timings are proven in mock cutover 1 and 2.")
    elif name.startswith("3.6_1"):
        tt = T[0]
        courses = [
            ("Oracle Cloud Manager for EBS", "XYZ EBS support staff", "Provision, clone, patch and monitor EBS environments", "Hands-on on XYZ DaaS", "[hours]", "MSS Technical Lead", "Dec 2026", "Quick reference guide; D08 record"),
            ("OCI services for EBS operations", "XYZ operations", "Compute, storage, networking, backup for EBS", "Workshop + lab", "[hours]", "MSS Technical Lead", "Jan 2027", "Architecture document D06"),
            ("DR operations — Phoenix failover and failback", "XYZ operations and DBA", "Run a failover and failback", "Lab during DR test", "[hours]", "MSS Technical Lead", "May 2027", "D05, D11"),
            ("Cutover runbook walkthrough", "XYZ cutover team", "Know each step, owner and decision gate", "Tabletop + mock", "[hours]", "MSS PMO Service Lead", "Jun 2027", "D13 runbook"),
            ("Security and monitoring on OCI", "XYZ Security and operations", "Operate FedRAMP Moderate controls and logging", "Workshop", "[hours]", "MSS Technical Lead", "Jul 2027", "D04"),
            ("Knowledge transfer — architecture and runbooks", "XYZ engineering", "Own and change the OCI environment", "Sessions by topic", "[hours]", "MSS Technical Lead", "Aug 2027", "KT checklist"),
        ]
        for i, c in enumerate(courses, 1):
            if i >= len(tt.rows):
                tt.add_row()
            for j, v in enumerate(c):
                set_cell(tt.rows[i].cells[j], v, 8.5)


# ------------------------------------------------------------------ new technical templates
def new_doc(code, phase_label, name, purpose, ids):
    d = cm.blank_doc(bd.BASE_PORTRAIT, f"XYZ — EBS-to-OCI Migration Engagement  |  {code} {name}", landscape=False)
    cm.label(d, f"Template {code}  |  {phase_label}  |  New for this SOW (not in the master library)")
    cm.title(d, name)
    cm.para(d, purpose, bold_lead="Purpose: ")
    o = [x for x in C.OBL if x[0] in ids]
    cm.kv_table(d, [("Customer", C.CUSTOMER), ("Contract / SOW", C.SOW), ("Deliverable", "; ".join(f"{x[0]} — {x[1]} (SOW Sec {x[2]})" for x in o)),
                    ("Format", "Deliver in the XYZ-approved template (SOW Sec 21); architecture content needs diagrams and narrative"),
                    ("Due", "; ".join(x[4] for x in o)), ("Prepared by / approver", f"MSS {ROLE[o[0][7]]} / {'XYZ Technical Approver' if code not in ('D01','D02') else 'XYZ Project Manager'}")])
    return d


def section(d, title, text=None, header=None, rows=None, widths=None):
    cm.h2(d, title)
    if text:
        cm.para(d, text)
    if header:
        cm.table(d, header, rows or [["" for _ in header] for _ in range(3)], widths=widths, size=9)


def signoff(d, roles):
    cm.h2(d, "Review and sign-off")
    cm.table(d, ["Role", "Name", "Signature", "Date"], [(r, "", "", "") for r in roles], widths=(2.4, 1.6, 1.6, 1.0))
    cm.doc_control(d, "[owner]")


def tech_templates(folders):
    out = []
    E = "[Enter text]"
    # D01
    d = new_doc("D01", "Phase 1 — Assess", "EBS Current Environment Assessment", "Record a verified picture of the current Oracle EBS environment and what it means for the move to OCI.", ["D01"])
    section(d, "1. Summary of findings", E)
    section(d, "2. Environment inventory (pre-filled from SOW Sec 4 — verify each value)", None, ["Item", "As stated in the SOW", "Verified value", "Evidence ID"],
            [("EBS release", "12.2.15", "", ""), ("APEX version", "24.2", "", ""), ("Database version", "19c", "", ""), ("Platform", "RHEL8", "", ""),
             ("Lifecycle environments", "5", "", ""), ("Cloning cadence", "Semi-annual", "", ""), ("Active modules", "Financials, SCM, Manufacturing, Projects", "", ""),
             ("Entry points", "2 — internal (employees) and external (suppliers), both HTTPS", "", ""),
             ("Users — employees / contractors", "14,000 total / 1,000 concurrent", "", ""), ("Users — trading partners", "5,000 total / 500 concurrent", "", ""),
             ("Database size", "~10 TB", "", "")], widths=(1.8, 2.4, 1.5, 0.9))
    section(d, "3. Server topology (from SOW Sec 4)", None, ["Role", "Count", "CPU", "Memory", "Notes"],
            [("Admin server", "1", "16", "64 GB", ""), ("Processing nodes", "8", "8 each", "32 GB each", "2 Concurrent Manager, 2 Forms, 2 internal web, 2 external web"),
             ("Developer node", "1", "8", "32 GB", ""), ("ORDS server", "1", "", "", "Apache and Tomcat"), ("Database node", "1", "96", "1.5 TB", "")], widths=(1.5, 0.6, 0.8, 1.0, 2.7))
    section(d, "4. Customizations and extensions (CEMLI)", None, ["ID", "Type", "Module", "Description", "Migration impact"])
    section(d, "5. Integrations and interfaces", "Non-EBS integrations are out of scope unless explicitly identified (SOW Sec 16).", ["Interface", "Direction", "Protocol", "Partner system", "In scope?"])
    section(d, "6. Performance baseline", None, ["Metric", "Current value", "Period", "Source"])
    section(d, "7. Operations today", None, ["Area", "Current practice", "Change on OCI"], [("Cloning", "Semi-annual", ""), ("Patching", "", ""), ("Backup", "", ""), ("Monitoring", "", ""), ("Disaster recovery", "", "")])
    section(d, "8. Migration considerations and risks", None, ["Component", "Consideration", "Risk ID", "Recommendation"])
    section(d, "9. Open questions", E)
    signoff(d, ["MSS Technical Lead (author)", "MSS QA Reviewer", "MSS PMO Service Lead", "XYZ Project Manager (accepts at G1)"])
    out.append((folders[1], "XYZ_D01_EBS_Current_Environment_Assessment.docx", d))
    # D02
    d = new_doc("D02", "Phase 1 — Assess", "APEX Application Assessment", "Inventory the APEX 24.2 applications that run with EBS and set how each one moves to OCI without redevelopment.", ["D02"])
    section(d, "1. Summary of findings", E)
    section(d, "2. Application inventory", None, ["App ID", "Name", "Purpose", "Users (internal / external)", "EBS schemas used", "Authentication", "Criticality"])
    section(d, "3. Web tier (ORDS, Apache, Tomcat)", "SOW Sec 4: one ORDS server running Apache and Tomcat. " + E)
    section(d, "4. Dependencies", None, ["Application", "Depends on", "Type", "Notes"])
    section(d, "5. Security and external access", E)
    section(d, "6. Migration approach per application", "Custom application redevelopment is out of scope (SOW Sec 16); record rehost steps and any configuration change only.", ["Application", "Approach", "Changes needed", "Test needed"])
    section(d, "7. Risks", None, ["Risk", "Impact", "Mitigation", "Risk ID"])
    signoff(d, ["MSS Technical Lead (author)", "MSS QA Reviewer", "MSS PMO Service Lead", "XYZ Project Manager (accepts at G1)"])
    out.append((folders[1], "XYZ_D02_APEX_Application_Assessment.docx", d))
    # D04
    d = new_doc("D04", "Phase 2 — Plan and design", "OCI Security, Licensing and Tooling Recommendations", "Recommend how the OCI environment meets FedRAMP Moderate, which licenses apply, and which tools XYZ should run, based on the D01 and D02 assessments.", ["D04"])
    section(d, "1. Security requirements (from SOW Sec 5, 9)", None, ["Requirement", "Source"],
            [("Minimum FedRAMP Moderate for all workloads; US Government regions only", "Sec 5, 9"), ("Encryption at rest and in transit", "Sec 5"),
             ("Azure AD / Entra ID identity federation and SSO", "Sec 5, 9"), ("Single tenancy; production and non-production separated", "Sec 5, 8"),
             ("Staff: US citizens; DOE L clearance preferred", "Sec 2, 9")], widths=(5.0, 1.5))
    section(d, "2. Control mapping", "Map each design response to the FedRAMP Moderate baseline (NIST SP 800-53 control families) from the public knowledge pack.",
            ["Requirement", "Control family", "Design response", "Evidence", "Owner"],
            [("Identity federation and SSO", "AC, IA", "", "", ""), ("Encryption in transit", "SC", "", "", ""), ("Encryption at rest", "SC", "", "", ""),
             ("Logging and monitoring", "AU, SI", "", "", ""), ("Boundary protection", "SC", "", "", ""), ("Change control", "CM", "", "", ""), ("Backup and recovery", "CP", "", "", "")])
    section(d, "3. Licensing position", None, ["Product", "Current entitlement", "Option on OCI", "Recommendation", "Cost effect"],
            [("Oracle E-Business Suite", "", "", "", ""), ("Oracle Database 19c and options", "", "", "", ""), ("APEX / ORDS", "", "", "", ""), ("OCI services", "", "", "", "")])
    section(d, "4. Tooling recommendations", None, ["Need", "Option", "Recommendation", "Owner"],
            [("EBS lifecycle management", "Oracle Cloud Manager for EBS (required by SOW Sec 3)", "", ""), ("Monitoring and alerting", "", "", ""), ("Backup", "", "", ""),
             ("Landing zone / infrastructure automation", "", "", ""), ("DR orchestration", "", "", "")])
    section(d, "5. Decisions needed from XYZ", None, ["Decision", "Options", "Recommended", "Decide by"])
    signoff(d, ["MSS Technical Lead (author)", "MSS Risk and Compliance Analyst", "MSS QA Reviewer", "XYZ Security (decides security)", "XYZ Project Manager (decides licensing, tooling)"])
    out.append((folders[2], "XYZ_D04_OCI_Security_Licensing_Tooling_Recommendations.docx", d))
    # D05
    d = new_doc("D05", "Phase 2 — Plan and design", "DR and High Availability Design Note", "Set recovery targets and the high availability and disaster recovery design for database and application tiers, Ashburn primary and Phoenix DR.", ["D05"])
    section(d, "1. Decision required first", "The SOW states Active-Active in Sec 5 and Active-Passive in Sec 6 and 11. Record XYZ's decision here before design continues.",
            ["Decision", "Chosen model", "Decided by", "Date"], [("DR model", "[Active-Active / Active-Passive]", "XYZ Technical Approver", "")])
    section(d, "2. Recovery targets", None, ["Tier / service", "RPO", "RTO", "Basis"], [("EBS database", "", "", ""), ("EBS application tier", "", "", ""), ("APEX / ORDS", "", "", "")])
    section(d, "3. High availability — database and application (SOW Sec 8)", E)
    section(d, "4. Disaster recovery — Phoenix region (SOW Sec 11)", E)
    section(d, "5. DR test approach", "Failover and DR testing in Phoenix is part of the test strategy (D11, SOW Sec 12). " + E)
    signoff(d, ["MSS Technical Lead (author)", "MSS QA Reviewer", "XYZ Technical Approver (approves at G2)"])
    out.append((folders[2], "XYZ_D05_DR_and_HA_Design_Note.docx", d))
    # D06
    d = new_doc("D06", "Phase 2 — Plan and design", "Target OCI Architecture Document", "Define the target OCI architecture for EBS and APEX. Every section carries a diagram and a narrative (SOW Sec 21).", ["D06"])
    section(d, "1. Requirements (from SOW Sec 5, 8–11)", None, ["Area", "Requirement"],
            [("OCI", "FedRAMP Moderate, US Government regions only"), ("Servers", "Sized for 2 entry points and the stated concurrent users"), ("Data residency", "Ashburn primary, Phoenix DR"),
             ("Encryption", "At rest and in transit"), ("Identity", "Azure AD / Entra ID SSO"), ("Network topology", "To be finalized during assessment"),
             ("Connectivity", "Site-to-site VPN (current), FastConnect (desired)"), ("Tenancy", "Single tenancy; production vs. non-production separation"),
             ("DR", "Model to be confirmed (Active-Active in Sec 5, Active-Passive in Sec 6 and 11)"), ("High availability", "Recommendations for database and application")], widths=(1.6, 4.9))
    for i, s in enumerate(["Landing zone and tenancy", "Network topology", "Connectivity — VPN now, FastConnect later", "Compute and sizing", "Database tier",
                           "Identity and access — Entra ID", "Data residency and DR — Ashburn and Phoenix", "High availability", "Warehouse data transfer — best practices",
                           "FedRAMP Moderate boundary"], 2):
        cm.h2(d, f"{i}. {s}")
        cm.para(d, "Diagram: [insert diagram]")
        cm.para(d, "Narrative: [Enter text]")
    section(d, "12. Design decisions and open items", None, ["#", "Decision / item", "Status", "Owner", "Date"])
    signoff(d, ["MSS Technical Lead (author)", "MSS QA Reviewer", "MSS PMO Service Lead", "XYZ Technical Approver (approves at G2)"])
    out.append((folders[2], "XYZ_D06_Target_OCI_Architecture_Document.docx", d))
    # D07
    d = new_doc("D07", "Phase 2 — Plan and design (run in Phase 4)", "Data Migration Validation Approach", "Define how XYZ proves the migrated data is complete and correct, in each mock cutover and at production cutover.", ["D07"])
    section(d, "1. Scope status", "The SOW asks \"Do we need data migration validation or data integrity checks?\" (Sec 6). Use this template only after XYZ confirms yes.",
            ["Question", "XYZ answer", "Date"], [("Is data validation in scope?", "", ""), ("Acceptance standard", "", "")])
    section(d, "2. Validation checks", None, ["Check", "Module", "Method", "Tolerance", "When", "Owner", "Signed off by"],
            [("Row counts for key tables", "All", "", "0 difference", "Mock 1, Mock 2, cutover", "", ""), ("Trial balance by ledger and period", "Financials", "", "", "", "", ""),
             ("Open payables and receivables", "Financials", "", "", "", "", ""), ("On-hand inventory quantities", "SCM, Manufacturing", "", "", "", "", ""),
             ("Project balances", "Projects", "", "", "", "", ""), ("Attachments and documents count", "All", "", "", "", "", ""), ("APEX application data", "APEX", "", "", "", "", ""),
             ("Users and responsibilities", "All", "", "", "", "", "")])
    section(d, "3. Evidence and results", E)
    signoff(d, ["MSS Technical Lead (author)", "XYZ Engineering and Operations", "XYZ Technical Approver"])
    out.append((folders[2], "XYZ_D07_Data_Migration_Validation_Approach.docx", d))
    # D08
    d = new_doc("D08", "Phase 3 — Stand up", "Oracle Cloud Manager Configuration Record", "Record how Oracle Cloud Manager for EBS is configured, who owns each credential, and how XYZ staff run it.", ["D08"])
    section(d, "1. Configuration", None, ["Setting area", "Value", "Set by", "Date", "Evidence"],
            [("Cloud Manager version", "", "", "", ""), ("Compartment", "", "", "", ""), ("Network / subnet", "", "", "", ""), ("Administrator users and roles", "", "", "", ""),
             ("Credential ownership", "XYZ", "", "", ""), ("Environments registered", "", "", "", ""), ("Backup storage", "", "", "", ""), ("Provisioning templates", "", "", "", ""),
             ("Cloning templates", "", "", "", ""), ("Patching approach", "", "", "", "")])
    section(d, "2. Runbooks", None, ["Task", "Runbook", "Tested on", "Result"], [("Provision environment", "", "", ""), ("Clone environment", "", "", ""), ("Apply patch", "", "", ""), ("Back up and restore", "", "", "")])
    section(d, "3. Training delivered (D18)", "Link to the training record (XYZ_3.6_2). " + E)
    signoff(d, ["MSS Technical Lead (author)", "XYZ Engineering and Operations", "XYZ Technical Approver"])
    out.append((folders[3], "XYZ_D08_Oracle_Cloud_Manager_Configuration_Record.docx", d))
    # D11
    d = new_doc("D11", "Phase 4 — Control and cutover", "Test Strategy", "Set how XYZ proves the OCI environment works, performs, recovers and complies before go / no-go (SOW Sec 7, 12).", ["D11"])
    section(d, "1. Test types", None, ["Type", "Objective", "Environment", "Entry", "Exit", "Owner"],
            [("Functional", "Business processes work by module: Financials, SCM, Manufacturing, Projects", "Env 2 / Env 3", "Build wave complete", "No open critical defects", ""),
             ("Integration and entry points", "Internal and external HTTPS entry points and APEX work", "Env 3", "", "", ""),
             ("Performance and load", "Meet 1,000 employee and 500 trading-partner concurrent users", "Env 4", "", "Agreed response times met", ""),
             ("Failover and DR", "Fail over to Phoenix and back within RTO / RPO", "DR", "D05 approved", "DR test passed", ""),
             ("Security and compliance", "FedRAMP Moderate controls and Entra ID SSO", "Env 3 / Env 4", "D04 approved", "No open high findings", ""),
             ("Data validation (D07)", "Data complete and correct", "Env 4", "D07 approved", "All checks within tolerance", ""),
             ("Cutover rehearsal", "Runbook timings and rollback proven", "Env 4", "Test exit", "Within window", "")], widths=(1.2, 1.9, 0.9, 0.9, 1.1, 0.6))
    section(d, "2. Defect severity and exit criteria", None, ["Severity", "Definition", "Allowed at exit"], [("Critical", "", "0"), ("High", "", "0 without XYZ waiver"), ("Medium", "", ""), ("Low", "", "")])
    section(d, "3. Schedule", "Testing runs March–May 2027; mock cutovers May–June 2027 (see roadmap). " + E)
    section(d, "4. Roles", "MSS Technical Lead owns the strategy; XYZ Engineering and Operations execute or support per flag 4; XYZ Technical Approver approves test exit.")
    section(d, "5. Traceability", "Every test links to a requirement in the RTM (XYZ_2.6_6).")
    signoff(d, ["MSS Technical Lead (author)", "MSS QA Reviewer", "XYZ Technical Approver (approves strategy and test exit)"])
    out.append((folders[4], "XYZ_D11_Test_Strategy.docx", d))
    return out


def readme(files_by_folder):
    d = cm.blank_doc(bd.BASE_LANDSCAPE, "XYZ — EBS-to-OCI Migration Engagement  |  00 Folder Index", landscape=True)
    cm.label(d, "Folder index  |  Generated from SOW 001SOW (05-17)")
    cm.title(d, "XYZ EBS-OCI Migration Engagement — Folder Index")
    cm.para(d, "What the MSS PMO Assistant produced from the uploaded SOW, in the order it runs: roadmap, SDLC, lifecycle diagram, phase details with roles, SLA matrix, then every template for Phases 1–5. Master templates in the Stage folders were copied, renamed with an XYZ_ prefix and pre-filled; the masters themselves are unchanged.")
    cm.para(d, C.ASSUMPTION, size=9, italic=True, color=cm.GREY)
    rows = []
    for folder, items in files_by_folder:
        for f, what in items:
            rows.append((folder, f, what))
    cm.table(d, ["Folder", "File", "What it is"], rows, widths=(2.2, 4.4, 3.0), size=8.5)
    cm.doc_control(d, "[PMO Service Lead]")
    d.save(os.path.join(OUT, "00_README_Folder_Index.docx"))


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OV)
    folders = {p["num"]: os.path.join(OUT, p["folder"]) for p in C.PHASES}
    for f in folders.values():
        os.makedirs(f)
    index = []
    ov = []
    for fn, b, what in [("XYZ_01_Engagement_Roadmap.docx", bd.roadmap, "Roadmap (step 1)"), ("XYZ_02_Hybrid_SDLC.docx", bd.sdlc, "SDLC (step 2)"),
                        ("XYZ_03_Lifecycle_Management_Diagram.docx", bd.lifecycle, "Lifecycle management diagram (step 3)"),
                        ("XYZ_04_Phase_Details_Directions_and_RACI.docx", bd.phase_details, "Phase 1–5 details, directions, roles and RACI (step 4)"),
                        ("XYZ_05_SLA_Matrix.xlsx", bd.sla_matrix, "SLA matrix, severity table, monthly measurement (step 5)"),
                        ("XYZ_06_Obligations_Register_and_Traceability.xlsx", bd.register, "Obligations register, flags, kickoff questions")]:
        made = b(C, OV, fn)
        for m in made:
            ov.append((m, what + (" — image" if m.endswith(".png") else "")))
    index.append(("00 Engagement Overview", ov))
    techs = tech_templates(folders)
    for p in C.PHASES:
        items = []
        for src in C.COPIES[p["num"]]:
            dst = os.path.join(folders[p["num"]], "XYZ_" + src)
            prefill(src, dst)
            ids = deliverables_for("XYZ_" + src)
            items.append(("XYZ_" + src, "Copy of master " + src.split("_")[0] + (f" — {', '.join(o[0] for o in ids)}" if ids else "")))
        for fol, fn, d in techs:
            if fol == folders[p["num"]]:
                d.save(os.path.join(fol, fn))
                items.append((fn, "New template for this SOW — " + fn.split("_")[1]))
        index.append((p["folder"], sorted(items)))
    readme(index)
    n = sum(len(i[1]) for i in index) + 1
    print("files:", n)


if __name__ == "__main__":
    main()


def fix_footers():
    for root, _, files in os.walk(OUT):
        for f in files:
            if f.endswith(".docx"):
                p = os.path.join(root, f)
                d = docx.Document(p)
                ch = False
                for s in d.sections:
                    for para in s.footer.paragraphs:
                        for r in para.runs:
                            if "[Handling marking per agency policy]" in r.text:
                                r.text = r.text.replace("[Handling marking per agency policy]", "[Handling marking per XYZ policy]")
                                ch = True
                if ch:
                    d.save(p)


if __name__ == "__main__":
    fix_footers()
