# Helpdesk Django MVC

Sistema web simples para chamados internos e controle de ativos de TI. O projeto usa Django com SQLite para demonstrar modelagem, views, formularios, templates e fluxo basico de suporte corporativo.

## Stack

- Python
- Django
- SQLite
- Bootstrap
- Docker
- GitHub Actions

## Como rodar

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Acesse:

```text
http://127.0.0.1:8000
```

## Funcionalidades

- Dashboard com contadores de chamados e ativos offline
- Cadastro e edicao de chamados
- Lista de ativos por area
- Admin do Django para manutencao dos dados
- Seed de dados para ambiente local

## Testes

```bash
python manage.py test
```
