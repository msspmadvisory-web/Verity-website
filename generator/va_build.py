"""Builds the VA EHRM IDIQ oversight engagement folder. Masters are only read."""
import os, shutil, docx
import common as cm
import builders as bd
import va_data as C
from xyz_build import set_cell, section, signoff

OUT = "/home/claude/out/VA EHRM IDIQ Oversight Engagement"
OV = os.path.join(OUT, "00 Engagement Overview")
ROLE = {r[0]: r[1] for r in C.ROLES}
NOTE = ("Agency-side oversight: in this template, 'vendor' or 'contractor' means the EHRM IDIQ contractor (Oracle Health / Cerner). "
        "MSS prepares evidence; the COR, CO and VA EHRM IO decide.")


def obl_for(fname):
    return [o for o in C.OBL if fname in o[6]]


def prefill(src, dst):
    d = docx.Document(cm.master(src))
    s = d.sections[0]
    for p in s.header.paragraphs:
        for r in p.runs:
            r.text = r.text.replace("[Agency name]", "VA EHRM IO")
    for p in s.footer.paragraphs:
        for r in p.runs:
            r.text = r.text.replace("[Handling marking per agency policy]", "[Handling marking per VA policy]")
    ids = obl_for("VA_" + src)
    owner = ROLE[ids[0][7]] if ids else "PMO Service Lead"
    purpose = next((p for p in d.paragraphs if p.text.startswith("Purpose")), d.paragraphs[min(2, len(d.paragraphs) - 1)])
    newp = d.add_paragraph()
    txt = f"VA engagement: {C.SOW}. "
    if ids:
        txt += "Tracks contractor obligation " + "; ".join(f"{o[0]} (PWS {o[2]})" for o in ids) + f". MSS owner: {owner}. "
    cm.run(newp, txt + NOTE, 9, italic=True, color=cm.GREY)
    purpose._p.addnext(newp._p)
    for p in d.paragraphs:
        for r in p.runs:
            if "Owner [Name]" in r.text:
                r.text = r.text.replace("Owner [Name]", f"Owner {owner}")
    for t in d.tables[:2]:
        if len(t.columns) != 2:
            continue
        for row in t.rows:
            k = row.cells[0].text.strip().lower()
            v = row.cells[1].text.strip()
            if v and v != "[Enter text]":
                continue
            if k.startswith(("agency", "customer", "organization")):
                set_cell(row.cells[1], C.CUSTOMER)
            elif k.startswith("contract"):
                set_cell(row.cells[1], C.SOW)
            elif k.startswith(("project", "investment", "program", "engagement")):
                set_cell(row.cells[1], C.PROJECT)
            elif k.startswith("prepared by"):
                set_cell(row.cells[1], "MSS " + owner)
    T = d.tables
    if src.startswith("4.4_1"):
        rt = T[0]
        for i, r in enumerate(C.RISKS, 1):
            if i >= len(rt.rows):
                rt.add_row()
            vals = [r[0], r[1], "EHRM IDIQ", r[2], str(r[3]), str(r[4]), str(r[3] * r[4]), r[5], r[6], r[7], "", "Open"]
            for c, v in enumerate(vals):
                set_cell(rt.rows[i].cells[c], v, 8.5)
    elif src.startswith("4.4_3"):
        for i, r in enumerate(C.DEPENDENCIES, 1):
            for c, v in enumerate([r[0], r[1], r[2], r[3], r[4], "Not started", r[5], r[6], ""]):
                set_cell(T[0].rows[i].cells[c], v, 8.5)
    elif src.startswith("1.1_2"):
        at = next(t for t in T if t.rows[0].cells[0].text.startswith("Tool"))
        vals = ["MSS PMO Assistant (local package) on VA infrastructure with a VA-approved open-weight model; no outbound calls",
                "PWS / TO extraction; report completeness checks; SLA recalculation support; drafting review findings and minutes",
                "PWS, task orders, contractor reports and deliverables held in VA systems; public knowledge pack",
                "Any copy outside the VA boundary; PHI / PII; contractor proprietary data beyond what the TO allows",
                "[VA ISSO / AO — name / date]"]
        for c, v in enumerate(vals):
            set_cell(at.rows[1].cells[c], v, 8.5)
    elif src.startswith("1.1_4"):
        mt = next((t for t in T if t.rows[0].cells[0].text.startswith("Milestone")), None)
        if mt:
            for i, m in enumerate(C.MILESTONE_TABLE[:len(mt.rows) - 1], 1):
                set_cell(mt.rows[i].cells[0], f"{m[0]} {m[1]}")
                set_cell(mt.rows[i].cells[1], m[2])
    d.save(dst)


