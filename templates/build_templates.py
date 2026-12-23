"""Build the LoboStack Library editable templates (xlsx + docx)."""
import datetime as dt, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as L
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_COLOR_INDEX
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import re

OUT = os.path.expanduser("~/developer/lobostack-preview/templates")
NAVY, ORANGE = "0B1F3A", "E8622C"
CREDIT = "LoboStack Library · Book a Stack Review: lobostack"
D = dt.date
HDR_FILL = PatternFill("solid", fgColor=NAVY)
HDR_FONT = Font(bold=True, color="FFFFFF", name="Calibri", size=11)
EX_FILL = PatternFill("solid", fgColor="FDEBE3")
TOT_FILL = PatternFill("solid", fgColor="F2F4F7")
thin = Side(style="thin", color="D0D5DD")
BORDER = Border(bottom=thin)
ORANGE_TOP = Border(top=Side(style="medium", color=ORANGE))
DATE, MONEY, MONTH = "mmm d, yyyy", '"$"#,##0', "mmm yyyy"
RED = PatternFill("solid", fgColor="F8D7DA"); AMB = PatternFill("solid", fgColor="FFF1CC"); GRN = PatternFill("solid", fgColor="DFF3E4")
REDF = Font(color="9B1C1C", bold=True); AMBF = Font(color="8A5A00", bold=True); GRNF = Font(color="1E6B34", bold=True)


def footer(ws):
    ws.oddFooter.center.text = CREDIT
    ws.oddFooter.center.size = 9
    ws.oddHeader.left.text = "&A"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.sheet_properties.tabColor = NAVY


def how_to(wb, title, intro, sections):
    ws = wb.active
    ws.title = "How to use"
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 3
    ws.column_dimensions["B"].width = 28
    ws.column_dimensions["C"].width = 95
    ws["B2"] = "LOBOSTACK LIBRARY"
    ws["B2"].font = Font(bold=True, color=ORANGE, size=10)
    ws["B3"] = title
    ws["B3"].font = Font(bold=True, color=NAVY, size=20)
    ws["B4"] = intro
    ws["B4"].font = Font(color="344054", size=11)
    ws["B4"].alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells("B4:C4"); ws.row_dimensions[4].height = 48
    r = 6
    for head, rows in sections:
        ws.cell(r, 2, head).font = Font(bold=True, color="FFFFFF", size=12)
        for c in (2, 3):
            ws.cell(r, c).fill = HDR_FILL
        r += 1
        for k, v in rows:
            a, b = ws.cell(r, 2, k), ws.cell(r, 3, v)
            a.font = Font(bold=True, color=NAVY)
            for c in (a, b):
                c.alignment = Alignment(wrap_text=True, vertical="top")
                c.border = BORDER
            ws.row_dimensions[r].height = max(18, 15 * (len(v) // 90 + 1))
            r += 1
        r += 1
    c = ws.cell(r, 2, CREDIT)
    c.font = Font(bold=True, color=ORANGE)
    ws.cell(r, 2).border = ORANGE_TOP; ws.cell(r, 3).border = ORANGE_TOP
    ws.cell(r + 1, 2, "Not legal advice. This is an operating template.").font = Font(italic=True, color="667085", size=9)
    footer(ws)
    ws.sheet_properties.tabColor = ORANGE
    return ws


def table(wb, name, cols, nrows):
    """cols: list of (header, width, fmt). Returns ws. Data rows 2..nrows+1."""
    ws = wb.create_sheet(name)
    for i, (h, w, fmt) in enumerate(cols, 1):
        c = ws.cell(1, i, h)
        c.fill, c.font = HDR_FILL, HDR_FONT
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left")
        c.border = Border(bottom=Side(style="medium", color=ORANGE))
        ws.column_dimensions[L(i)].width = w
        for r in range(2, nrows + 2):
            cell = ws.cell(r, i)
            cell.border = BORDER
            cell.alignment = Alignment(vertical="top", wrap_text=fmt == "wrap")
            if fmt and fmt != "wrap":
                cell.number_format = fmt
    ws.row_dimensions[1].height = 34
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = f"A1:{L(len(cols))}{nrows + 1}"
    footer(ws)
    return ws


def dv_list(ws, rng, items, strict=True, prompt=None):
    dv = DataValidation(type="list", formula1='"' + ",".join(items) + '"', allow_blank=True)
    dv.showErrorMessage = strict
    if strict:
        dv.error, dv.errorTitle = "Pick a value from the list.", "LoboStack"
    if prompt:
        dv.prompt, dv.showInputMessage = prompt, True
    ws.add_data_validation(dv); dv.add(rng)


def put(ws, r, vals, example=True):
    for i, v in enumerate(vals, 1):
        if v is None:
            continue
        ws.cell(r, i, v)
    if example:
        for i in range(1, ws.max_column + 1):
            ws.cell(r, i).fill = EX_FILL


def rag_rules(ws, rng, col, r0):
    ref = f"${col}{r0}"
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f"AND(ISNUMBER({ref}),{ref}<=90)"], fill=RED, font=REDF, stopIfTrue=True))
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f"AND(ISNUMBER({ref}),{ref}<=180)"], fill=AMB, font=AMBF, stopIfTrue=True))
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f"AND(ISNUMBER({ref}),{ref}>180)"], fill=GRN, font=GRNF, stopIfTrue=True))


