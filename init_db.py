#!/usr/bin/env python3
"""Script de inicialização do banco de dados."""
import os
os.makedirs('logs', exist_ok=True)
from app import create_app
from models import db
app = create_app()
with app.app_context():
    db.create_all()
    print("Banco de dados criado com sucesso!")
    print("Usuário padrão: admin / Senha: admin123")
    print("IMPORTANTE: Altere a senha após o primeiro login!")
