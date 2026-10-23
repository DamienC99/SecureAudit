from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import cm

def generer_essaie(essaie, output_file='essaie.pdf'):
    doc = SimpleDocTemplate('essaie.pdf', pagesize=A4)
    styles = getSampleStyleSheet()
    story = []
    texte = Paragraph("Top 5 des jeux vidéo les plus vendus", styles['Title'])
    story.append(texte)
    story.append(Spacer(1, 0.5*cm))

    data = [
        ['Rang', 'Jeu', 'Copies vendues'],
        ['1', 'Minecraft', '238 millions'],
        ['2', 'GTA V', '185 millions'],
        ['3', 'Tetris', '170 millions'],
        ['4', 'Wii Sports', '82 millions'],
        ['5', 'PUBG', '75 million'],
    ]
    table_data = Table(data, colWidths=[2*cm, 8*cm, 6*cm])
    table_data.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#333333')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('GRID', (0,0), (-1,-1), 0.5, colors.grey),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(table_data)
    story.append(Spacer(1, 1*cm))
    story.append(Paragraph("<b>Source : Wikipedia 2024</b>", styles['Normal']))

    doc.build(story)
    print(f"[*] Essaie généré : {output_file}")

if __name__ == "__main__":
    generer_essaie({})
