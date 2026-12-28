import os
from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "local-development-key-change-before-deployment")

PRODUCTS = [
    {"id": 1, "name": "Classic T-Shirt", "price": 499, "description": "Comfortable everyday cotton T-shirt.", "emoji": "👕"},
    {"id": 2, "name": "Running Shoes", "price": 1499, "description": "Lightweight shoes for daily walks.", "emoji": "👟"},
    {"id": 3, "name": "Travel Backpack", "price": 999, "description": "A practical backpack for work and travel.", "emoji": "🎒"},
    {"id": 4, "name": "Smart Watch", "price": 2499, "description": "A simple watch for your daily routine.", "emoji": "⌚"},
]

@app.context_processor
def inject_cart_count():
    return {"cart_count": sum(session.get("cart", {}).values())}

@app.route("/")
def home():
    return render_template("home.html", products=PRODUCTS[:3])

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/products")
def products():
    return render_template("products.html", products=PRODUCTS)

@app.route("/add-to-cart/<int:product_id>", methods=["POST"])
def add_to_cart(product_id):
    if not any(p["id"] == product_id for p in PRODUCTS):
        flash("Product not found.", "error")
        return redirect(url_for("products"))
    cart = session.get("cart", {})
    key = str(product_id)
    cart[key] = cart.get(key, 0) + 1
    session["cart"] = cart
    flash("Product added to your cart.", "success")
    return redirect(request.referrer or url_for("products"))

@app.route("/cart")
def cart():
    cart_data = session.get("cart", {})
    items, total = [], 0
    for product in PRODUCTS:
        quantity = cart_data.get(str(product["id"]), 0)
        if quantity:
            subtotal = quantity * product["price"]
            items.append({"product": product, "quantity": quantity, "subtotal": subtotal})
            total += subtotal
    return render_template("cart.html", items=items, total=total)

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()
        if not name or not email or not message:
            flash("Please complete all fields.", "error")
        else:
            flash("Thank you! Your demo message has been received.", "success")
            return redirect(url_for("contact"))
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)
