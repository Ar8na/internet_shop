from flask import Flask, render_template, redirect, url_for, session

app = Flask(__name__)

app.secret_key = "super_secret_key"

products = [

    {
        "id": 1,
        "name": "Футболка Oversize",
        "price": 50,
        "image": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?auto=format&fit=crop&w=1200&q=80"
    },

    {
        "id": 2,
        "name": "Женское платье",
        "price": 90,
        "image": "https://images.unsplash.com/photo-1496747611176-843222e1e57c?auto=format&fit=crop&w=1200&q=80"
    },

    {
        "id": 3,
        "name": "Классические туфли",
        "price": 140,
        "image": "https://images.unsplash.com/photo-1614252235316-8c857d38b5f4?auto=format&fit=crop&w=1200&q=80"
    },

    {
        "id": 4,
        "name": "Сумка",
        "price": 75,
        "image": "https://images.unsplash.com/photo-1584917865442-de89df76afd3?auto=format&fit=crop&w=1200&q=80"
    },

    {
        "id": 5,
        "name": "Белая рубашка",
        "price": 65,
        "image": "https://images.unsplash.com/photo-1602810318383-e386cc2a3ccf?auto=format&fit=crop&w=1200&q=80"
    },

    {
        "id": 6,
        "name": "Часы Premium",
        "price": 180,
        "image": "https://images.unsplash.com/photo-1523170335258-f5ed11844a49?auto=format&fit=crop&w=1200&q=80"
    },

    {
        "id": 7,
        "name": "Черная сумка",
        "price": 90,
        "image": "https://images.unsplash.com/photo-1591561954557-26941169b49e?auto=format&fit=crop&w=1200&q=80"
    },

    {
        "id": 8,
        "name": "Худи Oversize",
        "price": 110,
        "image": "https://images.unsplash.com/photo-1556821840-3a63f95609a7?auto=format&fit=crop&w=1200&q=80"
    },

]

@app.before_request
def init_cart():

    if "cart" not in session:

        session["cart"] = {}

    if isinstance(session["cart"], list):

        session["cart"] = {}

@app.route("/")
def home():

    return render_template(
        "index.html",
        products=products
    )


@app.route("/catalog")
def catalog():

    categories = [

        {
            "name": "Мужское",
            "image": "https://images.unsplash.com/photo-1504593811423-6dd665756598?auto=format&fit=crop&w=1200&q=80"
        },

        {
            "name": "Женское",
            "image": "https://images.unsplash.com/photo-1529139574466-a303027c1d8b?auto=format&fit=crop&w=1200&q=80"
        },

        {
            "name": "Детское",
            "image": "https://images.unsplash.com/photo-1516627145497-ae6968895b74?auto=format&fit=crop&w=1200&q=80"
        },

        {
            "name": "Обувь",
            "image": "https://images.unsplash.com/photo-1491553895911-0055eca6402d?auto=format&fit=crop&w=1200&q=80"
        },

    ]

    return render_template(
        "catalog.html",
        categories=categories
    )


@app.route("/add_to_cart/<int:product_id>")
def add_to_cart(product_id):

    cart = session["cart"]

    product_id = str(product_id)

    if product_id in cart:

        cart[product_id] += 1

    else:

        cart[product_id] = 1

    session["cart"] = cart

    return redirect(url_for("cart"))


@app.route("/increase/<int:product_id>")
def increase(product_id):

    cart = session["cart"]

    product_id = str(product_id)

    if product_id in cart:

        cart[product_id] += 1

    session["cart"] = cart

    return redirect(url_for("cart"))


@app.route("/decrease/<int:product_id>")
def decrease(product_id):

    cart = session["cart"]

    product_id = str(product_id)

    if product_id in cart:

        cart[product_id] -= 1

        if cart[product_id] <= 0:

            del cart[product_id]

    session["cart"] = cart

    return redirect(url_for("cart"))


@app.route("/cart")
def cart():

    cart = session["cart"]

    cart_items = []

    total = 0

    for product in products:

        product_id = str(product["id"])

        if product_id in cart:

            quantity = cart[product_id]

            item_total = product["price"] * quantity

            total += item_total

            cart_items.append({

                "id": product["id"],
                "name": product["name"],
                "price": product["price"],
                "image": product["image"],
                "quantity": quantity,
                "item_total": item_total

            })

    return render_template(
        "cart.html",
        cart_items=cart_items,
        total=total
    )


@app.route("/profile")
def profile():

    return render_template("profile.html")


if __name__ == "__main__":

    app.run(debug=True)