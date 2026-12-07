"""
case_summary_pdf.py: OPD/ER case summary PDF builder (Dr. Navarro's format).
Usage:  python3 case_summary_pdf.py case.json Case_Summary_XX.pdf
Input:  JSON (schema in HANDOFF.md section 3). No identifiers: initials only.
"""
import json, sys
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm

TEAL = colors.HexColor('#1f4e5f'); LIGHT = colors.HexColor('#eef4f6'); GRID = colors.HexColor('#b8c7cc')
FOOTER = 'Confidential clinical document · Prepared by Ma. Isabella P. Navarro'
W = 182 * mm  # usable width at 14 mm side margins

def styles(fs=8.9):
    base = ParagraphStyle('b', parent=getSampleStyleSheet()['Normal'], fontName='Helvetica', fontSize=fs, leading=fs * 1.25)
    return dict(
        B=base,
        H=ParagraphStyle('h', parent=base, fontName='Helvetica-Bold', fontSize=10, textColor=TEAL, spaceBefore=5, spaceAfter=2),
        BAR=ParagraphStyle('bar', parent=base, fontName='Helvetica-Bold', fontSize=10, textColor=colors.white),
        L=ParagraphStyle('l', parent=base, fontName='Helvetica-Bold', fontSize=9, textColor=TEAL, spaceBefore=2, spaceAfter=1),
        T=ParagraphStyle('t', parent=base, fontName='Helvetica-Bold', fontSize=14, leading=17),
        S=ParagraphStyle('s', parent=base, fontSize=8.5, textColor=colors.HexColor('#555555')),
        BL=ParagraphStyle('bl', parent=base, leftIndent=10, bulletIndent=2),
        N=ParagraphStyle('n', parent=base, fontSize=7.8, leading=10, textColor=colors.HexColor('#555555')),
    )

def build(case, out, fs=8.9):
    st = styles(fs); P = lambda t, s='B': Paragraph(t, st[s])
    def table(rows, widths, shade=(0,)):
        t = Table([[P(c) for c in r] for r in rows], colWidths=widths)
        ts = [('GRID', (0, 0), (-1, -1), 0.4, GRID), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
              ('TOPPADDING', (0, 0), (-1, -1), 2.5), ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5)]
        ts += [('BACKGROUND', (c, 0), (c, -1), LIGHT) for c in shade]
        t.setStyle(TableStyle(ts)); return t
    bullets = lambda items: [Paragraph(i, st['BL'], bulletText='•') for i in items]
    def bar(text):
        t = Table([[P(text, 'BAR')]], colWidths=[W])
        t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), TEAL), ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3)]))
        return t
    def visit(v):
        out = [Spacer(1, 4), bar(v['header']), Spacer(1, 2), P('<b>Vitals:</b> ' + v.get('vitals', '—')), P('Subjective', 'L')]
        out += bullets(v.get('subjective', []))
        if v.get('mse'): out += [P('Objective (MSE)', 'L'), P(v['mse'])]
        for extra in v.get('objective_extra', []): out.append(P(extra))
        out += [P('Assessment', 'L'), P(v.get('assessment', '—')), P('Plan', 'L')] + bullets(v.get('plan', []))
        return out

    s = [P(case['title'], 'T'), P(case.get('subtitle', 'Mariveles Mental Wellness and General Hospital'), 'S'), Spacer(1, 4)]
    s.append(table([[k, v] for k, v in case['header']], [38 * mm, W - 38 * mm]))

    ic = case.get('initial_consult')
    if ic:
        if ic.get('hpi'):
            s.append(P('History of Present Illness', 'H'))
            for para in ic['hpi']: s += [P(para), Spacer(1, 2)]
        if ic.get('checklist'):
            s.append(P(ic.get('checklist_title', 'Features Elicited'), 'H'))
            items = ic['checklist'] + ([''] if len(ic['checklist']) % 2 else [])
            s.append(table([items[i:i + 2] for i in range(0, len(items), 2)], [W / 2, W / 2], shade=()))
        if ic.get('mse_table'):
            s.append(P('Mental Status Examination', 'H'))
            s.append(table(ic['mse_table'], [27 * mm, 74 * mm, 30 * mm, 51 * mm], shade=(0, 2)))
        for line in ic.get('mse_notes', []): s.append(P(line))
        if ic.get('diagnosis'): s += [P('Diagnosis', 'H'), P(ic['diagnosis'])]
        if ic.get('plan'): s += [P('Plan of Management', 'H')] + bullets(ic['plan'])
        if ic.get('disposition'): s += [P('Disposition', 'H'), P(ic['disposition'])]

    visits = case.get('visits', [])
    if visits and ic and case.get('visits_on_new_page', True): s.append(PageBreak())
    for v in visits: s += visit(v)

    s += [Spacer(1, 4), P(case.get('footnote', '[Brackets] = unclear in the chart; verify against the original. Identifying details omitted.'), 'N')]

    def foot(c, d):
        c.saveState(); c.setFont('Helvetica', 7.5); c.setFillColor(colors.grey)
        c.drawString(14 * mm, 7 * mm, FOOTER); c.drawRightString(196 * mm, 7 * mm, f'Page {d.page}'); c.restoreState()
    SimpleDocTemplate(out, pagesize=A4, leftMargin=14 * mm, rightMargin=14 * mm, topMargin=11 * mm, bottomMargin=12 * mm,
                      title=case['title']).build(s, onFirstPage=foot, onLaterPages=foot)

if __name__ == '__main__':
    case = json.load(open(sys.argv[1]))
    build(case, sys.argv[2], fs=case.get('font_size', 8.9))
