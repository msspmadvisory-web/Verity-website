"""Builds the SOW-driven outputs (roadmap, SDLC, lifecycle, phase details, SLA matrix, register)."""
import os, datetime as dt
from docx.shared import Pt, Inches
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter
import common as cm
import diagrams as dg

BASE_PORTRAIT = "2.6_3_Project_Management_Plan.docx"
BASE_LANDSCAPE = "0.9_1_Obligations_and_Deliverables_Register.docx"


def _hdr(C, name):
    return f"{C.SHORT} — {C.HEADER_SCOPE}  |  {name}"


def _intro(d, C, code, name, purpose):
    cm.label(d, f"{code}  |  {C.LABEL_SCOPE}")
    cm.title(d, name)
    cm.para(d, purpose, bold_lead="Purpose: ")
    cm.kv_table(d, [("Customer", C.CUSTOMER), ("Contract / SOW", C.SOW), ("Project", C.PROJECT), ("Generated", C.GENERATED)],
                widths=(1.6, 5.0) if d.sections[0].page_width < 9000000 else (1.8, 7.0))


# ------------------------------------------------------------------ 01 roadmap
def roadmap(C, outdir, fname):
    png = os.path.join(outdir, fname.replace(".docx", ".png"))
    dg.roadmap(png, C.ROWS, C.MILESTONES, C.BLACKOUTS, C.RM_XMIN, C.RM_XMAX, C.RM_TITLE, C.RM_SUB, getattr(C, 'RM_REL', None))
    d = cm.blank_doc(BASE_LANDSCAPE, _hdr(C, "01 Engagement Roadmap"), landscape=True)
    _intro(d, C, "Output 01", "Engagement Roadmap", "One-page view of phases, work streams, gates and the fixed dates the SOW sets. Generated first after SOW upload; the IMS (D09) carries the detail.")
    cm.picture(d, png, 9.0)
    cm.para(d, C.ASSUMPTION, size=9, italic=True, color=cm.GREY)
    cm.h2(d, "Milestones and gates")
    cm.table(d, ["ID", "Milestone", "Date", "Deliverables", "Approver", "SOW ref"], C.MILESTONE_TABLE, widths=(0.5, 4.2, 1.4, 1.2, 1.2, 0.8))
    cm.h2(d, "Scheduling rules applied")
    cm.bullets(d, C.RM_RULES)
    cm.doc_control(d, "[PMO Service Lead]")
    d.save(os.path.join(outdir, fname))
    return [fname, os.path.basename(png)]


# ------------------------------------------------------------------ 02 SDLC
def sdlc(C, outdir, fname):
    png = os.path.join(outdir, fname.replace(".docx", ".png"))
    dg.sdlc(png, C.SDLC_STAGES, C.SDLC_TITLE, C.SDLC_SUB, 3, 4, C.SDLC_LOOP, C.SDLC_NOTE)
    d = cm.blank_doc(BASE_LANDSCAPE, _hdr(C, "02 Hybrid SDLC"), landscape=True)
    _intro(d, C, "Output 02", "Hybrid SDLC", C.SDLC_PURPOSE)
    cm.picture(d, png, 9.0)
    cm.h2(d, "How the method works")
    cm.bullets(d, C.SDLC_METHOD)
    cm.h2(d, "SDLC stages")
    cm.table(d, ["Stage", "Objective", "Key activities", "Entry criteria", "Exit criteria / quality gate", "Artifacts", "PMO phase"], C.SDLC_TABLE,
             widths=(1.1, 1.3, 2.6, 1.2, 1.5, 0.9, 0.6), size=8.5, first_col_bold=True)
    cm.h2(d, C.ENV_HEADING)
    cm.table(d, ["Order", "Environment", "Purpose", "Built in", "Tests before promotion"], C.ENVIRONMENTS, widths=(0.6, 2.8, 2.6, 1.3, 2.0))
    cm.h2(d, "Quality and change controls")
    cm.bullets(d, C.SDLC_CONTROLS)
    cm.doc_control(d, "[Technical Lead]")
    d.save(os.path.join(outdir, fname))
    return [fname, os.path.basename(png)]


