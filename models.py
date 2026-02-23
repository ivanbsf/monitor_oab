from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class OAB(db.Model):
    __tablename__ = 'oabs'
    id = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.String(20), nullable=False)
    uf = db.Column(db.String(2), nullable=False)
    nome = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    publicacoes = db.relationship('Publicacao', backref='oab', lazy=True)

class Publicacao(db.Model):
    __tablename__ = 'publicacoes'
    id = db.Column(db.Integer, primary_key=True)
    tribunal = db.Column(db.String(10), nullable=False)
    oab_id = db.Column(db.Integer, db.ForeignKey('oabs.id'), nullable=True)
    data_publicacao = db.Column(db.String(10))
    processo = db.Column(db.String(50))
    trecho = db.Column(db.Text)
    tipo_ato = db.Column(db.String(30))
    prioridade = db.Column(db.String(20))
    hash_unico = db.Column(db.String(64), unique=True, nullable=False)
    status = db.Column(db.String(10), default='novo')
    fonte_url = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class LogExecucao(db.Model):
    __tablename__ = 'logs_execucao'
    id = db.Column(db.Integer, primary_key=True)
    tribunal = db.Column(db.String(10))
    status = db.Column(db.String(20))
    mensagem = db.Column(db.Text)
    publicacoes_encontradas = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
