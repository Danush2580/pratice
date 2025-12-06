from flask import Flask, render_template_string, request, redirect, url_for, session, send_file


app = Flask(__name__)
app.secret_key = "ceh2025_secretkey"

# 🚨 THIS LINE IS MANDATORY to fix `enumerate` issue:
app.jinja_env.globals.update(enumerate=enumerate)




from flask import Flask, render_template_string, request, redirect, url_for, session, send_file
import json, random, os
from fpdf import FPDF
from io import BytesIO

app = Flask(__name__)
app.secret_key = "ceh2025_secretkey"

MODULES = [
    {
        "id": 1,
        "title": "Introduction to Ethical Hacking",
        "content": "Ethical hacking involves authorized probing of systems to identify vulnerabilities.\n- Black/White/Grey hat distinctions\n- Five hacking phases\n- Laws: GDPR, HIPAA, etc.",
        "questions": [
            {"q": "Which phase focuses on information gathering?", "options": ["Scanning", "Reconnaissance", "Gaining Access", "Covering Tracks"], "answer": 1, "difficulty": "Easy"},
            {"q": "Which law impacts handling personal health data in hacking?", "options": ["HIPAA", "GDPR", "PCI DSS", "FERPA"], "answer": 0, "difficulty": "Medium"}
        ]
    },
    {
        "id": 2,
        "title": "Footprinting & Reconnaissance",
        "content": "Reconnaissance involves collecting data via OSINT tools (Maltego, recon-ng, Google Dorking).\nCountermeasures include limiting public data and using monitoring.",
        "questions": [
            {"q": "Which tool draws relationship graphs from public data?", "options": ["Nmap", "Nikto", "Maltego", "Hydra"], "answer": 2, "difficulty": "Easy"},
            {"q": "Which of these is an _active_ footprinting method?", "options": ["WHOIS lookup", "Ping sweep", "Google search", "Wayback Machine"], "answer": 1, "difficulty": "Medium"},
            {"q": "Which countermeasure best thwarts Google dorks on a site?", "options": ["robots.txt", "Disable ICMP", "SSL only", "Change IP"], "answer": 0, "difficulty": "Hard"}
        ]
    },
    # ... Add rest of modules up to 20 in a similar manner, each with questions ...
    {
        "id": 20,
        "title": "Cryptography",
        "content": "Cryptography secures data via ciphers (symmetric/asymmetric), hashes, PKI, SSL/TLS.\nAES, DES (symmetric), RSA (asymmetric).\nHash: MD5, SHA-2; Digital signatures.",
        "questions": [
            {"q": "Which of these is asymmetric?", "options": ["AES", "RSA", "SHA-1", "MD5"], "answer": 1, "difficulty": "Easy"},
            {"q": "A hash collision in MD5 means:", "options": ["Two inputs, same output", "Key reused", "Weak encryption", "Padding flaw"], "answer": 0, "difficulty": "Medium"}
        ]
    }
]

PROGRESS_FILE = "ceh_progress.json"
if not os.path.exists(PROGRESS_FILE):
    with open(PROGRESS_FILE, "w") as f:
        json.dump({"history": []}, f)

# TEMPLATES
main_tpl = '''
<!doctype html>
<title>CEH v13 Study App</title>
<h1>CEH v13 Blueprint Study Suite</h1>
<ul>
  <li><a href="/">Study Modules</a></li>
  <li><a href="/quiz">Quiz/Test Mode</a></li>
  <li><a href="/progress">Progress</a></li>
</ul>
<hr>
{% block content %}{% endblock %}
'''

@app.route("/")
def home():
    return render_template_string(main_tpl + '''
    <h2>All Modules</h2>
    <ul>
    {% for mod in modules %}
        <li>
          <a href="{{ url_for('module', modid=mod.id) }}">{{ mod.id }}. {{ mod.title }}</a>
        </li>
    {% endfor %}
    </ul>
    ''', modules=MODULES)

@app.route("/module/<int:modid>")
def module(modid):
    mod = next(m for m in MODULES if m["id"] == modid)
    return render_template_string(main_tpl + '''
    <h2>{{mod.title}}</h2>
    <pre style="white-space: pre-wrap;">{{mod.content}}</pre>
    <form action="{{ url_for('pdf_mod', modid=modid) }}" method="post">
      <button type="submit">Export as PDF</button>
    </form>
    <h3>Quiz for this Module</h3>
    <ul>
    {% for q in mod.questions %}
      <li>{{q['q']}}<br>
        {% for idx, opt in enumerate(q['options']) %}
           {{'ABCD'[idx]}}. {{opt}}<br>
        {% endfor %}
        <i>Difficulty: {{q['difficulty']}}</i>
        <br><strong>Answer: {{q['options'][q['answer']]}}</strong><br><br>
      </li>
    {% endfor %}
    </ul>
    <a href="/">Back to Modules</a>
    ''', mod=mod, modid=modid)

