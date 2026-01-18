"""
Main API module for TheIntelligenceHub.
VFS Global Corporate Style Architecture.
"""

import os
import requests
from flask import Flask, render_template

base_dir = os.path.dirname(__file__)
template_path = os.path.abspath(os.path.join(base_dir, "../templates"))
static_path = os.path.abspath(os.path.join(base_dir, "../static"))

app = Flask(__name__, template_folder=template_path, static_folder=static_path)

IS_ACADEMIC_MODE = True
NEWS_KEY = "39bbc467ab07459396692bfbc8564151"
AIR_KEY = "e6f87644-fdb1-4963-a391-1d66b790ded0"
WALLET = "0x5b2ca3bac67d28d254a16fe3341ca6a136913ed3"


def get_context():
    return {
        "is_academic": IS_ACADEMIC_MODE,
        "wallet": WALLET,
        "matric": "Nou223099003",
        "centre": "NOUN Abeokuta Centre",
    }


@app.route("/")
def home():
    url = f"https://newsapi.org/v2/everything?q=tourism+aviation&pageSize=3&apiKey={NEWS_KEY}"
    try:
        news = requests.get(url, timeout=5).json().get("articles", [])
    except Exception:
        news = []
    return render_template("index.html", news=news, **get_context())


@app.route("/aviation")
def aviation():
    url = f"https://airlabs.co/api/v9/schedules?api_key={AIR_KEY}"
    try:
        data = requests.get(url, timeout=5).json().get("response", [])
        flights = data if isinstance(data, list) else []
    except Exception:
        flights = []
    return render_template("aviation.html", flights=flights, **get_context())


@app.route("/logbook")
def logbook():
    return render_template("logbook.html", **get_context())


@app.route("/rewards")
def rewards():
    return render_template("reward.html", **get_context())


@app.route("/contact")
def contact():
    return render_template("contacts.html", **get_context())


@app.route("/admin")
def admin():
    return render_template("admin.html", visits=150, percent=15, **get_context())


@app.route("/privacy")
def privacy():
    return render_template("privacy.html", **get_context())


if __name__ == "__main__":
    app.run(debug=True)
