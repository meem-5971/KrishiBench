from flask import Flask, render_template

app = Flask(__name__)

TOTAL_QUESTIONS = 40_780

SAMPLE_QUESTION = {
    "text": "@Hajera Begom রেজাল্ট কেমন পাচ্ছেন বানানো নিম কীটনাশক ব্যবহার করে?",
    "video_title": "নিম কীটনাশক, রোগ পোকার যম - বাড়িতে অতি সহজেই তৈরি করুন",
    "context": "এই ভিডিওতে বাগানিদের জন্য সহজ উপায়ে নিম কীটনাশক তৈরির ঘরোয়া পদ্ধতি দেখানো হয়েছে।",
    "script": "বাংলা",
}

SAMPLE_ANSWERS = [
    {
        "label": "Answer A",
        "text": "ভিডিওতে তৈরি পদ্ধতিটি দেখানো হয়েছে, তবে ব্যবহারকারীর ফলাফল সম্পর্কে নির্দিষ্ট তথ্য নেই। ব্যবহার করার পর গাছের অবস্থা দেখে ফলাফল জানানো যেতে পারে।",
    },
    {
        "label": "Answer B",
        "text": "নিম কীটনাশক ব্যবহার করে ফলাফল কেমন হয়েছে, তা জানতে যিনি ব্যবহার করেছেন তাঁর অভিজ্ঞতা বা গাছের বর্তমান অবস্থা জানা প্রয়োজন।",
    },
    {
        "label": "Answer C",
        "text": "ভিডিওর প্রসঙ্গ অনুযায়ী এটি ঘরে তৈরি নিম কীটনাশক নিয়ে। ফলাফল নির্ভর করে কীভাবে বানানো ও প্রয়োগ করা হয়েছে তার ওপর; নির্দিষ্ট ফল জানতে ব্যবহারকারীর কাছ থেকে অভিজ্ঞতা জানতে হবে।",
    },
    {
        "label": "Answer D",
        "text": "নিম কীটনাশক ব্যবহারের ফল সম্পর্কে এই প্রসঙ্গে কোনো নিশ্চিত তথ্য নেই। ব্যবহার করার পর কী পরিবর্তন হয়েছে তা জানালে আরও নির্দিষ্টভাবে বলা যাবে।",
    },
]

LEADERBOARD = [
    {"name": "Model Alpha", "score": 4.42, "ratings": 1240},
    {"name": "Model Beta", "score": 4.28, "ratings": 1240},
    {"name": "Model Gamma", "score": 4.05, "ratings": 1240},
    {"name": "Model Delta", "score": 3.91, "ratings": 1240},
]


@app.get("/")
def home():
    return render_template(
        "home.html",
        total=TOTAL_QUESTIONS,
        remaining=TOTAL_QUESTIONS,
        completed=0,
        leaderboard=LEADERBOARD,
    )


@app.get("/evaluate")
def evaluate():
    return render_template(
        "evaluate.html",
        question=SAMPLE_QUESTION,
        answers=SAMPLE_ANSWERS,
    )


@app.get("/profile")
def profile():
    return render_template("profile.html")


if __name__ == "__main__":
    app.run(debug=False)
