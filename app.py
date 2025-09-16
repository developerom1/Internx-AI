from flask import Flask, render_template, request, send_file
import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import uuid

app = Flask(__name__)

# Simple AI-like roadmap generation using templates
def generate_roadmap(name, current_role, current_ctc, desired_role, desired_ctc):
    roadmap = f"""
Personalized Career Roadmap for {name}

Current Position: {current_role} with CTC {current_ctc}
Desired Position: {desired_role} with CTC {desired_ctc}

Step 1: Assess Current Skills and Identify Gaps
- Evaluate your current skill set against the requirements for {desired_role}.
- Identify key areas for improvement, such as technical skills, soft skills, or certifications.

Step 2: Set Clear Goals and Milestones
- Short-term: Complete relevant online courses or certifications within 3-6 months.
- Medium-term: Gain practical experience through projects or internships.
- Long-term: Achieve the desired role within 1-2 years.

Step 3: Leverage InternX-AI Resources
- Utilize InternX-AI's personalized learning paths tailored to your career goals.
- Participate in AI-driven mentorship programs to accelerate your progress.
- Access exclusive job opportunities and networking events provided by InternX-AI.

Step 4: Continuous Learning and Networking
- Stay updated with industry trends and technologies.
- Build a professional network through InternX-AI's community.
- Seek feedback and iterate on your career plan regularly.

By following this roadmap and utilizing InternX-AI's tools, you can transition from {current_role} to {desired_role} with increased CTC from {current_ctc} to {desired_ctc}.
"""
    return roadmap.strip()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    name = request.form['name']
    current_role = request.form['current_role']
    current_ctc = request.form['current_ctc']
    desired_role = request.form['desired_role']
    desired_ctc = request.form['desired_ctc']

    # Generate roadmap using template
    roadmap = generate_roadmap(name, current_role, current_ctc, desired_role, desired_ctc)

    # Create PDF
    pdf_filename = f"{uuid.uuid4()}.pdf"
    pdf_path = os.path.join('static', 'pdfs', pdf_filename)
    os.makedirs(os.path.dirname(pdf_path), exist_ok=True)

    c = canvas.Canvas(pdf_path, pagesize=letter)
    c.drawString(100, 750, f"Candidate: {name}")
    c.drawString(100, 730, f"Current Role: {current_role}")
    c.drawString(100, 710, f"Current CTC: {current_ctc}")
    c.drawString(100, 690, f"Desired Role: {desired_role}")
    c.drawString(100, 670, f"Desired CTC: {desired_ctc}")
    c.drawString(100, 650, "Personalized Roadmap:")
    y = 630
    for line in roadmap.split('\n'):
        c.drawString(100, y, line)
        y -= 20
        if y < 50:
            c.showPage()
            y = 750
    c.save()

    return render_template('result.html', name=name, current_role=current_role, current_ctc=current_ctc, desired_role=desired_role, desired_ctc=desired_ctc, roadmap=roadmap, pdf_filename=pdf_filename)

@app.route('/download/<filename>')
def download(filename):
    path = os.path.join('static', 'pdfs', filename)
    return send_file(path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
