# Deploy na Vercel — ERP Municipal SaaS POC

## Arquivos incluídos

- `vercel.json`
- `pyproject.toml`
- `build.py`
- `.vercelignore`
- `app.py`
- `init_db.py`

## Limitação importante

A Vercel executa Python como serverless function. Portanto:

- Use PostgreSQL externo via `DATABASE_URL`.
- Não use SQLite local para produção.
- Uploads locais não são persistentes.
- GED real deve usar storage externo: Supabase Storage, Cloudflare R2, S3 etc.
- OCR com Tesseract pode não funcionar na Vercel sem arquitetura externa.

## Variáveis na Vercel

Configure em Project > Settings > Environment Variables:

```text
SECRET_KEY=uma_chave_grande_e_secreta
FLASK_ENV=production
DATABASE_URL=postgresql://usuario:senha@host:porta/banco?sslmode=require
UPLOAD_FOLDER=/tmp/uploads
```

## Deploy pelo GitHub

1. Suba o projeto para GitHub.
2. Na Vercel: Add New > Project.
3. Importe o repositório.
4. Framework Preset: Other.
5. Deploy.

## Inicializar banco externo

No seu PC, configure a mesma `DATABASE_URL` e rode:

```bash
pip install -r requirements.txt
python init_db.py
```

Isso cria tabelas e dados demo no PostgreSQL externo.

## Login

```text
admin / admin123
auditor / auditor123
operador / operador123
```

## Estrutura correta na raiz do GitHub

```text
app.py
init_db.py
requirements.txt
vercel.json
pyproject.toml
erp/
docs/
```

## Teste local

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python init_db.py
python app.py
```

Abra:

```text
http://127.0.0.1:5000
```
