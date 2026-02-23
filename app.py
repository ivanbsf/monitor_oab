import os
import logging
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from flask_wtf.csrf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from models import db, User, OAB, Publicacao, LogExecucao
from scheduler import init_scheduler
from config import Config
import bcrypt

logging.basicConfig(
    filename='logs/app.log',
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(name)s %(message)s'
)
logger = logging.getLogger(__name__)

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    csrf = CSRFProtect(app)

    limiter = Limiter(
        get_remote_address,
        app=app,
        default_limits=["200 per day", "50 per hour"],
        storage_uri="memory://"
    )

    with app.app_context():
        db.create_all()
        if not User.query.first():
            hashed = bcrypt.hashpw(b'admin123', bcrypt.gensalt())
            u = User(username='admin', password_hash=hashed.decode())
            db.session.add(u)
            db.session.commit()
            logger.info("Usuário admin criado com senha padrão: admin123")

    init_scheduler(app)

    @app.after_request
    def set_security_headers(response):
        response.headers['X-Frame-Options'] = 'DENY'
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-XSS-Protection'] = '1; mode=block'
        return response

    @app.route('/login', methods=['GET', 'POST'])
    @limiter.limit("10 per minute")
    def login():
        if request.method == 'POST':
            username = request.form.get('username', '').strip()
            password = request.form.get('password', '').encode()
            user = User.query.filter_by(username=username).first()
            if user and bcrypt.checkpw(password, user.password_hash.encode()):
                session['user_id'] = user.id
                session['username'] = user.username
                logger.info(f"Login bem-sucedido: {username}")
                return redirect(url_for('dashboard'))
            flash('Credenciais inválidas', 'danger')
            logger.warning(f"Tentativa de login falhou: {username}")
        return render_template('login.html')

    @app.route('/logout')
    def logout():
        session.clear()
        return redirect(url_for('login'))

    def login_required(f):
        from functools import wraps
        @wraps(f)
        def decorated(*args, **kwargs):
            if 'user_id' not in session:
                return redirect(url_for('login'))
            return f(*args, **kwargs)
        return decorated

    @app.route('/')
    @login_required
    def dashboard():
        tribunal = request.args.get('tribunal', '')
        data = request.args.get('data', '')
        prioridade = request.args.get('prioridade', '')
        query = Publicacao.query
        if tribunal:
            query = query.filter_by(tribunal=tribunal)
        if data:
            query = query.filter(Publicacao.data_publicacao == data)
        if prioridade:
            query = query.filter_by(prioridade=prioridade)
        publicacoes = query.order_by(Publicacao.created_at.desc()).all()
        total = Publicacao.query.count()
        pendentes = Publicacao.query.filter_by(status='novo').count()
        logs = LogExecucao.query.order_by(LogExecucao.created_at.desc()).limit(20).all()
        return render_template('dashboard.html',
            publicacoes=publicacoes,
            total=total,
            pendentes=pendentes,
            logs=logs,
            tribunal=tribunal,
            data=data,
            prioridade=prioridade
        )

    @app.route('/marcar_lido/<int:pub_id>', methods=['POST'])
    @login_required
    def marcar_lido(pub_id):
        pub = Publicacao.query.get_or_404(pub_id)
        pub.status = 'lido'
        db.session.commit()
        return jsonify({'ok': True})

    @app.route('/oabs', methods=['GET', 'POST'])
    @login_required
    def oabs():
        if request.method == 'POST':
            numero = request.form.get('numero', '').strip()
            uf = request.form.get('uf', '').strip().upper()
            nome = request.form.get('nome', '').strip()
            if numero and uf:
                existing = OAB.query.filter_by(numero=numero, uf=uf).first()
                if not existing:
                    oab = OAB(numero=numero, uf=uf, nome=nome)
                    db.session.add(oab)
                    db.session.commit()
                    flash('OAB cadastrada com sucesso!', 'success')
                else:
                    flash('OAB já cadastrada.', 'warning')
            else:
                flash('Número e UF são obrigatórios.', 'danger')
        oabs_list = OAB.query.all()
        return render_template('oabs.html', oabs=oabs_list)

    @app.route('/oabs/deletar/<int:oab_id>', methods=['POST'])
    @login_required
    def deletar_oab(oab_id):
        oab = OAB.query.get_or_404(oab_id)
        db.session.delete(oab)
        db.session.commit()
        flash('OAB removida.', 'info')
        return redirect(url_for('oabs'))

    @app.route('/executar_agora', methods=['POST'])
    @login_required
    def executar_agora():
        from monitor.tjmg import MonitorTJMG
        from monitor.trt3 import MonitorTRT3
        with app.app_context():
            MonitorTJMG(app).executar()
            MonitorTRT3(app).executar()
        flash('Execução manual disparada!', 'success')
        return redirect(url_for('dashboard'))

    return app

app = create_app()

if __name__ == '__main__':
    os.makedirs('logs', exist_ok=True)
    app.run(debug=False, host='0.0.0.0', port=5000)
