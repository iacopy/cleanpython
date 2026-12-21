"""
This is the main entry point for the Flask app.
"""

# 3rd party
from flask import Flask
from flask import render_template
from flask import request

# A very simple Flask Hello World app for you to get started with...
app = Flask(__name__)


@app.route("/hello")
def hello_world() -> str:
    """
    A simple route that returns a string.
    """
    return "Hello from Flask!"


@app.route("/", methods=["GET", "POST"])
def index() -> str:
    """
    The index page, with a form to submit text for processing.
    """
    if request.method == "POST":
        user_text = request.form["text"]
        output = user_text.upper()
        return render_template("index.html", output=output)
    return render_template("index.html")


if __name__ == "__main__":
    # Never enable debug mode here: the Werkzeug debugger allows remote code execution.
    # For local development use: flask --app cleanpython.flask_app run --debug
    app.run()
