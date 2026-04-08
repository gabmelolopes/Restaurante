from flask import Flask
from flask import render_template
from flask import jsonify
from flask import request
from flask import redirect

app = Flask(__name__)

# Lista do pedido
pedido = []

# Cardápio
cardapio = {
    "pratos_principais": [
        {"id": 1, "nome": "Hamburger", "preco": 55.00},
        {"id": 2, "nome": "Pizza", "preco": 40.00}
    ],
    "entradas": [
        {"id": 1, "nome": "Fritas", "preco": 20.00},
        {"id": 2, "nome": "Cebola", "preco": 25.00}
    ],
    "sobremesas": [
        {"id": 1, "nome": "Sorvete", "preco": 18.00},
        {"id": 2, "nome": "Bolo", "preco": 15.00}
    ],
    "bebidas": [
        {"id": 1, "nome": "Refrigerante", "preco": 9.00},
        {"id": 2, "nome": "Suco", "preco": 6.00}
    ]
}


# Página principal (HTML)
@app.route("/")
def index():
    return render_template("index.html")


# Ver cardápio (API)
@app.route("/cardapio", methods=["GET"])
def ver_cardapio():
    return jsonify(cardapio)


# Ver pedido
@app.route("/pedido", methods=["GET"])
def ver_pedido():
    if not pedido:
        return "<h2>Nenhum item foi pedido ainda!</h2><a href='/'>Voltar</a>"

    total = 0
    html = "<h2>SEU PEDIDO</h2>"

    for item in pedido:
        subtotal = item["preco"] * item["quantidade"]
        total += subtotal
        html += f"<p>{item['nome']} - {item['quantidade']}x = R$ {subtotal:.2f}</p>"

    html += f"<h3>Total: R$ {total:.2f}</h3>"
    html += "<br><a href='/'>Voltar</a>"

    return html


# Adicionar item (HTML FORM)
@app.route("/pedido", methods=["POST"])
def adicionar_pedido():
    categoria = request.form.get("categoria")
    item_id = int(request.form.get("item_id"))
    quantidade = int(request.form.get("quantidade"))

    if categoria not in cardapio:
        return "Categoria inválida"

    item_encontrado = None
    for item in cardapio[categoria]:
        if item["id"] == item_id:
            item_encontrado = item
            break

    if not item_encontrado:
        return "Item não encontrado"

    pedido.append({
        "nome": item_encontrado["nome"],
        "preco": item_encontrado["preco"],
        "quantidade": quantidade
    })

    return redirect("/")


# Calcular pagamento
@app.route("/pagar", methods=["GET"])
def pagar():
    if not pedido:
        return "<h2>Nenhum item no pedido!</h2><a href='/'>Voltar</a>"

    total = 0
    html = "<h2>RESUMO DO PAGAMENTO</h2>"

    for item in pedido:
        subtotal = item["preco"] * item["quantidade"]
        total += subtotal
        html += f"<p>{item['nome']} - {item['quantidade']}x = R$ {subtotal:.2f}</p>"

    html += f"<h3>Total a pagar: R$ {total:.2f}</h3>"
    html += "<br><a href='/'>Voltar</a>"

    return html


# Limpar pedido
@app.route("/limpar", methods=["GET"])
def limpar_pedido():
    pedido.clear()
    return redirect("/")


# Rodar servidor
if __name__ == "__main__":
    app.run(debug=True)