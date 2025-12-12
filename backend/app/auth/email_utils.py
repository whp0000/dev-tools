import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.config.settings import settings
import random
import string
from datetime import datetime, timedelta

# 生成随机验证码
def generate_verification_code(length: int = 6) -> str:
    return ''.join(random.choices(string.digits, k=length))

# 发送验证码邮件
def send_verification_email(email: str, code: str, subject: str = "验证码") -> bool:
    try:
        # 创建邮件
        msg = MIMEMultipart()
        msg['From'] = settings.SMTP_FROM_EMAIL
        msg['To'] = email
        msg['Subject'] = subject
        
        # 邮件正文
        body = f"""<html>
        <body>
            <h3>验证码</h3>
            <p>您的验证码是：<strong>{code}</strong></p>
            <p>验证码有效期为{settings.VERIFICATION_CODE_EXPIRE_MINUTES}分钟，请及时使用。</p>
            <p>如果您没有请求验证码，请忽略此邮件。</p>
        </body>
        </html>"""
        
        msg.attach(MIMEText(body, 'html', 'utf-8'))
        
        # 发送邮件
        with smtplib.SMTP_SSL(settings.SMTP_HOST, settings.SMTP_PORT) as server:
            server.login(settings.SMTP_USERNAME, settings.SMTP_PASSWORD)
            server.send_message(msg)
        
        return True
    except Exception as e:
        print(f"发送邮件失败: {e}")
        return False

# 检查验证码是否过期
def is_code_expired(created_at: datetime) -> bool:
    return datetime.now() > created_at + timedelta(minutes=settings.VERIFICATION_CODE_EXPIRE_MINUTES)
