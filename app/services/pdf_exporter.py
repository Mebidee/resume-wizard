# app/services/pdf_exporter.py
from weasyprint import HTML
from jinja2 import Template

def generate_pdf_from_text(text, output_path="resume.pdf"):
    html_template = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>Enhanced Resume</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                margin: 40px;
                line-height: 1.6;
                white-space: pre-wrap;
            }
            h1 {
                text-align: center;
            }
            .resume {
                border: 1px solid #ccc;
                padding: 20px;
                border-radius: 8px;
                background-color: #f9f9f9;
            }
        </style>
    </head>
    <body>
        <h1>Enhanced Resume</h1>
        <div class="resume">{{ resume_text }}</div>
    </body>
    </html>
    """
    template = Template(html_template)
    rendered_html = template.render(resume_text=text)
    HTML(string=rendered_html).write_pdf(output_path)
    return output_path
