# -*- coding: utf-8 -*-
"""
Created on Mon Mar 23 14:25:12 2026

@author: tangu
"""

from flask import Flask, render_template, request
from llm import generate_response
from rag import build_context

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    user_message = ""
    bot_response = ""
    context = ""

    if request.method == "POST":
        user_message = request.form.get("message", "").strip()

        if user_message:
            context = build_context(user_message)
            bot_response = generate_response(user_message)

    return render_template(
        "index.html",
        user_message=user_message,
        bot_response=bot_response,
        context=context
    )

if __name__ == "__main__":
    app.run(debug=True)