# ---------------------------------------------------------------- 1. Stack Map
def stack_map():
    wb = Workbook()
    how_to(wb, "Stack Map",
           "Every vendor, cost and deadline on one sheet. One row per vendor. Add rows if a category has more than one. "
           "Build it in days 1-30 of New in the Seat, even if half the cells say \"unknown.\"",
           [("Steps", [
               ("1. Delete the examples", "The 3 shaded rows marked \"Example:\" are illustrative. Delete them (or type over them) before you start."),
               ("2. List every vendor", "Carriers, UCaaS, internet and fiber, SD-WAN, security, cloud and colo, contact center, managed IT and any AI tools people are paying for. Finance's 12-month AP report is the fastest way to build a complete vendor list."),
               ("3. Pull every contract", "Note the term, the start date, the end date and the notice period. If you cannot find a contract, flag it. That is a finding, not a failure."),
               ("4. Set a status", "Pick Healthy, Watch or Act now for every row. Review the sheet monthly."),
               ("5. Watch the total row", "The Total row adds up monthly cost and shows your next notice deadline.")]),
            ("Columns", [
               ("Category", "Phones / UCaaS, Mobility, Internet / Network, Security, Cloud / Colo, Contact Center, Managed IT or AI (dropdown)."),
               ("What it does", "The service in plain words, such as \"120 UCaaS seats\" or \"2 fiber circuits, HQ\"."),
               ("Account #", "The account number on the bill (BAN for carriers)."),
               ("Owner", "A name, never \"IT.\""),
               ("Monthly cost", "From the last invoice, not the quote."),
               ("Contract term", "Length of the current term in months."),
               ("Start / End", "Service start date and contract end date. Confirm the end date with the vendor in writing."),
               ("Notice days", "Days of written notice the contract requires before the end date (often 30 to 90)."),
               ("Notice deadline", "Formula: contract end minus the notice period. This is your real deadline. Do not type over it."),
               ("Auto-renew", "Y or N. Ask the vendor whether it auto-renews and for how long.")]),
            ("Status", [
               ("Act now (R)", "Problem or a deadline inside 90 days."),
               ("Watch (Y)", "Works, but costs too much or renews within 6 months."),
               ("Healthy (G)", "Fits, priced right, no action needed."),
               ("Tip", "If a vendor cannot answer \"What exactly do we have with you today?\" and \"When does each agreement end and what is the notice period?\" within a week, mark that row Watch.")])])
    N = 40
    cols = [("Category", 20, None), ("Vendor", 24, None), ("What it does", 34, "wrap"), ("Account #", 16, "@"),
            ("Owner", 16, None), ("Monthly cost", 14, MONEY), ("Contract term (months)", 12, "0"), ("Start", 14, DATE),
            ("End", 14, DATE), ("Notice days", 10, "0"), ("Notice deadline", 16, DATE), ("Auto-renew (Y/N)", 11, None),
            ("Status", 13, None), ("Notes", 36, "wrap")]
    ws = table(wb, "Stack Map", cols, N)
    last = N + 1
    for r in range(2, last + 1):
        ws.cell(r, 11, f'=IF(OR(I{r}="",J{r}=""),"",I{r}-J{r})')
    dv_list(ws, f"A2:A{last}", ["Phones / UCaaS", "Mobility", "Internet / Network", "Security", "Cloud / Colo", "Contact Center", "Managed IT", "AI", "Other"], strict=False)
    dv_list(ws, f"L2:L{last}", ["Y", "N"])
    dv_list(ws, f"M2:M{last}", ["Healthy", "Watch", "Act now"],
            prompt="Act now: problem or deadline inside 90 days. Watch: costs too much or renews within 6 months. Healthy: no action needed.")
    rng = f"M2:M{last}"
    ws.conditional_formatting.add(rng, FormulaRule(formula=['$M2="Act now"'], fill=RED, font=REDF))
    ws.conditional_formatting.add(rng, FormulaRule(formula=['$M2="Watch"'], fill=AMB, font=AMBF))
    ws.conditional_formatting.add(rng, FormulaRule(formula=['$M2="Healthy"'], fill=GRN, font=GRNF))
    ex = [
        ["Phones / UCaaS", "Example: UCaaS Provider A", "120 UCaaS seats", "100-44817", "Jane Smith", 3600, 36, D(2024, 4, 1), D(2027, 3, 31), 60, None, "Y", "Act now", "Example row. Deadline inside 90 days. Delete me."],
        ["Internet / Network", "Example: Carrier B", "2 fiber circuits, HQ", "BAN 8833-0192", "Raj Patel", 2150, 36, D(2024, 8, 1), D(2027, 7, 31), 90, None, "Y", "Watch", "Example row. Renews within 6 months of notice. Delete me."],
        ["Security", "Example: Security Vendor C", "Managed firewall, 3 sites", "SEC-55102", "Maria Lopez", 1400, 24, D(2026, 7, 1), D(2028, 6, 30), 30, None, "N", "Healthy", "Example row. Delete me."],
    ]
    for i, row in enumerate(ex):
        put(ws, 2 + i, row)
    t = last + 1
    ws.cell(t, 1, "Total")
    ws.cell(t, 6, f"=SUBTOTAL(109,F2:F{last})").number_format = MONEY
    ws.cell(t, 9, "Next notice deadline:")
    ws.cell(t, 9).alignment = Alignment(horizontal="right")
    ws.cell(t, 11, f'=IFERROR(1/(1/_xlfn.MINIFS(K2:K{last},K2:K{last},">="&TODAY())),"none")').number_format = DATE
    for i in range(1, len(cols) + 1):
        c = ws.cell(t, i); c.fill = TOT_FILL; c.font = Font(bold=True, color=NAVY); c.border = ORANGE_TOP
    ws.cell(t, 11).font = Font(bold=True, color=ORANGE)
    ws.cell(t + 2, 1, CREDIT).font = Font(bold=True, color=ORANGE, size=9)
    wb.save(f"{OUT}/LoboStack - Stack Map.xlsx")


