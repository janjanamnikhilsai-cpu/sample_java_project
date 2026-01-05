from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)

products = [
    {"id": 1, "name": "Laptop", "price": 55000},
    {"id": 2, "name": "Headphones", "price": 2000},
    {"id": 3, "name": "Mouse", "price": 800}
]

cart = []

@app.route("/")
def index():
    return render_template("index.html", products=products)

@app.route("/add/<int:product_id>")
def add_to_cart(product_id):
    for p in products:
        if p["id"] == product_id:
            cart.append(p)
    return redirect(url_for("index"))

@app.route("/cart")
def view_cart():
    total = sum(item["price"] for item in cart)
    return render_template("cart.html", cart=cart, total=total)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
