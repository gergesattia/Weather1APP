from flask import Flask, render_template, request, redirect, url_for, session
import requests
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "secret123"  # مفتاح للجلسات

API_KEY = "e7fc46d40813f8f79c5f98f67cc5a4da"  # استبدلها بـ API key من OpenWeather

DB_NAME = "users.db"


# إنشاء قاعدة البيانات وجداولها لو مش موجودة
def init_db():
    if not os.path.exists(DB_NAME):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)
        conn.commit()
        conn.close()


# تسجيل مستخدم جديد
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        try:
            conn = sqlite3.connect(DB_NAME)
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, password),
            )
            conn.commit()
            conn.close()
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            return render_template(
                "register.html", message="⚠️ اسم المستخدم موجود بالفعل"
            )

    return render_template("register.html")


# تسجيل الدخول
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM users WHERE username = ? AND password = ?",
            (username, password),
        )
        user = cursor.fetchone()
        conn.close()

        if user:
            session["user"] = username
            return redirect(url_for("weather"))
        else:
            return render_template(
                "login.html", message="❌ خطأ في اسم المستخدم أو كلمة المرور"
            )

    return render_template("login.html")


# صفحة الطقس
@app.route("/weather", methods=["GET", "POST"])
def weather():
    if "user" not in session:
        return redirect(url_for("login"))

    weather = None
    if request.method == "POST":
        city = request.form.get("city")
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city},EG&appid={API_KEY}&units=metric&lang=ar"
        response = requests.get(url)
        if response.status_code == 200:
            weather = response.json()

    return render_template("weather.html", weather=weather)


# تسجيل الخروج
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
