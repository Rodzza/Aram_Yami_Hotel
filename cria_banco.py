# cria_banco.py
import sqlite3

# Nome do arquivo do banco de dados
NOME_BANCO = 'estoque.db'

# Lista inicial de produtos para popular o banco de dados na primeira vez
produtos_iniciais = [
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

# 1. Conecta ao banco de dados (cria o arquivo se não existir)
conn = sqlite3.connect(NOME_BANCO)
cursor = conn.cursor()

# 2. Cria a tabela 'produtos' com as colunas necessárias
# O 'id' é a chave primária que se auto-incrementa a cada novo produto
cursor.execute('''
    CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL UNIQUE,
        quantidade INTEGER NOT NULL,
        minimo INTEGER NOT NULL,
        maximo INTEGER NOT NULL
    )
''')

# 3. Insere todos os produtos da lista inicial na tabela
# O 'OR IGNORE' impede que o programa dê erro se você rodar o script
# uma segunda vez, ele simplesmente ignora os produtos que já existem.
for produto in produtos_iniciais:
    cursor.execute('''
        INSERT OR IGNORE INTO produtos (nome, quantidade, minimo, maximo)
        VALUES (?, ?, ?, ?)
    ''', (produto['nome'], produto['quantidade'], produto['minimo'], produto['maximo']))

# 4. Salva (commita) as alterações e fecha a conexão
conn.commit()
conn.close()

print(f"Banco de dados '{NOME_BANCO}' criado e populado com sucesso!")