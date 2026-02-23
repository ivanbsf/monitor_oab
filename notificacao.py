import smtplib
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from config import Config

logger = logging.getLogger(__name__)

def enviar_email(publicacoes):
    if not Config.MAIL_USERNAME or not Config.MAIL_RECIPIENT:
        logger.warning("Email não configurado. Pulando notificação.")
        return
    if not publicacoes:
        return
    try:
        msg = MIMEMultipart('alternative')
        msg['Subject'] = f'[Monitor OAB] {len(publicacoes)} nova(s) publicação(ões) encontrada(s)'
        msg['From'] = Config.MAIL_USERNAME
        msg['To'] = Config.MAIL_RECIPIENT

        corpo_html = """
        <html><body style="font-family:Arial,sans-serif;background:#1a1a2e;color:#eee;padding:20px;">
        <h2 style="color:#00d4ff;">🔔 Monitor OAB - Novas Publicações</h2>
        """
        for pub in publicacoes:
            cor_prioridade = '#ff4444' if pub.prioridade == 'urgente' else ('#ffaa00' if pub.prioridade == 'prazo_provavel' else '#aaaaaa')
            corpo_html += f"""
            <div style="background:#16213e;border-left:4px solid {cor_prioridade};padding:15px;margin:10px 0;border-radius:4px;">
                <b>Tribunal:</b> {pub.tribunal}<br>
                <b>Data:</b> {pub.data_publicacao}<br>
                <b>Processo:</b> {pub.processo or 'N/D'}<br>
                <b>Tipo:</b> {pub.tipo_ato}<br>
                <b>Prioridade:</b> <span style="color:{cor_prioridade}">{pub.prioridade.upper()}</span><br>
                <b>Trecho:</b><br>
                <p style="background:#0f3460;padding:10px;border-radius:4px;font-size:13px;">{pub.trecho[:500] if pub.trecho else ''}</p>
                {'<a href="' + pub.fonte_url + '" style="color:#00d4ff;">Ver fonte</a>' if pub.fonte_url else ''}
            </div>
            """
        corpo_html += "</body></html>"

        part = MIMEText(corpo_html, 'html')
        msg.attach(part)

        with smtplib.SMTP(Config.MAIL_SERVER, Config.MAIL_PORT) as server:
            server.starttls()
            server.login(Config.MAIL_USERNAME, Config.MAIL_PASSWORD)
            server.sendmail(Config.MAIL_USERNAME, Config.MAIL_RECIPIENT, msg.as_string())
        logger.info(f"Email enviado com {len(publicacoes)} publicações.")
    except Exception as e:
        logger.error(f"Erro ao enviar email: {e}")