def new_doc(code, phase_label, name, purpose, refs, landscape=False):
    d = cm.blank_doc(bd.BASE_LANDSCAPE if landscape else bd.BASE_PORTRAIT, f"VA EHRM IO — EHRM IDIQ Oversight PMO  |  {code} {name}", landscape=landscape)
    cm.label(d, f"Template {code}  |  {phase_label}  |  New for this PWS (not in the master library)")
    cm.title(d, name)
    cm.para(d, purpose, bold_lead="Purpose: ")
    cm.kv_table(d, [("Customer", C.CUSTOMER), ("Contract", C.SOW), ("Task order", "[TO number]"), ("Period reviewed", "[Month YYYY]"),
                    ("PWS basis", refs), ("Prepared by / decides", "MSS Oversight Analyst / " + ("Contracting Officer" if "9.6.1.6" in refs else "Task Order COR"))],
                widths=(1.8, 4.8) if not landscape else (1.8, 7.5))
    return d


def tech(folders):
    out = []
    # N01 monthly progress report review
    d = new_doc("N01", "Phase 4 — Monthly oversight", "Monthly Progress Report Review Checklist",
                "Check the contractor's Monthly Progress Report (and GFE and manpower reports) against PWS 9.6.1.1–9.6.1.3 and send deficiencies to the COR within 3 business days.", "PWS 9.6.1.1, 9.6.1.2, 9.6.1.3, 5.6 k")
    items = ["TO summary", "Performance metrics", "TO schedule", "Major Program VIP compliance", "Critical items for Government review", "Accomplishments",
             "ICT deliverables with Section 508 conformance status", "Significant open issues, risks and mitigation", "Issues closed", "Meetings completed", "Projected meetings",
             "First-tier subcontractor performance", "Projected activities next period", "Explanation if period over one month", "Invoice / receiving report submitted",
             "Milestone payment schedule", "[Item 17 — blank in PWS; confirm with CO]", "Automated bill of materials (database format)"]
    section(d, "1. Receipt", None, ["Report", "Due", "Received", "On time?"], [("Monthly Progress Report", "15th", "", ""), ("Status of GFE Report", "15th", "", ""), ("Personnel Contractor Manpower Report (Excel)", "15th", "", "")])
    section(d, "2. Monthly Progress Report — required content (PWS 9.6.1.1 A)", None, ["#", "Required item", "Present (Y/N)", "Finding"], [(i + 1, t, "", "") for i, t in enumerate(items)], widths=(0.4, 3.4, 1.0, 1.8))
    section(d, "3. General and cumulative performance (9.6.1.1 B–C)", None, ["Item", "Reported value", "Cross-check source", "Finding"],
            [("Government meetings this period", "", "", ""), ("Total dollars awarded to date (ceiling)", "", "", ""), ("Total invoiced by fiscal year and since award", "", "", ""), ("Schedule performance to plan", "", "IMS / release schedule", "")])
    section(d, "4. Site results (5.6 k)", None, ["Site", "Competency pass rate", "Satisfaction summary", "Finding"])
    section(d, "5. Deficiencies sent to the COR", None, ["#", "Deficiency", "PWS ref", "Sent on", "Contractor response due"])
    signoff(d, ["MSS Oversight Analyst (preparer)", "MSS PMO Service Lead (release)", "Task Order COR (decides)"])
    out.append((4, "VA_N01_Monthly_Progress_Report_Review_Checklist.docx", d))
    # N02 DMP review
    d = new_doc("N02", "Phase 2 / 4", "Data Migration Plan Review Checklist", "Check the contractor's Data Migration Plan against every element PWS 5.1 requires before the COR decides.", "PWS 5.1 Data Migration Planning a–e")
    dmp = [("a", "Implementation sequence and priorities, data quality, volumes, ETL strategy for EHRM and Population Health"), ("a.i", "Ingestion and extraction, storage, access, conversion, security, retention and disposal"),
           ("a.ii", "Key clinical, administrative and financial VistA data viewable and actionable"), ("a.iii", "Validation of VistA legacy data migrated to HealtheIntent and Millennium"),
           ("a.iv", "Migration of still-actionable data while keeping it actionable"), ("a.v.1", "Data integration (VA to contractor)"), ("a.v.2", "Data continuity (legacy integration)"),
           ("a.v.3", "Data syndication (contractor to VA and partners)"), ("b", "Ingestion mechanism and terminology mapping to standards"), ("c", "Initial and incremental loads, batch and near real-time"),
           ("d", "External apps using HealtheIntent as a data source"), ("e", "Joint VA / DoD / contractor Data Governance Board"), ("—", "Archival VistA instance strategy after migration")]
    section(d, "1. Required content", None, ["PWS 5.1 item", "Requirement", "Addressed (Y/N)", "Finding"], [(a, b, "", "") for a, b in dmp], widths=(0.7, 3.4, 1.0, 1.5))
    section(d, "2. Recommendation to the COR", "[Accept / accept with comments / reject — with reasons]")
    signoff(d, ["MSS Oversight Analyst", "MSS QA Reviewer", "Task Order COR (decides)"])
    out.append((2, "VA_N02_Data_Migration_Plan_Review_Checklist.docx", d))
    # N05 transition plan review
    d = new_doc("N05", "Phase 5 — Improve and transition", "Contractor Transition Plan Review Checklist", "Check the contractor's 90-day outgoing Transition Plan against PWS 5.13 before the VA PM approves it.", "PWS 5.13; FAR 52.237-3")
    tp = ["Coordination with Government representatives", "Review, evaluation and transition of current support services", "Historic and EHRM data in a structured format to VA or new contractor",
          "Transition of all accounts", "Disposition of contractor-purchased Government-owned assets", "Transfer of GFE and GFI; GFE inventory help", "Turn-in of keys, ID / access cards and security codes",
          "Training program and transfer date for each division of work", "Experienced staff during phase-in / phase-out", "Bi-weekly level-of-effort status to VA PM and COR"]
    section(d, "1. Required content", None, ["#", "Requirement (PWS 5.13)", "Addressed (Y/N)", "Finding"], [(i + 1, t, "", "") for i, t in enumerate(tp)], widths=(0.4, 3.6, 1.0, 1.6))
    section(d, "2. Recommendation to the VA PM", "[Approve / approve with comments / return]")
    signoff(d, ["MSS Oversight Analyst", "MSS PMO Service Lead", "VA PM (approves)"])
    out.append((5, "VA_N05_Transition_Plan_Review_Checklist.docx", d))
    return out


