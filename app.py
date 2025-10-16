# -*- coding: utf-8 -*-

from flask import Flask, render_template, request, redirect, url_for
import webview
import threading
import json
import os

app = Flask(__name__)

# Nome do arquivo onde vamos salvar nosso estoque
ARQUIVO_ESTOQUE = 'estoque.json'

def carregar_estoque():
    """Carrega o estoque do arquivo JSON. Se não existir, usa a lista padrão abaixo."""
    if os.path.exists(ARQUIVO_ESTOQUE):
        with open(ARQUIVO_ESTOQUE, 'r', encoding='utf-8') as f:
            # Se o arquivo existir, carrega os dados salvos
            return json.load(f)
    else:
        # Se for a PRIMEIRA vez que o programa roda, ele cria o estoque com esta lista:
        return [
            # --- 🍹 Licores e Xaropes ---
            {'nome': 'Licor do Chico', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Le Sirop de Monin (Lichia)', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Le Sirop de Monin (Amora)', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Monin Cocktail Orange Spritz', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Monin Cocktail Sucre de Cane', 'quantidade': 0, 'minimo': 0, 'maximo': 1},

            # --- 🍷 Vinhos Tintos ---
            {'nome': 'Carmenere Tarapacá', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Cabernet Sauvignon Tarapacá', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Pinot Noir Tarapacá', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Bordeaux CH Pierre', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Bordeaux Cruse (Saint Emilion Cruse)', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Adobe Emiliana Vinho', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Bons Ventos Vinho', 'quantidade': 0, 'minimo': 0, 'maximo': 1},

            # --- 🥂 Vinhos Brancos e Rosés ---
            {'nome': 'Sauvignon Blanc Tarapacá', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Tarapacá Chardonnay Vinho', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Chardonnay Alto Vinho', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Vinho Rosé Freixenet', 'quantidade': 0, 'minimo': 0, 'maximo': 1},

            # --- 🍾 Espumantes ---
            {'nome': 'Cava Freixenet Brut', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Cava Freixenet Rosé', 'quantidade': 0, 'minimo': 0, 'maximo': 1},

            # --- 🥤 Bebidas (Não alcoólicas) ---
            {'nome': 'Água Mineral com gás', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Água Mineral', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Água Tônica', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Schweppes', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Coca-Cola', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Coca-Cola Zero', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Guaraná', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Guaraná Zero', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Red Bull', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Cerveja Heineken Longneck', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Cerveja Heineken Zero', 'quantidade': 0, 'minimo': 0, 'maximo': 1},

            # --- 🍪 Snacks ---
            {'nome': 'Cookies', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Batata Ruffles', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Castanha', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Batatas Lays', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Chocolate barra orgânico 60%', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Pringles', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'KitKat', 'quantidade': 0, 'minimo': 0, 'maximo': 1},

            # --- 💝 Kit Romântico ---
            {'nome': 'Chocolates', 'quantidade': 0, 'minimo': 0, 'maximo': 1},

            # --- 🧹 Material de Limpeza ---
            {'nome': 'Água Sanitária', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Desinfetante Veja', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Cera Líquida', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Saco de Lixo (cozinha, banheiro suíte e pequenos da cozinha, 50 L)', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Detergente', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Álcool', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Papel Interfolha', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Papel Higiênico', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Papel Toalha', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Sabão em Pó', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Guardanapo', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Canudo', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Papel Filme', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Copo Descartável (pacote)', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Bom Ar (tira odor)', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Limpa Cerâmica', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Sabonete Líquido para as mãos', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Olho de Peroba', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
            {'nome': 'Tapete do Encerador', 'quantidade': 0, 'minimo': 0, 'maximo': 1},
        ]

def salvar_estoque():
    """Salva a lista de estoque atual no arquivo JSON."""
    with open(ARQUIVO_ESTOQUE, 'w', encoding='utf-8') as f:
        json.dump(estoque, f, indent=4, ensure_ascii=False)

estoque = carregar_estoque()

@app.route('/')
def home():
    search_query = request.args.get('query', '')
    if search_query:
        resultados = [p for p in estoque if search_query.lower() in p['nome'].lower()]
    else:
        resultados = estoque
    return render_template('index.html', estoque=resultados, titulo="Estoque do Hotel", search_query=search_query)

@app.route('/adicionar')
def adicionar():
    return render_template('adicionar_produto.html', titulo="Adicionar Produto")

@app.route('/salvar_produto', methods=['POST'])
def salvar_produto():
    nome = request.form['nome']
    quantidade = int(request.form['quantidade'])
    minimo = int(request.form['minimo'])
    maximo = int(request.form['maximo'])
    novo_produto = {'nome': nome, 'quantidade': quantidade, 'minimo': minimo, 'maximo': maximo}
    estoque.append(novo_produto)
    salvar_estoque()
    return redirect(url_for('home'))

@app.route('/venda/<int:item_id>')
def venda(item_id):
    if 0 <= item_id < len(estoque):
        return render_template('registrar_venda.html', item=estoque[item_id], item_id=item_id)
    return redirect(url_for('home'))

@app.route('/executar_venda', methods=['POST'])
def executar_venda():
    item_id = int(request.form['item_id'])
    quantidade_vendida = int(request.form['quantidade_vendida'])
    if 0 <= item_id < len(estoque):
        produto = estoque[item_id]
        if quantidade_vendida > 0 and produto['quantidade'] >= quantidade_vendida:
            produto['quantidade'] -= quantidade_vendida
            salvar_estoque()
    return redirect(url_for('home'))

@app.route('/editar/<int:item_id>')
def editar(item_id):
    if 0 <= item_id < len(estoque):
        return render_template('editar_item.html', item=estoque[item_id], item_id=item_id)
    return redirect(url_for('home'))

@app.route('/salvar_edicao', methods=['POST'])
def salvar_edicao():
    item_id = int(request.form['item_id'])
    if 0 <= item_id < len(estoque):
        produto = estoque[item_id]
        nova_quantidade = int(request.form['quantidade'])
        novo_minimo = int(request.form['minimo'])
        novo_maximo = int(request.form['maximo'])
        if novo_minimo < novo_maximo and nova_quantidade <= novo_maximo:
            produto['nome'] = request.form['nome']
            produto['quantidade'] = nova_quantidade
            produto['minimo'] = novo_minimo
            produto['maximo'] = novo_maximo
            salvar_estoque()
    return redirect(url_for('home'))

@app.route('/deletar/<int:item_id>', methods=['POST'])
def deletar(item_id):
    if 0 <= item_id < len(estoque):
        estoque.pop(item_id)
        salvar_estoque()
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