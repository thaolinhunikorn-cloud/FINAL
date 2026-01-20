import os
from flask import Flask, render_template, request, jsonify
from database import init_db
from helpers import send_password_recovery
import sqlite3

app = Flask(__name__)
init_db()

# Chạy tạo bảng database và nạp dữ liệu
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/get_topics', methods=['GET'])
def get_topics():
    conn = sqlite3.connect('ed3_english.db')
    c = conn.cursor()
    c.execute("SELECT topic, word, phonetic, mean, example, img FROM vocabulary")
    #Chuyển list thành các dòng
    rows = c.fetchall()
    conn.close()
    topics = {}
    for r in rows:
        topic = r[0]
        if topic not in topics: topics[topic] = []
        topics[topic].append({"word": r[1], "phonetic": r[2], "mean": r[3], "example": r[4], "img": r[5]})
    return jsonify(topics)

#ĐK đăng nhập
@app.route('/api/login', methods=['POST'])
def login():
    d = request.json
    if "@gmail.com" not in d['email']: return jsonify({"status": "error", "message": "Email không hợp lệ"})

    conn = sqlite3.connect('ed3_english.db')
    c = conn.cursor()
    c.execute("SELECT password, name, score, correct, wrong FROM users WHERE email=?", (d['email'],))
    row = c.fetchone()
    if row:
        if row[0] == d['password']:
            current_name = row[1]
            new_name = d.get('name')
            # Cập nhật tên mới
            if new_name and new_name.strip() != "" and new_name != current_name:
                c.execute("UPDATE users SET name=? WHERE email=?", (new_name, d['email']))
                conn.commit() #lưu
                current_name = new_name
            return jsonify({"status": "success",
                            "data": {"email": d['email'], "name": current_name, "score": row[2], "correct": row[3],
                                     "wrong": row[4]}})
        else:
            return jsonify({"status": "error", "message": "Sai mật khẩu"})
    else:
        name = d.get('name') or "Người dùng mới"
        c.execute("INSERT INTO users VALUES (?,?,?,0,0,0)", (d['email'], d['password'], name))
        conn.commit()
        return jsonify(
            {"status": "success", "data": {"email": d['email'], "name": name, "score": 0, "correct": 0, "wrong": 0}})
    conn.close()


@app.route('/api/forgot_password', methods=['POST'])
def forgot_password():
    email = request.json.get('email')
    conn = sqlite3.connect('ed3_english.db')
    c = conn.cursor()
    c.execute("SELECT password FROM users WHERE email=?", (email,))
    row = c.fetchone()
    conn.close()
    if row:
        if send_password_recovery(email, row[0]):
            return jsonify({"message": "Đã gửi mật khẩu về email!"})
        else:
            return jsonify({"message": "Lỗi gửi mail!"})
    else:
        return jsonify({"message": "Email này chưa đăng ký!"})


@app.route('/api/update_score', methods=['POST'])
def update_score():
    d = request.json
    conn = sqlite3.connect('ed3_english.db')
    conn.execute("UPDATE users SET score=?, correct=?, wrong=? WHERE email=?",
                 (d['score'], d['correct'], d['wrong'], d['email']))
    conn.commit();
    conn.close()
    return jsonify({"status": "ok"})


@app.route('/api/track_word', methods=['POST'])
def track_word():
    d = request.json
    conn = sqlite3.connect('ed3_english.db')
    c = conn.cursor()
    c.execute("SELECT error_count FROM user_words WHERE user_email=? AND word=?", (d['email'], d['word']))
    row = c.fetchone()
    err = row[0] if row else 0
    if not d['is_correct']:
        if row:
            c.execute("UPDATE user_words SET error_count=? WHERE user_email=? AND word=?",
                      (err + 1, d['email'], d['word']))
        else:
            c.execute("INSERT INTO user_words VALUES (?,?,?,?)", (d['email'], d['word'], d['mean'], 1))
    else:
        if row: c.execute("UPDATE user_words SET error_count=0 WHERE user_email=? AND word=?", (d['email'], d['word']))
    conn.commit();
    conn.close()
    return jsonify({"status": "ok"})


@app.route('/api/get_mistakes', methods=['GET'])
def get_mistakes():
    conn = sqlite3.connect('ed3_english.db')
    c = conn.cursor()
    # Lấy từ sai kèm phiên âm từ bảng vocabulary
    c.execute(
        "SELECT w.word, w.mean, w.error_count, v.phonetic FROM user_words w LEFT JOIN vocabulary v ON w.word = v.word WHERE w.user_email=? AND w.error_count > 0 ORDER BY w.error_count DESC",
        (request.args.get('email'),))
    res = [{"word": r[0], "mean": r[1], "error_count": r[2], "phonetic": r[3] or ""} for r in c.fetchall()]
    conn.close()
    return jsonify(res)


if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=False)