# ------------------------------------------------------------------ 03 lifecycle management
def lifecycle(C, outdir, fname):
    png = os.path.join(outdir, fname.replace(".docx", ".png"))
    dg.lifecycle(png, C.LC_TITLE, C.LC_SUB, C.LC_INTAKE, C.LC_PHASES, C.LC_GATES, C.LC_CADENCE, C.HITL, C.LC_FOOTER)
    d = cm.blank_doc(BASE_LANDSCAPE, _hdr(C, "03 Lifecycle Management Diagram"), landscape=True)
    _intro(d, C, "Output 03", "Lifecycle Management Diagram", "How the engagement is managed end to end: intake, five gated phases, the governance cadence that runs throughout, and the human-in-the-loop control on every AI-assisted output.")
    cm.picture(d, png, 9.0)
    cm.h2(d, "Gates")
    cm.table(d, ["Gate", "Decision", "Approver", "Evidence required"], C.GATE_TABLE, widths=(0.6, 2.4, 2.0, 4.5))
    cm.h2(d, "Governance cadence")
    cm.table(d, ["Forum / report", "Frequency", "Owner", "Audience", "Template"], C.CADENCE_TABLE, widths=(2.4, 1.4, 1.6, 2.0, 2.2))
    cm.doc_control(d, "[PMO Service Lead]")
    d.save(os.path.join(outdir, fname))
    return [fname, os.path.basename(png)]


# ------------------------------------------------------------------ 04 phase details + RACI
def _raci_rows(raci, codes):
    out = []
    for act, spec in raci:
        m = dict(x.split(":") for x in spec.split())
        out.append([act] + [m.get(c, "") for c in codes])
    return out


def phase_details(C, outdir, fname):
    d = cm.blank_doc(BASE_LANDSCAPE, _hdr(C, "04 Phase Details, Directions and Roles"), landscape=True)
    _intro(d, C, "Output 04", "Phase Details, Directions and Roles", "What happens in each phase, step by step: how to do it, where the local AI helps, who checks it, which file it produces, and who is responsible, accountable, consulted, informed or decides.")
    cm.h2(d, "Roles and responsibilities")
    cm.table(d, ["Code", "Role", "Organization", "Responsibilities"], [(r[0], r[1], r[2], r[3]) for r in C.ROLES], widths=(0.5, 2.8, 0.9, 5.4), first_col_bold=True)
    cm.para(d, C.ROLE_NOTE, size=9, italic=True, color=cm.GREY)
    cm.para(d, C.RACI_KEY, size=9, color=cm.GREY)
    codes = [r[0] for r in C.ROLES]
    for ph in C.PHASES:
        cm.page_break(d)
        cm.label(d, f"Phase {ph['num']}  |  {ph['window']}")
        cm.title(d, f"Phase {ph['num']} — {ph['name']}")
        cm.para(d, ph["purpose"], bold_lead="Purpose: ")
        cm.kv_table(d, [("Entry criteria", "; ".join(ph["entry"])), ("Exit criteria", "; ".join(ph["exit"])),
                        ("Exit gate", f"{ph['gate'][0]} — {ph['gate'][1]}  (decides: {ph['gate'][2]})"),
                        ("Folder", f"{C.FOLDER_HINT}{ph['folder']}")], widths=(1.6, 7.9))
        cm.h3(d, "Steps and directions")
        cm.table(d, ["Step", "When", "Directions", "AI assist (local)", "Human check", "Output / file"],
                 [(f"{s[0]} {s[1]}", s[2], s[3], s[4], s[5], s[6]) for s in ph["steps"]],
                 widths=(1.4, 0.8, 3.6, 1.5, 1.3, 1.3), size=8.5, first_col_bold=True)
        cm.h3(d, "RACI")
        cm.table(d, ["Activity"] + codes, _raci_rows(ph["raci"], codes),
                 widths=[2.4] + [round(7.1 / len(codes), 3)] * len(codes), size=8, first_col_bold=True)
    cm.doc_control(d, "[PMO Service Lead]")
    d.save(os.path.join(outdir, fname))
    return [fname]


# ------------------------------------------------------------------ excel helpers
THIN = Side(style="thin", color="A6B3C2")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
HFILL = PatternFill("solid", fgColor="1F3864")
ZFILL = PatternFill("solid", fgColor="F2F5F9")


