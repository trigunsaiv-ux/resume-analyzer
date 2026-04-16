from flask import Flask, render_template, request
import PyPDF2

app = Flask(__name__)

def extract_text(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

@app.route('/', methods=['GET', 'POST'])
def index():
    result = []
    suggestions = []
    score = 0

    if request.method == 'POST':
        file = request.files['resume']
        text = extract_text(file)

        skills = ["python", "java", "html", "css", "javascript"]
        found = []

        for skill in skills:
            if skill in text.lower():
                found.append(skill)

        score = len(found) * 20
        result = found   # 🔥 list ga pampthunnam

        # Suggestions
        if "python" not in text.lower():
            suggestions.append("Learn Python 🐍")

        if "java" not in text.lower():
            suggestions.append("Add Java ☕")

        if "html" not in text.lower():
            suggestions.append("Improve Frontend 🌐")

        if "sql" not in text.lower():
            suggestions.append("Learn SQL 🗄️")

    return render_template(
        'index.html',
        result=result,
        score=score,
        suggestions=suggestions
    )

if __name__ == '__main__':
    app.run(debug=True)