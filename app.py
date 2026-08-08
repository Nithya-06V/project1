from flask import Flask, render_template, request, redirect, url_for, session, send_from_directory

app = Flask(__name__, template_folder=".", static_folder=None)

app.secret_key = "product_buying_secret_key"


@app.route("/static/<path:filename>")
def static(filename):
    return send_from_directory(app.root_path, filename)


# =========================
# SAMPLE USERS
# =========================

users = {
    "nithya@gmail.com": "123456"
}


# =========================
# SAMPLE PRODUCTS
# =========================

products = [
    {
        "id": 1,
        "name": "Wireless Headphones",
        "price": 1499,
        "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e"
    },
    {
        "id": 2,
        "name": "Smart Watch",
        "price": 2499,
        "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30"
    },
    {
        "id": 3,
        "name": "Laptop",
        "price": 54999,
        "image": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853"
    },
    {
        "id": 4,
        "name": "Smartphone",
        "price": 29999,
        "image": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9"
    }
]


# =========================
# HOME PAGE
# =========================

@app.route("/")
def home():

    if "user" not in session:
        return redirect(url_for("login"))

    return render_template(
        "home.html",
        products=products
    )


@app.route("/products/add", methods=["GET", "POST"])
def add_product():

    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        image = request.form.get("image", "").strip()

        try:
            price = float(request.form.get("price", ""))
        except ValueError:
            price = 0

        if not name or price <= 0:
            return render_template(
                "product_form.html",
                title="Add Product",
                button_text="Add Product",
                error="Enter a product name and a price greater than zero.",
                product=request.form
            )

        next_id = max((product["id"] for product in products), default=0) + 1
        products.append({
            "id": next_id,
            "name": name,
            "price": price,
            "image": image or "https://images.unsplash.com/photo-1560393464-5c69a73c5770"
        })

        return redirect(url_for("home"))

    return render_template(
        "product_form.html",
        title="Add Product",
        button_text="Add Product",
        product={}
    )


@app.route("/products/edit/<int:product_id>", methods=["GET", "POST"])
def edit_product(product_id):

    if "user" not in session:
        return redirect(url_for("login"))

    product = next((item for item in products if item["id"] == product_id), None)

    if product is None:
        return "Product not found", 404

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        image = request.form.get("image", "").strip()

        try:
            price = float(request.form.get("price", ""))
        except ValueError:
            price = 0

        if not name or price <= 0:
            return render_template(
                "product_form.html",
                title="Edit Product",
                button_text="Save Changes",
                error="Enter a product name and a price greater than zero.",
                product=request.form
            )

        product.update({
            "name": name,
            "price": price,
            "image": image or product["image"]
        })

        return redirect(url_for("home"))

    return render_template(
        "product_form.html",
        title="Edit Product",
        button_text="Save Changes",
        product=product
    )


@app.post("/products/delete/<int:product_id>")
def delete_product(product_id):

    if "user" not in session:
        return redirect(url_for("login"))

    product = next((item for item in products if item["id"] == product_id), None)

    if product is None:
        return "Product not found", 404

    products.remove(product)
    return redirect(url_for("home"))


# =========================
# LOGIN
# =========================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        if email in users and users[email] == password:

            session["user"] = email

            return redirect(url_for("home"))

        return render_template(
            "login.html",
            error="Invalid email or password"
        )

    return render_template("login.html")


# =========================
# REGISTER
# =========================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        if email in users:

            return render_template(
                "register.html",
                error="Email already registered"
            )

        users[email] = password

        return redirect(url_for("login"))

    return render_template("register.html")


# =========================
# BUY PRODUCT
# =========================

@app.route("/buy/<int:product_id>")
def buy(product_id):

    if "user" not in session:
        return redirect(url_for("login"))

    product = next(
        (p for p in products if p["id"] == product_id),
        None
    )

    if product:

        return f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Order Successful</title>
        </head>

        <body>

            <h1>Order Successful!</h1>

            <h2>{product['name']}</h2>

            <p>Price: ₹{product['price']}</p>

            <p>Thank you for your purchase.</p>

            <a href="/">Continue Shopping</a>

        </body>
        </html>
        """

    return "Product not found"


# =========================
# LOGOUT
# =========================

@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect(url_for("login"))


# =========================
# RUN APPLICATION
# =========================

if __name__ == "__main__":
    app.run(debug=True)