from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import cm
from datetime import datetime

SEVERITY_COLORS = {
    'CRITICAL': colors.HexColor('#FF4444'),
    'HIGH':     colors.HexColor('#FF8800'),
    'MEDIUM':   colors.HexColor('#FFCC00'),
    'LOW':      colors.HexColor('#44BB44'),

}
def generer_rapport(rapport, output_file='rapport_audit.pdf'):
    doc = SimpleDocTemplate('rapport_audit.pdf', pagesize=A4)
    styles = getSampleStyleSheet()
    story = []
    texte = Paragraph("Secureaudit - Rapport d'audit de sécurité", styles['Title'])
    story.append(texte)
    story.append(Spacer(1, 0.5*cm))

    date = datetime.now().strftime('%d/%m/%Y %H:%M')
    data = [
        ['Cible',           rapport['ip']],
        ['Date',            date],
        ['Score',           f"{rapport['score']}/100"],
        ['Note',            rapport['note']],
        ['Checks échoués',  f"{rapport['checks_fail']}/{rapport['total_checks']}"],
    ]
    table_data = Table(data, colWidths=[4*cm, 12*cm])
    table_data.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,-1), colors.HexColor('#333333')),
        ('TEXTCOLOR', (0,0), (0,-1), colors.white),
        ('FONTNAME', (0,0), (-1,-1), 'Helvetica'),
        ('FONTSIZE', (0,0), (-1,-1), 11),
        ('GRID', (0,0), (-1,-1), 0.5, colors.grey),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(table_data)
    story.append(Spacer(1, 1*cm))
    story.append(Paragraph("<b>Failles détectées</b>", styles['Heading2']))
    story.append(Spacer(1, 0.3*cm))

    for r in rapport['resultats']:
        couleur = SEVERITY_COLORS.get(r['severity'], colors.grey)
        texte = f"[{r['severity']}] {r['check']}"
        story.append(Paragraph(f"<font color='{couleur.hexval()}'><b>{texte}</b></font>", styles['Normal']))
        story.append(Paragraph(f"→ {r['detail']}", styles['Normal']))
        story.append(Spacer(1, 0.3*cm))

    doc.build(story)
    #print(f"[*] Rapport généré : {output_file}")
