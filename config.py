import os
import secrets

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', secrets.token_hex(32))
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:///database.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    WTF_CSRF_ENABLED = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Strict'
    SESSION_COOKIE_SECURE = os.environ.get('HTTPS', 'false').lower() == 'true'

    # URLs dos DJEs
    TJMG_DJE_BASE_URL = os.environ.get('TJMG_DJE_BASE_URL', 'https://www.tjmg.jus.br/dje/consulta/extrato/pesquisaPublicacaoADM.do')
    TRT3_DJE_BASE_URL = os.environ.get('TRT3_DJE_BASE_URL', 'https://dejt.jt.jus.br/dejt/f/n/diariocon')

    # Email (SMTP)
    MAIL_SERVER = os.environ.get('MAIL_SERVER', 'smtp.gmail.com')
    MAIL_PORT = int(os.environ.get('MAIL_PORT', 587))
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME', '')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD', '')
    MAIL_RECIPIENT = os.environ.get('MAIL_RECIPIENT', '')
    MAIL_USE_TLS = True

    # Scheduler
    SCHEDULER_HOUR = int(os.environ.get('SCHEDULER_HOUR', 6))
    SCHEDULER_MINUTE = int(os.environ.get('SCHEDULER_MINUTE', 0))
