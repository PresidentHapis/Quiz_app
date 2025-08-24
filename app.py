from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "quizsecret"

quiz =quiz = quiz = [
    {
        "question": "Kapan Proklamasi Kemerdekaan Indonesia dibacakan?",
        "options": ["17 Agustus 1945", "20 Mei 1908", "28 Oktober 1928", "1 Juni 1945"],
        "answer": "17 Agustus 1945"
    },
    {
        "question": "Siapakah yang membacakan teks Proklamasi Kemerdekaan Indonesia?",
        "options": ["Mohammad Hatta", "Soekarno", "Sutan Syahrir", "Ahmad Subardjo"],
        "answer": "Soekarno"
    },
    {
        "question": "Dimana Proklamasi Kemerdekaan Indonesia dibacakan?",
        "options": ["Istana Merdeka", "Jl. Pegangsaan Timur No.56 Jakarta", "Lapangan Ikada", "Gedung Pancasila"],
        "answer": "Jl. Pegangsaan Timur No.56 Jakarta"
    },
    {
        "question": "Siapakah tokoh yang mengetik naskah Proklamasi?",
        "options": ["Sayuti Melik", "Fatmawati", "Sutan Syahrir", "Mohammad Yamin"],
        "answer": "Sayuti Melik"
    },
    {
        "question": "Bendera yang dikibarkan saat Proklamasi dijahit oleh siapa?",
        "options": ["Fatmawati", "Cut Nyak Dien", "Kartini", "Dewi Sartika"],
        "answer": "Fatmawati"
    },
    {
        "question": "Siapakah yang menandatangani teks Proklamasi?",
        "options": ["Soekarno dan Mohammad Hatta", "Soekarno dan Sutan Syahrir", "Soekarno saja", "Mohammad Hatta saja"],
        "answer": "Soekarno dan Mohammad Hatta"
    },
    {
        "question": "Radio mana yang pertama kali menyiarkan berita Proklamasi?",
        "options": ["Radio Republik Indonesia (RRI)", "Radio Domei", "Radio Prambors", "Radio Elshinta"],
        "answer": "Radio Domei"
    },
    {
        "question": "Kapan naskah Proklamasi diketik?",
        "options": ["16 Agustus 1945 malam", "17 Agustus 1945 pagi", "20 Mei 1908", "1 Juni 1945"],
        "answer": "16 Agustus 1945 malam"
    },
    {
        "question": "Siapakah yang memimpin rapat PPKI pada 18 Agustus 1945?",
        "options": ["Mohammad Hatta", "Soekarno", "Ahmad Subardjo", "Sutan Syahrir"],
        "answer": "Soekarno"
    },
    {
        "question": "Apa nama kelompok pemuda yang mendesak Soekarno-Hatta untuk segera memproklamasikan kemerdekaan?",
        "options": ["Golongan tua", "Barisan Pelopor", "Golongan muda", "Tentara PETA"],
        "answer": "Golongan muda"
    }
]



@app.route("/")
def index():
    session['score'] = 0
    session['question_index'] = 0
    return render_template("index.html")

@app.route("/quiz", methods=["GET", "POST"])
def quiz_page():
    question_index = session.get('question_index', 0)

    if request.method == "POST":
        selected_answer = request.form.get("answer")
        if selected_answer == quiz[question_index]['answer']:
            session['score'] += 1
        session['question_index'] += 1
        question_index = session['question_index']

        if question_index >= len(quiz):
            return redirect(url_for("result"))

    if question_index < len(quiz):
        question = quiz[question_index]
        return render_template("quiz.html", question=question, index=question_index+1, total=len(quiz))

@app.route("/result")
def result():
    score = session.get('score', 0)
    total = len(quiz)
    return render_template("result.html", score=score, total=total)

if __name__ == "__main__":
    app.run(debug=True)