# ---------------------------------------------------------------- 2. Renewal Calendar
def renewal_calendar():
    wb = Workbook()
    how_to(wb, "Renewal Calendar",
           "One row per contract or service order. The date that matters is the notice deadline, not the end date. "
           "Count your 180/90/30-day rhythm back from it. The vendor's calendar should never be better than yours.",
           [("Steps", [
               ("1. Delete the examples", "The 3 shaded rows marked \"Example:\" are illustrative. Delete them (or type over them)."),
               ("2. Build it from the money", "Ask finance for a 12-month AP export by vendor. Every vendor you paid is a vendor with terms. Then fill in the paper from portals, email, shared drives and the vendor's own records."),
               ("3. One row per order", "One master agreement often sits over many service orders. Each order has its own term. Circuits usually start their term at install, not at signature."),
               ("4. Record the gap", "If nobody can produce a signed term, write \"no signed term found\" in Notes and ask the vendor to confirm in writing whether the service is month-to-month."),
               ("5. Put dates on a shared calendar", "Put the internal deadline on a shared calendar, not a personal one, with reminders at 180, 90 and 30 days. Invite finance as a viewer."),
               ("6. Review monthly", "15 minutes a month. Anything with an internal deadline inside 120 days gets a decision or a protective notice. Update the sheet the day you sign anything.")]),
            ("Formula columns (do not type over)", [
               ("Notice deadline", "End date minus notice days. This is the real deadline."),
               ("Internal deadline", "Notice deadline minus 14 days. This is the date you act on."),
               ("180 / 90 / 30-day check", "180, 90 and 30 days before the notice deadline."),
               ("Days left", "Days from today to the notice deadline.")]),
            ("The 180/90/30 rhythm", [
               ("180 days before", "Confirm end date, renewal type and notice method in writing. Pull 12 months of bills and usage. Ask the business what changed: headcount, sites, projects. Pick a path: renew, renegotiate or re-bid. Tier 1: tell the CFO it is coming."),
               ("90 days before", "Ask the incumbent for renewal pricing in writing. If re-bidding, send requirements to all bidders. Check the switch plan: install lead times, porting, overlap. Draft the CFO brief."),
               ("30 days before", "No signed renewal yet? Send the non-renewal notice. Get written confirmation of receipt. Final terms review: price, term, renewal clause. CFO decision and signer lined up."),
               ("When 180 is not enough", "Start at 9 to 12 months for new fiber, a carrier change across many sites, a phone system move with number porting or a contact center replacement.")]),
            ("Colors (Days left)", [
               ("Red", "90 days or less to the notice deadline, or already past it."),
               ("Amber", "91 to 180 days."),
               ("Green", "More than 180 days."),
               ("12-Month View tab", "Shows each contract's checkpoints across the next 12 months, starting this month. NOTICE = notice deadline, Internal = internal deadline, 180d / 90d / 30d = checkpoints, End = contract end.")])])
    N = 60
    cols = [("Vendor", 24, None), ("Service", 22, "wrap"), ("Order #", 13, "@"), ("Account #", 14, "@"), ("Circuit IDs", 16, "wrap"),
            ("Service start", 13, DATE), ("Term (months)", 9, "0"), ("End date", 13, DATE), ("Renewal type", 20, None),
            ("Renewal price clause", 17, None), ("Notice days", 9, "0"), ("Notice method and address", 28, "wrap"),
            ("Notice deadline", 14, DATE), ("Internal deadline (-14 days)", 14, DATE), ("180-day check", 13, DATE),
            ("90-day check", 13, DATE), ("30-day check", 13, DATE), ("Days left", 9, "0"), ("Annual spend", 13, MONEY),
            ("Tier", 7, None), ("Owner", 15, None), ("Backup owner", 15, None), ("Decision", 14, None),
            ("Notice sent", 13, DATE), ("Confirmation received", 13, DATE), ("Notes", 32, "wrap")]
    ws = table(wb, "Renewal Calendar", cols, N)
    last = N + 1
    for r in range(2, last + 1):
        ws.cell(r, 13, f'=IF(OR(H{r}="",K{r}=""),"",H{r}-K{r})')
        ws.cell(r, 14, f'=IF(M{r}="","",M{r}-14)')
        ws.cell(r, 15, f'=IF(M{r}="","",M{r}-180)')
        ws.cell(r, 16, f'=IF(M{r}="","",M{r}-90)')
        ws.cell(r, 17, f'=IF(M{r}="","",M{r}-30)')
        ws.cell(r, 18, f'=IF(M{r}="","",M{r}-TODAY())')
    dv_list(ws, f"I2:I{last}", ["Renews for same term", "Renews for 12 months", "Goes month-to-month", "Ends at term", "No signed term found"])
    dv_list(ws, f"J2:J{last}", ["Same rates", "Then-current rates", "Capped increase", "Unknown"], strict=False)
    dv_list(ws, f"T2:T{last}", ["1", "2", "3"])
    dv_list(ws, f"W2:W{last}", ["Renew", "Renegotiate", "Replace", "Undecided"])
    rag_rules(ws, f"M2:M{last}", "R", 2)
    rag_rules(ws, f"R2:R{last}", "R", 2)
    ex = [
        ["Example: UCaaS Provider A", "150-seat phone system", "SO-20931", "100-44817", None, D(2024, 4, 1), 36, D(2027, 3, 31), "Renews for same term", "Then-current rates", 60, "Written, certified mail to Legal at the address in Section 14", None, None, None, None, None, None, 66000, "1", "Jane Smith", "Raj Patel", "Renegotiate", None, None, "Example row. Delete me."],
        ["Example: Carrier B", "Fiber, HQ and Denver", "SO-7781", "BAN 8833-0192", "CID 44.KFGN.0012, 44.KFGN.0013", D(2024, 8, 1), 36, D(2027, 7, 31), "Renews for 12 months", "Same rates", 90, "Written, to the notice address in Section 9 plus portal ticket", None, None, None, None, None, None, 25800, "1", "Raj Patel", "Jane Smith", "Undecided", None, None, "Example row. Circuit term starts at install. Delete me."],
        ["Example: SaaS Vendor C", "CRM, 85 licenses", "Q-55102", "ACME-CRM-01", None, D(2025, 7, 1), 36, D(2028, 6, 30), "Goes month-to-month", "Capped increase", 30, "Email to the notice address in Section 12.3", None, None, None, None, None, None, 18700, "2", "Maria Lopez", "Jane Smith", "Renew", None, None, "Example row. Delete me."],
    ]
    for i, row in enumerate(ex):
        put(ws, 2 + i, row)
    t = last + 1
    ws.cell(t, 1, "Total")
    ws.cell(t, 19, f"=SUBTOTAL(109,S2:S{last})").number_format = MONEY
    ws.cell(t, 12, "Next notice deadline:")
    ws.cell(t, 13, f'=IFERROR(1/(1/_xlfn.MINIFS(M2:M{last},M2:M{last},">="&TODAY())),"none")').number_format = DATE
    for i in range(1, len(cols) + 1):
        c = ws.cell(t, i); c.fill = TOT_FILL; c.font = Font(bold=True, color=NAVY); c.border = ORANGE_TOP
    ws.cell(t, 13).font = Font(bold=True, color=ORANGE)
    ws.cell(t, 12).alignment = Alignment(horizontal="right")
    ws.cell(t + 2, 1, CREDIT).font = Font(bold=True, color=ORANGE, size=9)

    # 12-month view
    v = wb.create_sheet("12-Month View")
    heads = [("Vendor", 26), ("Service", 22), ("Notice deadline", 14)]
    for i, (h, w) in enumerate(heads, 1):
        v.cell(1, i, h); v.column_dimensions[L(i)].width = w
    for m in range(12):
        col = 4 + m
        v.cell(1, col, "=EOMONTH(TODAY(),-1)+1" if m == 0 else f"=EDATE({L(col - 1)}1,1)").number_format = MONTH
        v.column_dimensions[L(col)].width = 13
    for i in range(1, 16):
        c = v.cell(1, i); c.fill, c.font = HDR_FILL, HDR_FONT
        c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        c.border = Border(bottom=Side(style="medium", color=ORANGE))
    v.row_dimensions[1].height = 30
    S = "'Renewal Calendar'!"
    marks = [("O", "180d"), ("P", "90d"), ("Q", "30d"), ("N", "Internal"), ("M", "NOTICE"), ("H", "End")]
    for r in range(2, last + 1):
        v.cell(r, 1, f'=IF({S}A{r}="","",{S}A{r})')
        v.cell(r, 2, f'=IF({S}B{r}="","",{S}B{r})')
        v.cell(r, 3, f'=IF({S}M{r}="","",{S}M{r})').number_format = DATE
        for m in range(12):
            col = L(4 + m)
            key = f"(YEAR({col}$1)*12+MONTH({col}$1))"
            parts = "&".join(f'IF(IFERROR(YEAR({S}{c}{r})*12+MONTH({S}{c}{r}),0)={key},"{lab} ","")' for c, lab in marks)
            v[f"{col}{r}"] = f"=TRIM({parts})"
        for i in range(1, 16):
            v.cell(r, i).border = BORDER
            v.cell(r, i).alignment = Alignment(vertical="top", wrap_text=True)
    rng = f"D2:O{last}"
    v.conditional_formatting.add(rng, FormulaRule(formula=['ISNUMBER(SEARCH("NOTICE",D2))'], fill=PatternFill("solid", fgColor=ORANGE), font=Font(color="FFFFFF", bold=True), stopIfTrue=True))
    v.conditional_formatting.add(rng, FormulaRule(formula=['ISNUMBER(SEARCH("Internal",D2))'], fill=RED, font=REDF, stopIfTrue=True))
    v.conditional_formatting.add(rng, FormulaRule(formula=['LEN(D2)>0'], fill=AMB, font=AMBF, stopIfTrue=True))
    t = last + 1
    v.cell(t, 1, "Notice deadlines this month")
    v.merge_cells(start_row=t, start_column=1, end_row=t, end_column=3)
    for m in range(12):
        col = L(4 + m)
        v[f"{col}{t}"] = f'=COUNTIFS({S}$M$2:$M${last},">="&{col}$1,{S}$M$2:$M${last},"<"&EDATE({col}$1,1))'
    for i in range(1, 16):
        c = v.cell(t, i); c.fill = TOT_FILL; c.font = Font(bold=True, color=NAVY); c.border = ORANGE_TOP
        c.alignment = Alignment(horizontal="center") if i > 3 else Alignment()
    v.cell(t + 2, 1, "Rows fill automatically from the Renewal Calendar tab. NOTICE = notice deadline, Internal = internal deadline, 180d / 90d / 30d = checkpoints, End = contract end.").font = Font(italic=True, color="667085", size=9)
    v.cell(t + 3, 1, CREDIT).font = Font(bold=True, color=ORANGE, size=9)
    v.freeze_panes = "D2"
    v.auto_filter.ref = f"A1:O{last}"
    footer(v)
    wb.save(f"{OUT}/LoboStack - Renewal Calendar.xlsx")


