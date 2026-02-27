from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "E-Commerce Monolith Running"

@app.route("/users")
def users():
    return jsonify({"service": "User Management"})

@app.route("/products")
def products():
    return jsonify({"service": "Product Catalog"})

@app.route("/orders")
def orders():
    return jsonify({"service": "Order Processing"})

@app.route("/payments")
def payments():
    return jsonify({"service": "Payment Service"})

if __name__ == "__main__":
    app.run(debug=True)
