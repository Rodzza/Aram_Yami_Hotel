# 🏨 Aram Yami Hotel — Gerenciamento de Estoque

Aplicativo desktop para controlar o estoque do frigobar, das bebidas, dos snacks e dos materiais de limpeza do **Aram Yami Hotel**. Ele mostra o que precisa ser reposto, registra vendas e permite cadastrar, editar e excluir produtos. Tudo roda numa janela própria, sem precisar abrir o navegador.

## ✨ Funcionalidades

- **Lista de estoque** com quantidade atual, quantidade mínima e status
- **Alerta de reposição**: a linha fica vermelha com "REPOR ESTOQUE!" quando a quantidade chega ao mínimo
- **Busca** por nome do produto
- **Registrar venda**: dá baixa no estoque e bloqueia vendas maiores que a quantidade disponível
- **Adicionar, editar e deletar** produtos (deletar pede confirmação)
- **Carga inicial** com cerca de 60 itens do hotel: licores, vinhos, espumantes, bebidas, snacks, kit romântico e limpeza

## 🛠️ Tecnologias

| Camada | Tecnologia |
|---|---|
| Linguagem | Python 3 |
| Backend / rotas | Flask |
| Interface | HTML + Jinja2 + CSS (paleta azul-petróleo e dourado, fontes Cormorant Garamond e Lato) |
| Banco de dados | SQLite (`estoque.db`) |
| Janela desktop | pywebview |
| Executável Windows | PyInstaller (`app.spec`, ícone `icone.ico`) |

## 🧱 Como foi desenvolvido

O projeto junta uma aplicação web com uma janela desktop:

1. **Flask** cuida das rotas e das regras de negócio: listar, buscar, vender, cadastrar, editar e excluir.
2. **SQLite** guarda os produtos numa única tabela, `produtos` (`id`, `nome` único, `quantidade`, `minimo`, `maximo`). Todas as consultas usam parâmetros (`?`), o que evita SQL injection.
3. **Templates Jinja2** herdam de um `layout.html` comum, que concentra o cabeçalho e todo o CSS.
4. **pywebview**: o Flask roda numa *thread* em segundo plano, e o pywebview abre uma janela nativa (1280×720) apontando para ele. Assim o sistema parece um programa comum.
5. **PyInstaller** empacota tudo, templates e ícone incluídos, num único `app.exe` sem console.

## 📁 Estrutura

```
├── app.py                 # Aplicação Flask + janela pywebview
├── cria_banco.py          # Cria o banco e insere os produtos iniciais
├── app.spec               # Configuração do PyInstaller
├── icone.ico              # Ícone do executável
└── templates/
    ├── layout.html            # Base visual (cabeçalho + CSS)
    ├── index.html             # Lista, busca e alertas
    ├── adicionar_produto.html
    ├── editar_item.html
    └── registrar_venda.html
```

## 🚀 Como rodar

```bash
pip install flask pywebview
python cria_banco.py   # opcional: cria o banco já com os produtos do hotel
python app.py
```

> Se o banco não existir, o `app.py` cria a tabela vazia sozinho.

### Gerar o executável (Windows)

```bash
pip install pyinstaller
pyinstaller app.spec
```

O `app.exe` vai para a pasta `dist/`. O `estoque.db` fica **na mesma pasta do executável**.

## 🔒 Segurança

- O servidor escuta só em `127.0.0.1`, então o estoque não fica acessível para outros aparelhos da rede do hotel.
- Toda ação que altera dados (POST) exige um **token CSRF**. Isso impede que um site externo aberto no mesmo computador apague ou altere produtos.
- Os dados digitados são validados: números inválidos ou negativos, mínimo maior que o máximo e nomes duplicados são recusados.
- A baixa de estoque é feita numa única instrução SQL, que só desconta se houver quantidade suficiente.

## 💡 Melhorias futuras

- Histórico de vendas, com data, quantidade e quarto
- Login para os funcionários
- Relatório ou exportação dos itens a repor
- Categorias de produtos, que hoje existem só como comentários no `cria_banco.py`
- Fontes salvas localmente, para a interface funcionar igual sem internet

---
Desenvolvido por **Rodrigo de Oliveira Ferreira** ([@Rodzza](https://github.com/Rodzza)).
