from flask import Flask, request
from html import escape

app = Flask(__name__)


@app.get("/")
def inicio():
    return """
    <html lang="pt-BR">
      <head>
        <meta charset="utf-8">
        <title>Garimpador Inteligente</title>
        <style>
          body { font-family: Arial, sans-serif; background:#111827; color:#fff;
                 display:flex; min-height:100vh; align-items:center; justify-content:center; margin:0; }
          .card { background:#1f2937; padding:32px; border-radius:16px; width:min(680px,90%);
                  box-shadow:0 15px 40px rgba(0,0,0,.35); }
          .ok { color:#86efac; }
          code { background:#0f172a; padding:3px 7px; border-radius:6px; }
        </style>
      </head>
      <body>
        <div class="card">
          <h1>🤖 Garimpador Inteligente</h1>
          <p class="ok">Servidor de integração online.</p>
          <p>Callback preparado em <code>/aliexpress/callback</code>.</p>
        </div>
      </body>
    </html>
    """


@app.get("/aliexpress/callback")
def aliexpress_callback():
    code = request.args.get("code", "")
    error = request.args.get("error", "")
    error_description = request.args.get("error_description", "")

    if error:
        return f"""
        <html lang="pt-BR">
          <head><meta charset="utf-8"><title>Falha na autorização</title></head>
          <body style="font-family:Arial;background:#111827;color:#fff;padding:40px">
            <h1 style="color:#fca5a5">Autorização não concluída</h1>
            <p>Erro: {escape(error)}</p>
            <p>{escape(error_description)}</p>
          </body>
        </html>
        """, 400

    if not code:
        return """
        <html lang="pt-BR">
          <head><meta charset="utf-8"><title>Callback AliExpress</title></head>
          <body style="font-family:Arial;background:#111827;color:#fff;padding:40px">
            <h1>Callback do AliExpress ativo</h1>
            <p>Esta página está pronta para receber uma autorização.</p>
          </body>
        </html>
        """

    mascarado = escape(code[:5] + "..." + code[-4:] if len(code) > 10 else "***")
    return f"""
    <html lang="pt-BR">
      <head><meta charset="utf-8"><title>Autorização recebida</title></head>
      <body style="font-family:Arial;background:#111827;color:#fff;padding:40px">
        <h1 style="color:#86efac">✅ Autorização recebida</h1>
        <p>O AliExpress retornou o código com segurança.</p>
        <p>Código mascarado: <code>{mascarado}</code></p>
        <p>Agora você pode voltar ao Garimpador Inteligente.</p>
      </body>
    </html>
    """


@app.get("/health")
def health():
    return {"status": "ok"}
