from flask import Blueprint, render_template, request, send_file, current_app
import os
import pdfplumber  # use pdfplumber instead of PyPDF2
from werkzeug.utils import secure_filename
from app.services.enhancer import enhance_resume_with_openai
from app.services.pdf_exporter import generate_pdf_from_text

bp = Blueprint("main", __name__)

@bp.route('/')
def index():
    return render_template('index.html')

@bp.route('/enhance', methods=['POST'])
def enhance():
    # Define full paths
    upload_folder = os.path.join(current_app.root_path, "uploads")
    generated_folder = os.path.join(current_app.root_path, "generated")

    # Ensure the folders exist
    os.makedirs(upload_folder, exist_ok=True)
    os.makedirs(generated_folder, exist_ok=True)

    method = request.form.get("input_method")
    job_description = request.form.get("job_description")
    resume_text = ""

    if method == "upload":
        file = request.files["resume_file"]
        if file and file.filename:
            filename = secure_filename(file.filename)
            path = os.path.join(upload_folder, filename)
            file.save(path)

            try:
                if filename.lower().endswith(".pdf"):
                    with pdfplumber.open(path) as pdf:
                        resume_text = "\n".join(
                            page.extract_text() or '' for page in pdf.pages
                        )
                else:
                    with open(path, "r", encoding="utf-8", errors="ignore") as f:
                        resume_text = f.read()
            except Exception as e:
                print(f"Error extracting text: {e}")
                resume_text = ""

    elif method == "generate":
        resume_text = request.form.get("basic_info", "")

    # Sanitize resume text to avoid encoding issues
    resume_text = resume_text.encode("utf-8", "replace").decode("utf-8")

    # Enhance resume using OpenAI
    enhanced_resume = enhance_resume_with_openai(resume_text, job_description)

    # Generate enhanced resume PDF
    output_path = os.path.join(generated_folder, "enhanced_resume.pdf")
    generate_pdf_from_text(enhanced_resume, output_path)

    return send_file(output_path, as_attachment=True)
