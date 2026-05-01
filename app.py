# -*- coding: utf-8 -*-

from flask import Flask, render_template, request, redirect, url_for
import webview
import threading
import sqlite3

app = Flask(__name__)

NOME_BANCO = 'estoque.db'


def get_db_connection():
    conn = sqlite3.connect(NOME_BANCO)
    conn.row_factory = sqlite3.Row
    return conn


# --- FUNÇÃO CORRIGIDA ABAIXO ---
@app.route('/')
def home():
    """Lê todos os produtos do banco de dados e exibe na tela."""
    conn = get_db_connection()

    search_query = request.args.get('query', '')
    if search_query:
        # A busca continua ordenada por nome, o que faz sentido
        query_sql = "SELECT * FROM produtos WHERE nome LIKE ? ORDER BY nome"
        resultados = conn.execute(query_sql, ('%' + search_query + '%',)).fetchall()
    else:
        # ALTERAÇÃO PRINCIPAL: Agora ordenamos por ID para uma lista estável
        resultados = conn.execute("SELECT * FROM produtos ORDER BY id").fetchall()

    conn.close()

    return render_template('index.html', estoque=resultados, titulo="Estoque do Hotel", search_query=search_query)


# --- FIM DA CORREÇÃO ---

@app.route('/adicionar')
def adicionar():
    return render_template('adicionar_produto.html', titulo="Adicionar Produto")


@app.route('/salvar_produto', methods=['POST'])
def salvar_produto():
    nome = request.form['nome']
    quantidade = int(request.form['quantidade'])
    minimo = int(request.form['minimo'])
    maximo = int(request.form['maximo'])

    conn = get_db_connection()
    conn.execute(
        "INSERT INTO produtos (nome, quantidade, minimo, maximo) VALUES (?, ?, ?, ?)",
        (nome, quantidade, minimo, maximo)
    )
    conn.commit()
    conn.close()

    return redirect(url_for('home'))


@app.route('/venda/<int:item_id>')
def venda(item_id):
    conn = get_db_connection()
    produto = conn.execute("SELECT * FROM produtos WHERE id = ?", (item_id,)).fetchone()
    conn.close()
    if produto is None:
        return redirect(url_for('home'))
    return render_template('registrar_venda.html', item=produto, item_id=item_id)


@app.route('/executar_venda', methods=['POST'])
def executar_venda():
    item_id = int(request.form['item_id'])
    quantidade_vendida = int(request.form['quantidade_vendida'])

    conn = get_db_connection()
    produto = conn.execute("SELECT quantidade FROM produtos WHERE id = ?", (item_id,)).fetchone()

    if produto and quantidade_vendida > 0 and produto['quantidade'] >= quantidade_vendida:
        nova_quantidade = produto['quantidade'] - quantidade_vendida
        conn.execute("UPDATE produtos SET quantidade = ? WHERE id = ?", (nova_quantidade, item_id))
        conn.commit()

    conn.close()
    return redirect(url_for('home'))


@app.route('/editar/<int:item_id>')
def editar(item_id):
    conn = get_db_connection()
    produto = conn.execute("SELECT * FROM produtos WHERE id = ?", (item_id,)).fetchone()
    conn.close()
    if produto is None:
        return redirect(url_for('home'))
    return render_template('editar_item.html', item=produto, item_id=item_id)


@app.route('/salvar_edicao', methods=['POST'])
def salvar_edicao():
    item_id = int(request.form['item_id'])
    nome = request.form['nome']
    quantidade = int(request.form['quantidade'])
    minimo = int(request.form['minimo'])
    maximo = int(request.form['maximo'])

    conn = get_db_connection()
    conn.execute(
        "UPDATE produtos SET nome = ?, quantidade = ?, minimo = ?, maximo = ? WHERE id = ?",
        (nome, quantidade, minimo, maximo, item_id)
    )
    conn.commit()
    conn.close()

    return redirect(url_for('home'))


@app.route('/deletar/<int:item_id>', methods=['POST'])
def deletar(item_id):
    conn = get_db_connection()
    conn.execute("DELETE FROM produtos WHERE id = ?", (item_id,))
    conn.commit()
    conn.close()

    return redirect(url_for('home'))


def run_flask():
    app.run(host='0.0.0.0', port=5000)


if __name__ == '__main__':
    flask_thread = threading.Thread(target=run_flask)
    flask_thread.daemon = True
    flask_thread.start()
    webview.create_window(
        'Gerenciamento de Estoque - Aram Yami Hotel',
        'http://127.0.0.1:5000',
        width=1280,
        height=720
    )
    webview.start()