# ---------------------------------------------------------------- 3. Bill Check Leak Log
LEAKS = ["1. Idle lines", "2. Unused seats", "3. Legacy circuits and POTS", "4. Taxes and surcharges",
         "5. Out-of-contract rates", "6. Duplicate services", "7. Credits never applied"]


def leak_log():
    wb = Workbook()
    how_to(wb, "Bill Check Leak Log",
           "One row per finding. This becomes your proof of savings and the agenda for your next vendor call. "
           "Do not fix anything during the audit; just log it. Fixing comes tomorrow.",
           [("Steps", [
               ("1. Delete the examples", "The 3 shaded rows marked \"Example:\" use illustrative numbers only. Delete them (or type over them)."),
               ("2. Log every finding", "Walk each bill type (mobility, telecom and circuits, UCaaS and SaaS seats, cloud) and add one row per finding."),
               ("3. Rank and decide", "For each row, estimate the monthly cost and how sure you are. Then pick one action: cancel, dispute, renegotiate or verify. Work the biggest, surest rows first."),
               ("4. Dispute in writing", "Use the LoboStack Billing Dispute Email. Record the date you sent it and the credit when it posts."),
               ("5. Report to finance", "Monthly savings that recur, kept apart from one-time credits. The Total row shows both separately.")]),
            ("Columns", [
               ("Line item", "The finding as it appears on the bill, such as \"2 POTS lines at closed site\"."),
               ("Leak type", "1 to 7 (dropdown). Patterns show you which process is broken."),
               ("$ / month", "From the bill, not a guess. If unsure, leave it blank, note \"?\" in Evidence and verify."),
               ("Annual saving", "Formula: $ / month x 12. The recurring saving once cancelled or fixed."),
               ("Since", "The first bill the charge appeared on. It sets how far back you can ask for credit."),
               ("Evidence", "The order form with the agreed rate, the cancellation confirmation or the promise of a credit."),
               ("Credit received", "One-time back credit the vendor refunded. Report it apart from the recurring saving or your CFO will.")]),
            ("The 7 leaks", [
               ("1. Idle lines", "Mobile lines with zero minutes, texts and data for 60+ days. Hotspots and tablets in a drawer. Toll-free numbers nobody dials."),
               ("2. Unused seats", "UCaaS, Microsoft 365, Zoom, CRM or design licenses assigned to people who left, never logged in or only need a cheaper tier."),
               ("3. Legacy circuits and POTS", "Copper business lines, T1s, PRIs and old MPLS circuits still billing, often at an old address or a site you moved out of."),
               ("4. Taxes and surcharges", "Surcharges that grow faster than service charges. Taxes billed to the wrong address or city. Tax charged on services that should be exempt."),
               ("5. Out-of-contract rates", "A per-line or per-seat price higher than the signed rate. A plan that quietly moved to month-to-month list price when the term ended."),
               ("6. Duplicate services", "Two conferencing tools, two internet circuits at one site, a UCaaS seat plus a desk phone line for the same person."),
               ("7. Credits never applied", "Promo credits, outage credits, porting credits or signing incentives that were promised but never showed up, or stopped early."),
               ("One more", "Charges for services that were cancelled. Log them under the closest type and note the cancellation in Evidence. This is the easiest dispute to win.")]),
            ("Do no harm", [
               ("Before you cancel", "Trace every copper line. Check life-safety and 911 first. Port numbers you want to keep. Check for early termination fees and device balances. Suspend before you cancel when you are unsure. Get the cancel in writing. Tell finance.")])])
    N = 60
    cols = [("Vendor", 24, None), ("Account", 16, "@"), ("Line item", 32, "wrap"), ("Leak type", 24, None),
            ("$ / month", 12, MONEY), ("Annual saving", 13, MONEY), ("Since", 11, MONTH), ("Evidence", 32, "wrap"),
            ("Action", 13, None), ("Dispute sent", 13, DATE), ("Credit received ($)", 13, MONEY), ("Owner", 15, None),
            ("Status", 14, None)]
    ws = table(wb, "Leak Log", cols, N)
    last = N + 1
    for r in range(2, last + 1):
        ws.cell(r, 6, f'=IF(E{r}="","",E{r}*12)')
    dv_list(ws, f"D2:D{last}", LEAKS)
    dv_list(ws, f"I2:I{last}", ["Cancel", "Dispute", "Renegotiate", "Verify"], strict=False)
    dv_list(ws, f"M2:M{last}", ["Open", "Verifying", "Disputed", "Fixed", "Credited", "Closed"], strict=False)
    rng = f"M2:M{last}"
    ws.conditional_formatting.add(rng, FormulaRule(formula=['OR($M2="Fixed",$M2="Credited",$M2="Closed")'], fill=GRN, font=GRNF))
    ws.conditional_formatting.add(rng, FormulaRule(formula=['OR($M2="Disputed",$M2="Verifying")'], fill=AMB, font=AMBF))
    ws.conditional_formatting.add(rng, FormulaRule(formula=['$M2="Open"'], fill=RED, font=REDF))
    ex = [
        ["Example: Carrier A", "BAN ending 4417", "2 POTS lines at closed site", LEAKS[2], 110, None, D(2026, 3, 1), "Traced, no alarm. Site closed per site list.", "Verify", None, None, "Raj Patel", "Verifying"],
        ["Example: Mobile Carrier B", "Acct ending 2290", "6 lines with zero usage 60+ days (leavers)", LEAKS[0], 240, None, D(2026, 5, 1), "Zero-usage report + HR leaver list", "Cancel", None, None, "Jane Smith", "Open"],
        ["Example: UCaaS Provider C", "100-44817", "Per-seat rate $32 vs $27 contract rate, 120 seats", LEAKS[4], 600, None, D(2026, 1, 1), "Order form Section 3 rate attached", "Dispute", D(2026, 12, 15), 3000, "Maria Lopez", "Credited"],
    ]
    for i, row in enumerate(ex):
        put(ws, 2 + i, row)
    t = last + 1
    ws.cell(t, 1, "Total")
    ws.cell(t, 5, f"=SUBTOTAL(109,E2:E{last})").number_format = MONEY
    ws.cell(t, 6, f"=SUBTOTAL(109,F2:F{last})").number_format = MONEY
    ws.cell(t, 11, f"=SUBTOTAL(109,K2:K{last})").number_format = MONEY
    ws.cell(t, 3, "Recurring savings kept apart from one-time credits")
    for i in range(1, len(cols) + 1):
        c = ws.cell(t, i); c.fill = TOT_FILL; c.font = Font(bold=True, color=NAVY); c.border = ORANGE_TOP
    ws.cell(t + 2, 1, CREDIT).font = Font(bold=True, color=ORANGE, size=9)
    wb.save(f"{OUT}/LoboStack - Bill Check Leak Log.xlsx")


