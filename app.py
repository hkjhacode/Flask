from flask import Flask

app=Flask(__name__)

@app.route("/")
def home():
    return "JAI SHRI RAM, BHAI!!!"