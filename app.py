from flask import Flask, request, render_template
import smtplib
from email.message import EmailMessage
import os

app = Flask(__name__)

# 이메일 설정
GMAIL_ADDRESS = 'squal8348@gmail.com'       # 보내는 사람 Gmail 주소
GMAIL_APP_PASSWORD = 'mrlo wzsn xhyd ssnu'  # Gmail 앱 비밀번호 (16자리)
RECEIVER_EMAIL = 'squal73@naver.com'       # 받는 사람 이메일

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']
    if not file:
        return "파일이 업로드되지 않았습니다.", 400

    # uploads 폴더에 저장
    os.makedirs('uploads', exist_ok=True)
    file_path = os.path.join('uploads', file.filename)
    file.save(file_path)

    # 이메일 보내기
    try:
        msg = EmailMessage()
        msg['Subject'] = '업로드된 파일입니다'
        msg['From'] = GMAIL_ADDRESS
        msg['To'] = RECEIVER_EMAIL
        msg.set_content('첨부파일을 확인해주세요.')

        with open(file_path, 'rb') as f:
            msg.add_attachment(f.read(), maintype='application', subtype='octet-stream', filename=file.filename)

        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(GMAIL_ADDRESS, GMAIL_APP_PASSWORD)
            smtp.send_message(msg)

        return '파일이 성공적으로 업로드되고 이메일이 전송되었습니다.'

    except Exception as e:
        return f'이메일 전송 중 오류가 발생했습니다: {e}', 500

if __name__ == "__main__":
    app.run(debug=True)
