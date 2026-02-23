#!/usr/bin/env python3
"""Script para iniciar o Monitor OAB."""
import os
os.makedirs('logs', exist_ok=True)
from app import app
if __name__ == '__main__':
    print("="*60)
    print("  Monitor OAB - Sistema de Monitoramento de Diários Oficiais")
    print("="*60)
    print("  Acesse: http://localhost:5000")
    print("  Usuário: admin | Senha: admin123")
    print("  ATENÇÃO: Altere a senha padrão!")
    print("="*60)
    app.run(debug=False, host='0.0.0.0', port=5000)
