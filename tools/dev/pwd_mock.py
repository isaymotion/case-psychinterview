from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, Color
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY

F = '/usr/share/fonts/truetype/liberation/LiberationSerif-'
for n, f in [('S', 'Regular'), ('SB', 'Bold'), ('SI', 'Italic'), ('SBI', 'BoldItalic')]:
    pdfmetrics.registerFont(TTFont(n, F + f + '.ttf'))
D = '/usr/share/fonts/truetype/dejavu/'
pdfmetrics.registerFont(TTFont('D', D + 'DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DB', D + 'DejaVuSans-Bold.ttf'))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily('D', normal='D', bold='DB', italic='D', boldItalic='DB')
registerFontFamily('S', normal='S', bold='SB', italic='SI', boldItalic='SBI')

INK = HexColor('#1B2A3A'); GREY = HexColor('#5A6675'); TEAL = HexColor('#0F766E'); FILL = HexColor('#1D4ED8')
W, H = letter; M = 64
c = canvas.Canvas('./PWD-Certificate-of-Disability-mock.pdf', pagesize=letter)
c.setTitle('Certificate of Disability (mock)'); c.setAuthor('PsychInterview')

def watermark():
    c.saveState(); c.setFillColor(Color(0.85, 0.1, 0.1, alpha=0.07)); c.setFont('DB', 64)
    c.translate(W/2, H/2); c.rotate(35); c.drawCentredString(0, 0, 'SAMPLE ONLY'); c.restoreState()

def box(x, y, checked, label, size=10.5):
    c.setStrokeColor(INK); c.setLineWidth(0.8); c.rect(x, y-1, 9, 9)
    if checked:
        c.setFillColor(FILL); c.setFont('DB', 10); c.drawString(x+1.2, y, '✓')
    c.setFillColor(INK); c.setFont('S', size); c.drawString(x+14, y, label)

def line_field(x, y, w, label, value, lw=None):
    c.setFont('SB', 10.5); c.setFillColor(INK); c.drawString(x, y, label)
    lw = lw or c.stringWidth(label, 'SB', 10.5) + 4
    c.setLineWidth(0.5); c.setStrokeColor(GREY); c.line(x+lw, y-2, x+w, y-2)
    c.setFont('D', 10); c.setFillColor(FILL); c.drawString(x+lw+3, y, value)

# ---------------- Page 1: the certificate ----------------
watermark()
c.drawImage('./logoLeft.png', M, H-118, 60, 60, mask='auto')
c.drawImage('./logoRight.png', W-M-60, H-118, 60, 60, mask='auto')
c.setFillColor(INK)
c.setFont('S', 10); c.drawCentredString(W/2, H-66, 'Republic of the Philippines · Department of Health')
c.setFont('SB', 12); c.drawCentredString(W/2, H-82, 'MARIVELES MENTAL WELLNESS AND GENERAL HOSPITAL')
c.setFont('S', 11); c.drawCentredString(W/2, H-96, 'Department of Psychiatry')
c.setFont('S', 9.5); c.setFillColor(GREY); c.drawCentredString(W/2, H-109, 'Mariveles, Bataan')
c.setStrokeColor(INK); c.setLineWidth(1.2); c.line(M, H-124, W-M, H-124)

c.setFillColor(INK); c.setFont('SB', 17); c.drawCentredString(W/2, H-152, 'CERTIFICATE OF DISABILITY')
c.setFont('SI', 10); c.setFillColor(GREY)
c.drawCentredString(W/2, H-166, 'For application or renewal of a Persons with Disability Identification Card (PWD ID)')

y = H-194
line_field(W-M-190, y, 190, 'Date: ', 'December 17, 2026')
y -= 24
line_field(M, y, 330, 'Name: ', 'Jose Protacio M. Santos')
line_field(M+342, y, W-2*M-342, 'Record No.: ', 'SAMPLE-0002')
y -= 20
line_field(M, y, 110, 'Age: ', '32')
line_field(M+122, y, 120, 'Sex: ', 'Male')
line_field(M+254, y, W-2*M-254, 'Date of birth: ', 'March 3, 1994')
y -= 20
line_field(M, y, W-2*M, 'Address: ', 'Purok 3, Barangay Sample, Mariveles, Bataan')

