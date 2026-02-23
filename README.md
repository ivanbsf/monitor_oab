# Monitor OAB

Sistema web para monitoramento automático de publicações no Diário Oficial por número da OAB.

## Tribunais Suportados
- **TJMG** – Tribunal de Justiça de Minas Gerais
- **TRT3** – Tribunal Regional do Trabalho da 3ª Região

## Instalação

```bash
# 1. Crie e ative ambiente virtual
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# 2. Instale dependências
pip install -r requirements.txt

# 3. Inicialize o banco de dados
python init_db.py

# 4. Execute o sistema
python run.py
```

## Configuração via variáveis de ambiente (.env)

```
SECRET_KEY=sua_chave_secreta_aqui
MAIL_USERNAME=seu@email.com
MAIL_PASSWORD=sua_senha_app
MAIL_RECIPIENT=destinatario@email.com
TJMG_DJE_BASE_URL=https://www.tjmg.jus.br/dje/...
TRT3_DJE_BASE_URL=https://dejt.jt.jus.br/dejt/...
```

## Acesso
- URL: http://localhost:5000
- Usuário: `admin`
- Senha: `admin123` (**altere imediatamente!**)

## Execução automática
O sistema executa o monitoramento automaticamente todo dia às **06:00**.

## Conformidade Legal
Este sistema acessa EXCLUSIVAMENTE o DJE público disponibilizado oficialmente pelos tribunais.
Não realiza login, não acessa áreas restritas e respeita os termos de uso dos portais judiciais.

## Estrutura
```
monitor_oab/
├── app.py          # Aplicação Flask principal
├── config.py       # Configurações
├── models.py       # Modelos do banco de dados
├── scheduler.py    # Agendador de tarefas
├── notificacao.py  # Envio de e-mails
├── monitor/
│   ├── base.py     # Funções compartilhadas
│   ├── tjmg.py     # Monitor TJMG
│   └── trt3.py     # Monitor TRT3
├── templates/      # Templates HTML
├── static/         # CSS e JS
├── logs/           # Logs de execução
├── run.py          # Script de inicialização
├── init_db.py      # Criação do banco
└── requirements.txt
```
