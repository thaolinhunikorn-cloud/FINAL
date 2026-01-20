import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

#SENDER
SENDER_EMAIL = "ed3english@gmail.com"
SENDER_PASSWORD = ("qvru jynh ezak rymn")

def send_password_recovery(to_email, user_pass):
    try:
        msg = MIMEMultipart()
        msg['From'] = SENDER_EMAIL
        msg['To'] = to_email
        msg['Subject'] = "🔐ED3 English: Khôi phục mật khẩu "
        body = f"""
        <div style="font-family: Arial, sans-serif; padding: 20px; border: 2px solid #ffb3ba; border-radius: 15px;">
            <h2 style="color: #ff6b81;"> Xin chào 💕,</h2>
            <p>Mật khẩu của bạn là:</p>
            <h1 style="color: #555; background: #fff0f5; padding: 10px; border-radius: 10px;">{user_pass}</h1>
            <p>Vui lòng đăng nhập và đổi mật khẩu nếu cần.</p>
        </div>
        """
        msg.attach(MIMEText(body, 'html'))

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, to_email, msg.as_string())
        server.quit()
        return True
    except Exception as e:
        print("Lỗi gửi mail:", e)
        return False