# ---------------------------------------------------------------- DOCX helpers
def rgb(h):
    return RGBColor.from_string(h)


def shade(par, hexfill):
    pPr = par._p.get_or_add_pPr()
    shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexfill)
    pPr.append(shd)


def left_border(par, hexcolor):
    pPr = par._p.get_or_add_pPr()
    b = OxmlElement("w:pBdr"); l = OxmlElement("w:left")
    for k, v in (("val", "single"), ("sz", "24"), ("space", "8"), ("color", hexcolor)):
        l.set(qn(f"w:{k}"), v)
    b.append(l); pPr.append(b)


def add_runs(par, text, bold=False, size=None):
    """Brackets [..] become orange bold so fill-ins are easy to spot."""
    for piece in re.split(r"(\[[^\]]*\])", text):
        if not piece:
            continue
        run = par.add_run(piece)
        run.bold = bold
        if size:
            run.font.size = Pt(size)
        if piece.startswith("["):
            run.font.color.rgb = rgb(ORANGE); run.bold = True
    return par


def new_doc(title, subtitle):
    doc = Document()
    st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(11)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    st.paragraph_format.space_after = Pt(6)
    for s in doc.sections:
        s.left_margin = s.right_margin = Inches(1); s.top_margin = s.bottom_margin = Inches(0.9)
        hp = s.header.paragraphs[0]
        r = hp.add_run("LOBOSTACK LIBRARY"); r.bold = True; r.font.size = Pt(8); r.font.color.rgb = rgb(ORANGE)
        fp = s.footer.paragraphs[0]
        r = fp.add_run(CREDIT); r.font.size = Pt(8); r.font.color.rgb = rgb(NAVY)
    p = doc.add_paragraph(); r = p.add_run(title); r.bold = True; r.font.size = Pt(20); r.font.color.rgb = rgb(NAVY)
    p.paragraph_format.space_after = Pt(2)
    p = doc.add_paragraph(); r = p.add_run(subtitle); r.font.size = Pt(10.5); r.font.color.rgb = rgb("475467")
    bar = doc.add_paragraph(); bar.paragraph_format.space_after = Pt(10)
    pPr = bar._p.get_or_add_pPr(); b = OxmlElement("w:pBdr"); bt = OxmlElement("w:bottom")
    for k, v in (("val", "single"), ("sz", "12"), ("space", "1"), ("color", ORANGE)):
        bt.set(qn(f"w:{k}"), v)
    b.append(bt); pPr.append(b)
    return doc