body = ParagraphStyle('b', fontName='S', fontSize=11, leading=15, alignment=TA_JUSTIFY, textColor=INK)
def para(txt, y, h=200):
    p = Paragraph(txt, body); w, hh = p.wrap(W-2*M, h); p.drawOn(c, M, y-hh); return y-hh
y -= 16
y = para('This is to certify that the above-named patient has been under the care of this Department as an '
         '<font color="#1D4ED8" name="D" size="10">outpatient since August 2026</font> and was last examined on '
         '<font color="#1D4ED8" name="D" size="10">December 10, 2026</font>, with the following findings:', y)

y -= 18; c.setFont('SB', 11); c.setFillColor(INK); c.drawString(M, y, 'Diagnosis:')
c.setFont('D', 10); c.setFillColor(FILL); c.drawString(M+66, y, 'Schizophrenia, continuous (DSM-5-TR); F20.9 (ICD-10)')

y -= 22; c.setFont('SB', 11); c.setFillColor(INK); c.drawString(M, y, 'Type of disability')
c.setFont('SI', 9); c.setFillColor(GREY); c.drawString(M+98, y, '(as listed on the Philippine Registry Form for PWD)')
types = [('Deaf or Hard of Hearing', 0), ('Intellectual Disability', 0), ('Learning Disability', 0),
         ('Mental Disability', 0), ('Physical (Orthopedic) Disability', 0), ('Psychosocial Disability', 1),
         ('Speech and Language Impairment', 0), ('Visual Disability', 0), ('Cancer (RA 11215)', 0),
         ('Rare Disease (RA 10747)', 0)]
y -= 18
for i, (t, chk) in enumerate(types):
    col, row = i % 2, i // 2
    box(M + 10 + col*240, y - row*16, chk, t)
y -= 5*16 + 6

c.setFont('SB', 11); c.setFillColor(INK); c.drawString(M, y, 'Cause of disability:')
box(M+120, y, 0, 'Congenital / Inborn'); box(M+250, y, 1, 'Acquired')
c.setFont('S', 10.5); c.drawString(M+330, y, '—'); c.setFont('D', 10); c.setFillColor(FILL); c.drawString(M+345, y, 'chronic illness')

y -= 22; c.setFont('SB', 11); c.setFillColor(INK); c.drawString(M, y, 'Expected duration:')
box(M+120, y, 1, 'Permanent / long-term'); box(M+280, y, 0, 'Re-evaluate on: ____________')

y -= 24; c.setFont('SB', 11); c.setFillColor(INK); c.drawString(M, y, 'Functional limitations:')
y -= 4
y = para('<font color="#1D4ED8" name="D" size="10">Needs reminders and supervision to take medicines regularly; '
         'cannot keep a regular job because of persistent negative symptoms and reduced attention; '
         'limited social functioning outside the family. Relapsed in October 2026 after missed doses.</font>', y)

y -= 14
y = para('This certification is issued upon the request of '
         '<font color="#1D4ED8" name="D" size="10">the patient and his mother</font> in support of his application for a '
         'Persons with Disability Identification Card and the privileges granted under Republic Act No. 7277 '
         '(Magna Carta for Persons with Disability), as amended by RA 9442 and RA 10754, and related laws. '
         'It is not intended for medico-legal purposes.', y)

# signatures
y -= 56
def sign(x, title, sub):
    c.setStrokeColor(INK); c.setLineWidth(0.7); c.line(x, y, x+210, y)
    c.setFont('SB', 10.5); c.setFillColor(INK); c.drawCentredString(x+105, y-13, title)
    c.setFont('S', 9.5); c.drawCentredString(x+105, y-26, sub)
    c.drawCentredString(x+105, y-39, 'PRC Lic. No. ____________')
    c.drawCentredString(x+105, y-52, 'PTR No. ____________  Date/Place: ________')
