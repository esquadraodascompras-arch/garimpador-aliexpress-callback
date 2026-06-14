# Callback AliExpress — Garimpador Inteligente

Arquivos prontos para publicar no Render.

## URL final esperada

Depois da publicação, use:

`https://SEU-NOME.onrender.com/aliexpress/callback`

## Render

- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`
- Health Check Path: `/health`

Não coloque App Secret, senha ou token dentro destes arquivos.