def xlsx_tools(folders):
    from openpyxl import Workbook
    # N03 wave and site readiness tracker
    wb = Workbook()
    ws = wb.active
    hdr = ["Wave", "Site (VAMC / clinic)", "Executive brief", "Current state + infra checklist", "Future state / FSV", "Joint Master Test", "Training + competency",
           "Mock go-live", "GLRA", "Open GLRA risks", "Go / no-go decision (VA)", "Go-live date", "Post-go-live status", "Notes"]
    r0 = bd._sheet(ws, "Site Readiness", hdr, [["[Wave]", "[Site]"] + [""] * 12 for _ in range(12)], [8, 26, 12, 16, 14, 13, 14, 12, 10, 12, 16, 12, 16, 30],
                   note="One row per site. Event dates from the EHRM IO wave schedule (PWS 5.6). Status values: Planned, Done, Gap. VA site leadership and EHRM IO decide go / no-go.")
    from openpyxl.worksheet.datavalidation import DataValidation
    dv = DataValidation(type="list", formula1='"Planned,Done,Gap,N/A"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"C{r0+1}:I{r0+12}")
    ws2 = wb.create_sheet()
    bd._sheet(ws2, "Checkpoint Evidence", ["Checkpoint", "Evidence MSS checks", "PWS ref"],
              [(e[1], e[2] + " — " + e[4], "5.6") for e in C.ENVIRONMENTS], [16, 70, 10])
    wb.save(os.path.join(folders[4], "VA_N03_Wave_and_Site_Deployment_Readiness_Tracker.xlsx"))
    # N04 SLA verification worksheet
    wb = Workbook()
    ws = wb.active
    hdr = ["Measure (PWS 9.6.1.6)", "H.8 target", "Contractor-reported", "MSS recomputed", "Variance", "Data source", "Credit per H.8 ($)", "Finding", "CO decision"]
    rows = [("A. User interruptions — p99", "", "", "", "", "", "", "", ""), ("A. User interruptions — p90", "", "", "", "", "", "", "", ""), ("A. User interruptions — p50", "", "", "", "", "", "", "", ""),
            ("B. Outage-free time", "", "", "", "", "", "", "", ""), ("C. PD/IF incident-free time", "", "", "", "", "", "", "", ""), ("D. System availability", "", "", "", "", "", "", "", ""),
            ("E. Responsiveness of API calls", "", "", "", "", "", "", "", ""), ("F. Tickets — critical", "", "", "", "", "", "", "", ""), ("F. Tickets — high", "", "", "", "", "", "", "", ""),
            ("F. Tickets — moderate", "", "", "", "", "", "", "", ""), ("F. Tickets — minor", "", "", "", "", "", "", "", ""), ("G. Joint HIE and IZ Gateway", "", "", "", "", "", "", "", "")]
    r0 = bd._sheet(ws, "SLA Verification", hdr, rows, [32, 14, 16, 16, 12, 26, 16, 34, 18],
                   note="Report due by the 20th (PWS 9.6.1.6). Targets and credits come from IDIQ Section H.8. MSS recomputes; the Contracting Officer decides credits.")
    for i in range(len(rows)):
        r = r0 + 1 + i
        ws.cell(row=r, column=5, value=f'=IF(AND(ISNUMBER(C{r}),ISNUMBER(D{r})),D{r}-C{r},"")')
    wb.save(os.path.join(folders[4], "VA_N04_SLA_SLO_Independent_Verification_Worksheet.xlsx"))
    return ["VA_N03_Wave_and_Site_Deployment_Readiness_Tracker.xlsx", "VA_N04_SLA_SLO_Independent_Verification_Worksheet.xlsx"]


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OV)
    folders = {p["num"]: os.path.join(OUT, p["folder"]) for p in C.PHASES}
    for f in folders.values():
        os.makedirs(f)
    index, ov = [], []
    for fn, b, what in [("VA_01_Engagement_Roadmap.docx", bd.roadmap, "Roadmap (step 1)"), ("VA_02_Site_Deployment_Lifecycle_SDLC.docx", bd.sdlc, "SDLC — site deployment lifecycle (step 2)"),
                        ("VA_03_Lifecycle_Management_Diagram.docx", bd.lifecycle, "Lifecycle management diagram (step 3)"),
                        ("VA_04_Phase_Details_Directions_and_RACI.docx", bd.phase_details, "Phase 1–5 details, directions, roles and RACI (step 4)"),
                        ("VA_05_SLA_Matrix.xlsx", bd.sla_matrix, "SLA matrix: contractor measures to verify + MSS service levels (step 5)"),
                        ("VA_06_Obligations_Register_and_Traceability.xlsx", bd.register, "Contractor obligations register, flags, kickoff questions")]:
        for m in b(C, OV, fn):
            ov.append((m, what + (" — image" if m.endswith(".png") else "")))
    index.append(("00 Engagement Overview", ov))
    techs = tech(folders)
    xl = xlsx_tools(folders)
    for p in C.PHASES:
        items = []
        for src in C.COPIES[p["num"]]:
            prefill(src, os.path.join(folders[p["num"]], "VA_" + src))
            ids = obl_for("VA_" + src)
            items.append(("VA_" + src, "Copy of master " + src.split("_")[0] + (f" — {', '.join(o[0] for o in ids)}" if ids else "")))
        for n, fn, d in techs:
            if n == p["num"]:
                d.save(os.path.join(folders[n], fn))
                items.append((fn, "New template for this PWS"))
        if p["num"] == 4:
            items += [(x, "New tracker for this PWS") for x in xl]
        index.append((p["folder"], sorted(items)))
    d = cm.blank_doc(bd.BASE_LANDSCAPE, "VA EHRM IO — EHRM IDIQ Oversight PMO  |  00 Folder Index", landscape=True)
    cm.label(d, "Folder index  |  Generated from VA EHRM IDIQ PWS (Mod P00008)")
    cm.title(d, "VA EHRM IDIQ Oversight Engagement — Folder Index")
    cm.para(d, "What the MSS PMO Assistant produced from the uploaded PWS: roadmap, site deployment lifecycle, lifecycle diagram, phase details with roles, SLA matrix, obligations register, then the templates for Phases 1–5. Master templates were copied and renamed with a VA_ prefix; the masters are unchanged.")
    cm.para(d, C.ASSUMPTION, size=9, italic=True, color=cm.GREY)
    cm.table(d, ["Folder", "File", "What it is"], [(f, a, b) for f, its in index for a, b in its], widths=(2.2, 4.4, 3.0), size=8.5)
    d.save(os.path.join(OUT, "00_README_Folder_Index.docx"))
    for root, _, fs in os.walk(OUT):
        for f in fs:
            if f.endswith(".docx"):
                pth = os.path.join(root, f)
                dd = docx.Document(pth)
                ch = False
                for s in dd.sections:
                    for para in s.footer.paragraphs:
                        for r in para.runs:
                            if "per agency policy" in r.text:
                                r.text = r.text.replace("per agency policy", "per VA policy"); ch = True
                if ch:
                    dd.save(pth)
    print("files:", sum(len(i[1]) for i in index) + 1)


if __name__ == "__main__":
    main()