@app.route("/module/<int:modid>/pdf", methods=["POST"])
def pdf_mod(modid):
    mod = next(m for m in MODULES if m["id"] == modid)
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, f"Module {mod['id']}: {mod['title']}", ln=1)
    pdf.set_font("Arial", "", 12)
    pdf.multi_cell(0, 10, mod["content"])
    pdf.ln(5)
    pdf.set_font("Arial", "B", 13)
    pdf.cell(0, 10, "Sample Question(s):", ln=1)
    pdf.set_font("Arial", "", 12)
    for q in mod["questions"]:
        pdf.multi_cell(0, 10, f"Q: {q['q']}\n" + "\n".join(
            [f"{chr(65+i)}. {opt}" for i, opt in enumerate(q["options"])]
        ) + f"\nAnswer: {q['options'][q['answer']]}\n")
        pdf.ln(2)
    buf = BytesIO()
    pdf.output(buf)
    buf.seek(0)
    return send_file(buf, mimetype="application/pdf", download_name=f"Module_{modid}_{mod['title']}.pdf", as_attachment=True)

@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    if request.method == "GET":
        allqs = []
        for mod in MODULES:
            allqs.extend([(mod["title"], q) for q in mod["questions"]])
        sampled = random.sample(allqs, min(20, len(allqs)))
        session["quiz"] = [{"module": mod, "q": q["q"], "options": q["options"], "answer": q["answer"], "user": None} for mod, q in sampled]
        session["idx"] = 0
        return redirect(url_for("quiz"))
    else:
        i = session["idx"]
        data = session["quiz"]
        prev = None
        if request.form.get("selected"):
            data[i]["user"] = int(request.form["selected"])
            session["quiz"] = data
            session["idx"] = i + 1
            prev = i
        if session["idx"] >= len(data):
            score = sum(1 for d in data if d["user"] == d["answer"])
            # Save progress
            with open(PROGRESS_FILE) as f: prog = json.load(f)
            prog["history"].append({"score": score, "total": len(data), "quiz": data})
            with open(PROGRESS_FILE, "w") as f: json.dump(prog, f, indent=2)
            return render_template_string(main_tpl + '''
            <h2>Results</h2>
            <h4>You scored {{score}} out of {{total}}</h4>
            <table border="1" cellpadding="6">
                <tr><th>No</th><th>Module</th><th>Question</th><th>Your Answer</th><th>Correct</th><th>Status</th></tr>
                {% for n, d in enumerate(data,1) %}
                    <tr>
                      <td>{{n}}</td><td>{{d.module}}</td><td>{{d.q}}</td>
                      <td>{{d.options[d.user] if d.user is not none else '?'}}</td>
                      <td>{{d.options[d.answer]}}</td>
                      <td>{% if d.user==d.answer %}<b style="color:green">✔</b>{% else %}<b style="color:red">✗</b>{% endif %}</td>
                    </tr>
                {% endfor %}
            </table>
            <a href="{{url_for('quiz')}}">Try New Mock Quiz</a><br>
            <a href="{{url_for('home')}}">Back to Home</a>
            ''', score=score, total=len(data), data=data)
        else:
            qd = data[session["idx"]]
            return render_template_string(main_tpl + '''
            <h2>Mock Test: Question {{no}} of {{total}}</h2>
            <form method="POST">
                <b>{{qd.q}}</b><br>
                {% for idx, opt in enumerate(qd.options) %}
                  <input type="radio" name="selected" value="{{idx}}" required> {{'ABCD'[idx]}}. {{opt}}<br>
                {% endfor %}
                <button type="submit">Next</button>
            </form>
            {% if prev is not none %}
                <div style="background:#eef;padding:5px;margin:6px;">
                Previous Answer: <b>{{data[prev].options[data[prev].user] if data[prev].user is not none else "?"}}</b>
                {% if data[prev].user == data[prev].answer %}
                    <span style="color:green">Correct!</span>
                {% elif data[prev].user is not none %}
                    <span style="color:red">Wrong — Correct is <b>{{data[prev].options[data[prev].answer]}}</b></span>
                {% endif %}
                </div>
            {% endif %}
            <a href="{{url_for('home')}}">Back to home</a>
            ''', qd=qd, no=session["idx"]+1, total=len(data), data=data, prev=prev)

@app.route("/progress")
def progress():
    with open(PROGRESS_FILE) as f: prog = json.load(f)
    return render_template_string(main_tpl + '''
    <h2>Quiz/Mock Test Progress</h2>
    <table border="1" cellpadding="6">
      <tr><th>No.</th><th>Score</th><th>Total</th></tr>
      {% for i, d in enumerate(hist,1) %}
         <tr><td>{{i}}</td><td style="color:{{'green' if d.score>16 else 'red'}};">{{d.score}}</td><td>{{d.total}}</td></tr>
      {% endfor %}
    </table>
    <br>
    <a href="/">Back to Home</a>
    ''', hist=prog["history"])

if __name__ == "__main__":
    app.run(debug=True)