def callout(doc, head, lines, fill="FDEBE3", border=ORANGE):
    p = doc.add_paragraph(); shade(p, fill); left_border(p, border)
    r = p.add_run(head); r.bold = True; r.font.color.rgb = rgb(ORANGE if head.isupper() else NAVY); r.font.size = Pt(12 if head.isupper() else 11)
    for ln in lines:
        q = doc.add_paragraph(); shade(q, fill); left_border(q, border)
        q.paragraph_format.space_after = Pt(0)
        add_runs(q, ln, size=10)
    doc.add_paragraph()


def section_label(doc, text, new_page=False):
    p = doc.add_paragraph(); p.paragraph_format.page_break_before = new_page; r = p.add_run(text.upper()); r.bold = True; r.font.size = Pt(9); r.font.color.rgb = rgb(ORANGE)
    p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(4)


def body(doc, blocks):
    """blocks: list of strings; '\n' inside a string = line break in one paragraph."""
    for b in blocks:
        p = doc.add_paragraph()
        lines = b.split("\n")
        for i, ln in enumerate(lines):
            add_runs(p, ln)
            if i < len(lines) - 1:
                p.add_run().add_break()


def bullets(doc, items):
    for it in items:
        p = doc.add_paragraph(style="List Bullet"); add_runs(p, it)


