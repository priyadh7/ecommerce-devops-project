from flask import Flask
import requests

app = Flask(__name__)

@app.route("/users")
def users():
    return requests.get("http://user-service:5001/").text

@app.route("/products")
def products():
    return requests.get("http://product-service:5002/").text

@app.route("/orders")
def orders():
    return requests.get("http://order-service:5003/").text

@app.route("/payments")
def payments():
    return requests.get("http://payment-service:5004/").text

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