def _sheet(ws, title, header, rows, widths, note=None):
    ws.title = title
    r0 = 1
    if note:
        ws.cell(row=1, column=1, value=note).font = Font(name="Calibri", italic=True, size=9, color="444F5A")
        ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(header))
        ws.row_dimensions[1].height = 30
        ws.cell(row=1, column=1).alignment = Alignment(wrap_text=True, vertical="top")
        r0 = 2
    for i, h in enumerate(header, 1):
        c = ws.cell(row=r0, column=i, value=h)
        c.font = Font(name="Calibri", bold=True, color="FFFFFF", size=10)
        c.fill = HFILL
        c.alignment = Alignment(wrap_text=True, vertical="center")
        c.border = BORDER
    for ri, row in enumerate(rows):
        for ci, v in enumerate(row, 1):
            c = ws.cell(row=r0 + 1 + ri, column=ci, value=v)
            c.font = Font(name="Calibri", size=10)
            c.alignment = Alignment(wrap_text=True, vertical="top")
            c.border = BORDER
            if ri % 2 == 1:
                c.fill = ZFILL
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = ws.cell(row=r0 + 1, column=2)
    ws.auto_filter.ref = f"A{r0}:{get_column_letter(len(header))}{r0 + max(len(rows), 1)}"
    return r0


def sla_matrix(C, outdir, fname):
    wb = Workbook()
    ws = wb.active
    hdr = ["SLA ID", "Service area", "Service level", "Target", "How measured", "Frequency", "Data source / template", "MSS responsible", "Approver", "If missed", "SOW ref", "Status"]
    r0 = _sheet(ws, "SLA Matrix", hdr, C.SLAS, [8, 18, 44, 14, 32, 12, 30, 16, 16, 34, 9, 12], note=C.SLA_NOTE)
    dv = DataValidation(type="list", formula1='"Proposed,Agreed,Active,Verify,Retired"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"L{r0+1}:L{r0+len(C.SLAS)}")
    ws2 = wb.create_sheet()
    _sheet(ws2, "Severity and Escalation", ["Severity", "Definition", "Acknowledge", "Update frequency", "Escalate to", "Example"], C.SEVERITY, [10, 46, 14, 18, 30, 40])
    ws3 = wb.create_sheet()
    months = C.SLA_MONTHS
    hdr3 = ["SLA ID", "Target"] + months + ["Period compliance"]
    rows3 = []
    for i, s in enumerate(C.SLAS):
        rows3.append([s[0], s[3]] + [""] * len(months) + [""])
    r = _sheet(ws3, "Monthly Measurement", hdr3, rows3, [8, 14] + [9] * len(months) + [16],
               note="Enter Met / Missed each month (or the measured %). Period compliance counts months marked Met.")
    for i in range(len(rows3)):
        row = r + 1 + i
        first, last = get_column_letter(3), get_column_letter(2 + len(months))
        ws3.cell(row=row, column=3 + len(months), value=f'=IFERROR(COUNTIF({first}{row}:{last}{row},"Met")/COUNTA({first}{row}:{last}{row}),"")').number_format = "0%"
    dv3 = DataValidation(type="list", formula1='"Met,Missed,N/A"', allow_blank=True)
    ws3.add_data_validation(dv3)
    dv3.add(f"C{r+1}:{get_column_letter(2+len(months))}{r+len(rows3)}")
    wb.save(os.path.join(outdir, fname))
    return [fname]


def register(C, outdir, fname):
    wb = Workbook()
    ws = wb.active
    hdr = ["ID", "Obligation / deliverable", "SOW ref", "Format", "Due / frequency", "Phase", "Template / file", "MSS owner", "Acceptance", "Status"]
    rows = [(o[0], o[1], o[2], o[3], o[4], o[5], o[6], o[7], C.ACCEPT_DEFAULT, "Not started") for o in C.OBL]
    r0 = _sheet(ws, "Obligations Register", hdr, rows, [7, 50, 10, 16, 26, 7, 52, 10, 34, 13], note=C.REG_NOTE)
    dv = DataValidation(type="list", formula1='"Not started,In progress,Submitted,In XYZ review,Accepted,On hold"' if C.SHORT == "XYZ" else '"Not started,In progress,Submitted,In review,Accepted,On hold"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"J{r0+1}:J{r0+len(rows)+50}")
    if C.FLAGS:
        ws2 = wb.create_sheet()
        _sheet(ws2, "Flags", ["#", "Severity", "Flag", "SOW ref", "Proposed action", "Resolution"], [(i + 1, f[0], f[1], f[2], f[3], "") for i, f in enumerate(C.FLAGS)], [5, 10, 60, 14, 44, 30])
    if C.QUESTIONS:
        ws3 = wb.create_sheet()
        _sheet(ws3, "Kickoff Questions", ["#", "Question", "Answer", "Answered by", "Date"], [(i + 1, q, "", "", "") for i, q in enumerate(C.QUESTIONS)], [5, 80, 40, 18, 12])
    wb.save(os.path.join(outdir, fname))
    return [fname]