def page_break(doc):
    doc.add_page_break()


# ---------------------------------------------------------------- 4. Non-renewal letter
def non_renewal():
    doc = new_doc("Non-Renewal Notice Letter",
                  "From The Renewal Playbook, Step 4. A non-renewal notice protects your options. It does not cancel service today "
                  "and it does not end the relationship. You can still renew, on terms you negotiated.")
    doc.styles["Normal"].font.size = Pt(10.5)
    doc.styles["Normal"].paragraph_format.space_after = Pt(4)
    callout(doc, "HAVE COUNSEL REVIEW BEFORE SENDING", [
        "Not legal advice. For any contract that is large, multi-year or unusual, have counsel read the renewal and termination sections before you send notice or sign.",
        "Fill every [bracket], then delete this box and the guidance page before you send."])
    section_label(doc, "The letter")
    body(doc, [
        "[Company letterhead]\n[Date]\nSent by: [certified mail, return receipt requested / courier / email to the notice address in Section X / vendor portal]",
        "[Vendor legal name, as written in the agreement]\nAttn: [Notice contact named in the agreement, such as Legal Department]\n[Notice address from the agreement]",
    ])
    p = doc.add_paragraph(); add_runs(p, "Re: Notice of non-renewal, [agreement name] dated [date], account [number], service orders [numbers], circuit IDs [list]", bold=True)
    body(doc, [
        "To whom it may concern:",
        "This letter is formal notice under Section [X] of the agreement that [Company legal name] will not renew the agreement and service orders listed above. The current term ends on [end date]. This notice is given at least [N] days before that date, as the agreement requires.",
        "1. This notice covers every service, order and account under the agreement, including those listed above.",
        "2. The agreement should not renew for any new term, including month-to-month, unless we agree in a signed writing. [Optional: We may ask to continue service month-to-month at current rates while we complete our review. Any such extension must be agreed in writing.]",
        "3. This notice does not end service today. Service should continue at current terms and rates through [end date].",
        "4. We remain open to discussing a new agreement. Any renewal must be in a new document signed by both parties.",
        "5. Please confirm receipt in writing within 10 business days to [name, email]. Include the end date you show for each service.",
        "Sincerely,\n\n[Name], [Title, an authorized signer]\n[Company legal name]",
        "cc: [Account rep], [Finance contact]",
    ])
    section_label(doc, "Guidance: delete this page before sending", new_page=True)
    p = doc.add_paragraph(); r = p.add_run("Send it so it counts"); r.bold = True; r.font.size = Pt(14); r.font.color.rgb = rgb(NAVY)
    bullets(doc, [
        "Use the method and address in the contract, plus a copy to your rep. Use both if the contract allows more than one.",
        "Use the vendor's exact legal name and every account, order and circuit ID you know. Unlisted services are where disputes start.",
        "Keep proof: the signed PDF, the tracking receipt and the confirmation reply. File them with the contract.",
        "No confirmation in 10 business days? Send it again and call. Do not assume silence means it was received.",
        "Expect a call from a retention team. Be polite and say: \"We sent notice to keep our options open. We are reviewing the market and want your best renewal proposal by [date].\"",
    ])
    p = doc.add_paragraph(); r = p.add_run("Traps to check first"); r.bold = True; r.font.size = Pt(14); r.font.color.rgb = rgb(NAVY)
    bullets(doc, [
        "Notice must be \"received,\" not \"sent.\" Mail takes days. Send early and by a method that proves delivery.",
        "Notice only by a set method. Certified mail, courier or a named portal. An email to your rep may not count.",
        "Count from the notice deadline: end date minus the notice period. If the clause says \"at least 60 days,\" send well before the deadline so nobody can argue about how to count.",
        "Log the notice sent date and confirmation received date on your LoboStack Renewal Calendar.",
    ])
    doc.save(f"{OUT}/LoboStack - Non-Renewal Notice Letter.docx")


