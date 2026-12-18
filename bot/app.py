from flask import Flask, jsonify, request

from .answers import answer
from .config import ADMIN_PASSWORD, ADMIN_USER
from .refunds import discount, refund_amount

app = Flask(__name__)


@app.post("/chat")
def chat():
    question = request.json.get("question", "")[:500]
    print("question:", question)
    return jsonify({"answer": answer(question)})


@app.post("/refund")
def refund():
    body = request.json
    amount = refund_amount(float(body["price"]), int(body["days"]), bool(body.get("opened")))
    return jsonify({"refund": amount})


@app.post("/discount")
def get_discount():
    body = request.json
    return jsonify({"discount": discount(float(body["price"]), bool(body.get("member")))})


@app.post("/admin/login")
def admin_login():
    body = request.json
    if body.get("user") == ADMIN_USER and body.get("password") == ADMIN_PASSWORD:
        return jsonify({"ok": True})
    return jsonify({"ok": False}), 401


if __name__ == "__main__":
    app.run(debug=True)
