import os
from celery import shared_task
from django.core.files.base import ContentFile
from io import BytesIO
from reportlab.lib.pagesizes import letter, landscape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from .models import Certificate


@shared_task
def generate_pdf_certificate_task(certificate_id):
    try:
        cert = Certificate.objects.get(verification_uuid=certificate_id)

        # Create an in-memory buffer for the PDF
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=landscape(letter), rightMargin=40, leftMargin=40, topMargin=60,
                                bottomMargin=40)

        styles = getSampleStyleSheet()

        # Custom Styles for the Certificate
        title_style = ParagraphStyle('CertTitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=34,
                                     leading=40, alignment=TA_CENTER)
        body_style = ParagraphStyle('CertBody', parent=styles['Normal'], fontName='Helvetica', fontSize=18, leading=24,
                                    alignment=TA_CENTER)
        meta_style = ParagraphStyle('CertMeta', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=12,
                                    leading=16, alignment=TA_CENTER)

        story = []
        story.append(Paragraph("CERTIFICATE OF COMPLETION", title_style))
        story.append(Spacer(1, 40))
        story.append(Paragraph("This is proudly presented to", body_style))
        story.append(Spacer(1, 20))
        story.append(Paragraph(f"<b>{cert.student.username or cert.student.email}</b>", title_style))
        story.append(Spacer(1, 20))
        story.append(Paragraph(f"for successfully completing the course", body_style))
        story.append(Spacer(1, 15))
        story.append(Paragraph(f"<b>{cert.course.title}</b>", body_style))
        story.append(Spacer(1, 50))
        story.append(Paragraph(f"Verification Code: {cert.verification_uuid}", meta_style))

        doc.build(story)

        # Save the in-memory file to S3 via Django models
        pdf_name = f"certificate_{cert.verification_uuid}.pdf"
        cert.pdf_file.save(pdf_name, ContentFile(buffer.getvalue()))
        cert.save()
        buffer.close()

    except Certificate.DoesNotExist as e:
        return str(e.error)
