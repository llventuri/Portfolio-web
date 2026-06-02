from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about-me")
def about():
    return render_template("about.html")

@app.route("/cv")
def cv():
    return render_template("cv.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

app.run(debug=True)