sign(M, 'Resident Physician, MD', 'Department of Psychiatry')
sign(W-M-210, 'Attending Psychiatrist, MD', 'Specialist in Psychiatry')

c.setFont('SI', 8.5); c.setFillColor(GREY)
c.drawCentredString(W/2, 30, 'Mock layout for review only. Fictional sample patient. Blue text = filled in by the app or the resident.')
c.showPage()

# ---------------- Page 2: how it would work in PsychInterview ----------------
c.setFillColor(TEAL); c.setFont('DB', 15); c.drawString(M, H-70, 'How it could work in PsychInterview')
c.setFillColor(INK); c.setFont('D', 9.5)
c.drawString(M, H-88, 'New document "PWD certificate" on Home, listed after Clinical abstract and Discharge summary.')

hs = ParagraphStyle('h', fontName='DB', fontSize=9, leading=11, textColor=HexColor('#FFFFFF'))
cs = ParagraphStyle('c', fontName='D', fontSize=8.8, leading=11.5, textColor=INK)
rows = [['Section', 'Fields', 'Filled from'],
 ['A  Institution', 'Hospital, department, address', 'Remembered on the device (same as Medical certificate)'],
 ['1  Patient', 'Name, age, sex, date of birth, address, record no.', 'The patient\'s case, abstract or latest OPD note'],
 ['2  Care', 'Inpatient / outpatient, under care since, last examined', 'Admission and visit dates already in the record'],
 ['3  Diagnosis', 'Diagnosis (DSM-5-TR / ICD-10)', 'Final diagnosis from the case, discharge summary or OPD note'],
 ['4  Disability', 'Type (10 PWD registry categories, psychosocial pre-ticked for psychiatric diagnoses); cause (congenital / acquired + reason); expected duration or re-evaluation date', 'Typed (quick taps)'],
 ['5  Function', 'Functional limitations: self-care, work or school, social life, need for supervision', 'Typed; hints offer short sentences to tap'],
 ['6  Request', 'Requested by, date issued', 'Patient by default; today\'s date'],
 ['7  Signing physicians', 'Resident and attending: name, title, PRC Lic. No., PTR No.', 'PRC and PTR remembered per physician on this device'],
 ['8  Preview', 'How the certificate reads', 'Export to Word (letter like the Medical certificate), PDF'],
]
data = [[Paragraph(x, hs if i == 0 else cs) for x in r] for i, r in enumerate(rows)]
t = Table(data, colWidths=[92, 210, W-2*M-302])
t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), TEAL), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [HexColor('#FFFFFF'), HexColor('#F1F5F9')]),
    ('GRID', (0, 0), (-1, -1), 0.4, HexColor('#CBD5E1')), ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 5)]))
tw, th = t.wrap(W-2*M, 600); t.drawOn(c, M, H-104-th)

y = H-124-th
notes = ['<b>Why these fields:</b> LGU disability offices ask for a Certificate of Disability from a specialist for non-apparent disabilities '
         '(psychosocial included). They check the diagnosis, the type of disability, the doctor\'s name and PRC and PTR numbers; some also look for functional limitations.',
         '<b>Format varies by city:</b> some PDAOs (e.g. Imus, Quezon City) hand out their own form. The app\'s version is a hospital letter like the Medical certificate; '
         'residents can still copy its wording onto a city\'s form.',
         '<b>Privacy:</b> the diagnosis appears on the certificate, so the same consent reminder as the Medical certificate would show.',
         '<b>Your call:</b> keep the attending signature? add PTR? use a different title (e.g. "Certificate of Psychosocial Disability")? any wording your department already uses?']
ns = ParagraphStyle('n', fontName='D', fontSize=9, leading=12.5, textColor=INK)
for n in notes:
    p = Paragraph(n, ns); w, hh = p.wrap(W-2*M, 200); p.drawOn(c, M, y-hh); y -= hh + 8
c.save()