# ---------------------------------------------------------------- 5. Billing dispute email
def dispute():
    doc = new_doc("Billing Dispute Email",
                  "From The Bill Check. Disputes are won on detail and lost on tone. Be specific, be polite and put everything in writing "
                  "through the channel your contract names.")
    callout(doc, "Before you send", [
        "Read the dispute clause first. Many agreements set a window to dispute a charge, counted from the invoice date and say where disputes must go.",
        "One email per account, one table of line items. Attach the proof: the order form with the agreed rate, the cancellation confirmation or the promise of a credit.",
        "Do not just short-pay. Pay the undisputed part on time so late fees and collections never become part of the story."])
    section_label(doc, "Email 1: the dispute")
    p = doc.add_paragraph(); add_runs(p, "Subject: Billing dispute: account [account number], invoice [invoice number]", bold=True)
    body(doc, [
        "Hello [name],",
        "We are disputing the charges below on account [account number]. This notice is sent under section [section] of our agreement dated [date].",
        "[Line item]: billed [$ amount] per month since [month/year]. Contract rate is [$ amount] (order form attached).\n[Line item]: service cancelled on [date], confirmation [order number] attached, still billing [$ amount] per month.",
    ])
    tbl = doc.add_table(rows=3, cols=5); tbl.style = "Table Grid"
    heads = ["Line item", "Invoice #", "Amount billed", "Amount it should be", "Why"]
    for i, h in enumerate(heads):
        c = tbl.rows[0].cells[i]; c.text = ""
        r = c.paragraphs[0].add_run(h); r.bold = True; r.font.color.rgb = rgb("FFFFFF"); r.font.size = Pt(9.5)
        tcPr = c._tc.get_or_add_tcPr(); shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:fill"), NAVY); tcPr.append(shd)
    for row in tbl.rows[1:]:
        for i, v in enumerate(["[Line item]", "[Invoice number]", "[$ amount]", "[$ amount]", "[Reason, proof attached]"]):
            row.cells[i].text = ""; add_runs(row.cells[i].paragraphs[0], v, size=9.5)
    doc.add_paragraph()
    body(doc, [
        "Please (1) credit the overbilled amount of [$ total], (2) correct the billing going forward and (3) reply with a ticket number and the date the credit will appear. We are paying the undisputed balance on time.",
        "Please confirm receipt within five business days.",
        "Thank you,\n[Name, title, phone]",
    ])
    section_label(doc, "Email 2: the follow-up if nothing happens", new_page=True)
    p = doc.add_paragraph(); add_runs(p, "Subject: Second notice: billing dispute [ticket number], account [account number]", bold=True)
    body(doc, [
        "Hello [name],",
        "We sent the dispute below on [date] and have not seen a resolution. The charges are still on invoice [invoice number]. Please escalate this to a billing supervisor or our account manager and reply with a resolution date. We will raise this as part of our renewal review on [date].",
        "Thank you,\n[Name]",
    ])
    callout(doc, "Escalation path", [
        "Billing support, then your account manager, then their manager. Your account rep wants the renewal more than billing wants to defend a mistake.",
        "If you have a technology advisor or agent on the account, copy them; chasing this is part of their job.",
        "Log the dispute sent date and the credit received on your LoboStack Bill Check Leak Log."], fill="EEF2F7", border=NAVY)
    doc.save(f"{OUT}/LoboStack - Billing Dispute Email.docx")


# ---------------------------------------------------------------- 6. Vendor contract request email
def contract_request():
    doc = new_doc("Vendor Contract Request Email",
                  "From The Renewal Playbook, Step 1. You will not find every signed contract. That is normal. Ask the vendor in writing. "
                  "A vendor will enforce the terms in its own system, so you need to see what that system says.")
    callout(doc, "Before you send", [
        "Send it to your top 10 vendors by spend first (Tier 1).",
        "Set the date 10 business days out. Fill every [bracket]."])
    section_label(doc, "The email")
    p = doc.add_paragraph(); add_runs(p, "Subject: Contract records request: [Company] account [number]", bold=True)
    body(doc, [
        "Hi [Rep name],",
        "[Company] has a new IT lead and we are consolidating our agreements. By [date, 10 business days out], please send:",
        "1. Copies of every signed agreement, order form, amendment and addendum on our accounts.\n"
        "2. For each service, order or circuit ID: the service start date, term length and end date.\n"
        "3. The renewal terms and notice period you have on file, with the section numbers.\n"
        "4. The notice address and method for non-renewal.\n"
        "5. Every account number under our company name, including former names or addresses.",
        "A spreadsheet is fine for items 2 to 5. Thank you,\n[Name, title, phone]",
    ])
    callout(doc, "When the answers come back", [
        "Put every service, order and circuit ID on its own row of your LoboStack Renewal Calendar.",
        "Circuits usually start their term at install, not at signature. Ask for the service start date for every circuit ID and order number, not just the master agreement date.",
        "If nobody can produce a signed term, write \"no signed term found\" in the row and ask the vendor to confirm in writing whether the service is month-to-month.",
        "No reply by the date? Send it again and call."], fill="EEF2F7", border=NAVY)
    doc.save(f"{OUT}/LoboStack - Vendor Contract Request Email.docx")


if __name__ == "__main__":
    stack_map(); renewal_calendar(); leak_log(); non_renewal(); dispute(); contract_request()
    print("built")
