#!/usr/bin/env python3
"""Generate the styled HOFLASI Gap Analysis PDF using reportlab."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY

def generate():
    doc = SimpleDocTemplate(
        "HOFLASI_Gap_Analysis_Dec2026.pdf",
        pagesize=A4,
        rightMargin=18*mm, leftMargin=18*mm, topMargin=16*mm, bottomMargin=16*mm
    )
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name='MainTitle', fontSize=18, leading=22, textColor=HexColor('#14532d'), fontName='Helvetica-Bold', spaceAfter=4, alignment=TA_CENTER))
    styles.add(ParagraphStyle(name='SubTitle', fontSize=10, leading=13, textColor=HexColor('#475569'), fontName='Helvetica', spaceAfter=12, alignment=TA_CENTER))
    styles.add(ParagraphStyle(name='SectionHead', fontSize=12, leading=15, textColor=HexColor('#166534'), fontName='Helvetica-Bold', spaceBefore=12, spaceAfter=6))
    styles.add(ParagraphStyle(name='BodyText2', fontSize=9, leading=12, textColor=HexColor('#1e293b'), fontName='Helvetica', alignment=TA_JUSTIFY, spaceAfter=6))
    styles.add(ParagraphStyle(name='Small', fontSize=8, leading=10, textColor=HexColor('#64748b'), fontName='Helvetica'))
    styles.add(ParagraphStyle(name='TableHeader', fontSize=8, leading=10, textColor=white, fontName='Helvetica-Bold'))
    styles.add(ParagraphStyle(name='TableCell', fontSize=7.5, leading=9.5, textColor=HexColor('#1e293b'), fontName='Helvetica'))

    story = []
    story.append(Paragraph("HOFLASI DIGITISATION WATCHDOG", styles['MainTitle']))
    story.append(Paragraph("Independent Gap Analysis Report — December 2026", styles['SubTitle']))
    story.append(Paragraph("Project: Housing Finance, Lands and Sustainable Investments (HOFLASI) • World Bank P513352<br/>Component 2: Land Administration Reforms • Report Date: 19 December 2026", styles['Small']))
    story.append(Spacer(1, 6))
    story.append(HRFlowable(width="100%", thickness=1.5, color=HexColor('#16a34a'), spaceAfter=10))

    story.append(Paragraph("1. Executive Snapshot", styles['SectionHead']))
    story.append(Paragraph("HOFLASI launched on schedule on 16 November 2026. The first operational milestone — reconnaissance and needs assessment of 18 land registries across eight counties — was completed within the announced window (16–27 November). The next critical-path item (comprehensive independent assessment of Ardhisasa) entered formal procurement; the Expression of Interest closed on 17 December 2026. Overall digitisation readiness remains early (~12 % of the five-year horizon).", styles['BodyText2']))

    story.append(Paragraph("2. Verified Public Milestones vs Expected Timeline", styles['SectionHead']))
    header = [Paragraph("<b>Milestone</b>", styles['TableHeader']), Paragraph("<b>Target / Window</b>", styles['TableHeader']), Paragraph("<b>Status (19 Dec 2026)</b>", styles['TableHeader']), Paragraph("<b>Gap / Risk</b>", styles['TableHeader'])]
    data = [header]
    rows = [
        ["Project Launch & Field Flag-off", "16 Nov 2026", "Completed", "None"],
        ["Needs Assessment (18 registries)", "16–27 Nov 2026", "Completed", "None"],
        ["Ardhisasa Assessment EOI", "Dec 2026", "Closed 17 Dec 2026", "On track"],
        ["Award of Ardhisasa Contract", "Expected Q1 2027", "Not yet public", "Monitor"],
        ["Digitisation Manual Consultancy", "Procurement pipeline", "Pending", "Low–medium"],
        ["First ICT packages (priority registries)", "2027", "Pipeline", "Medium"],
        ["Geodetic / CORS infrastructure", "2027", "Pipeline", "Medium"],
        ["Nationwide registry acceleration", "2026–2031", "Early stage", "High structural gap"],
    ]
    for r in rows:
        data.append([Paragraph(c, styles['TableCell']) for c in r])
    t = Table(data, colWidths=[55*mm, 35*mm, 40*mm, 30*mm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#166534')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 7.5),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 6),
        ('TOPPADDING', (0, 0), (-1, 0), 6),
        ('BACKGROUND', (0, 1), (-1, -1), HexColor('#f0fdf4')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [HexColor('#f0fdf4'), HexColor('#ffffff')]),
        ('GRID', (0, 0), (-1, -1), 0.4, HexColor('#86efac')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 1), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 4),
    ]))
    story.append(t)
    story.append(Spacer(1, 8))

    story.append(Paragraph("3. Key Observations", styles['SectionHead']))
    story.append(Paragraph("1. <b>Execution discipline so far is good</b> on the soft-start activities (launch and needs assessment).", styles['BodyText2']))
    story.append(Paragraph("2. <b>The real test begins with the Ardhisasa assessment and subsequent system upgrades</b>. Any slippage here will cascade into ICT rollout and policy workstreams.", styles['BodyText2']))
    story.append(Paragraph("3. <b>Public transparency is still limited</b>. Needs-assessment findings have not been published. Detailed progress indicators against the World Bank results framework are not yet in open, easily consumable form.", styles['BodyText2']))
    story.append(Paragraph("4. <b>Commercial signal</b>: Banks, KMRC and large developers still lack county-level forecasts of when high-volume registries will become fully reliable digital environments. This information asymmetry is the core premium product of the Watchdog.", styles['BodyText2']))

    story.append(Paragraph("4. Recommended Watch Items (Next 90 Days)", styles['SectionHead']))
    story.append(Paragraph("• Publication of Ardhisasa assessment contract award and inception report<br/>• Any public release of the November needs-assessment findings<br/>• Movement of digitisation manual and ICT RFQs to award stage<br/>• Official communication on geo-referencing and survey infrastructure timelines", styles['BodyText2']))

    story.append(Spacer(1, 10))
    story.append(HRFlowable(width="100%", thickness=0.8, color=HexColor('#94a3b8'), spaceAfter=6))
    story.append(Paragraph("<b>Disclaimer</b>: This is an independent analysis derived solely from publicly available sources (State Department for Lands announcements, World Bank documents, tender notices). It is not an official government or World Bank product. Full detailed forecasts, county risk scores and proprietary models are available under the Premium Intelligence tier of the HOFLASI Digitisation Watchdog.", styles['Small']))
    story.append(Spacer(1, 4))
    story.append(Paragraph("Generated by HOFLASI Digitisation Watchdog • Independent Civic-Tech • 19 December 2026", styles['Small']))

    doc.build(story)
    print("PDF generated: HOFLASI_Gap_Analysis_Dec2026.pdf")

if __name__ == "__main__":
    generate()
