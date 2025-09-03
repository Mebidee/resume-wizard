import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def enhance_resume_with_openai(resume, job_description):
    prompt = f"""
You are a professional resume writer. Improve or generate a resume tailored to the job description below.

Resume:
{resume}

Job Description:
{job_description}

Return a professional, ATS-optimized resume tailored to the job.
"""

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a resume writing assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=1000
    )

    return response.choices[0].message.content
