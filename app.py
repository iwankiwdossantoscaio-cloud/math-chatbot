import sqlite3
from contextlib import closing

from flask import Flask, jsonify, render_template, request

from math_engine import responder

app = Flask(__name__)
DB = "database.db"


def query(sql, params=()):
    with closing(sqlite3.connect(DB)) as con, con:
        return con.execute(sql, params).fetchall()


query("""CREATE TABLE IF NOT EXISTS mensagens (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    autor TEXT NOT NULL,
    texto TEXT NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)""")


@app.route("/")
def index():
    historico = query("SELECT autor, texto FROM mensagens ORDER BY id")
    return render_template("index.html", historico=historico)


@app.route("/chat", methods=["POST"])
def chat():
    dados = request.get_json(silent=True) or {}
    texto = str(dados.get("mensagem", "")).strip()[:200]
    if not texto:
        return jsonify(erro="Mensagem vazia"), 400
    resposta = responder(texto)
    for autor, msg in (("user", texto), ("bot", resposta)):
        query("INSERT INTO mensagens (autor, texto) VALUES (?, ?)", (autor, msg))
    return jsonify(resposta=resposta)


@app.route("/limpar", methods=["POST"])
def limpar():
    query("DELETE FROM mensagens")
    return "", 204


if __name__ == "__main__":
    app.run(debug=True)
