from flask import Flask, render_template

app = Flask(__name__)

BOOKS = [
    {"title": "Clean Code", "author": "Robert C. Martin"},
    {"title": "The Pragmatic Programmer", "author": "Hunt & Thomas"},
    {"title": "Fluent Python", "author": "Luciano Ramalho"},
]

@app.route("/")
def home():
    return render_template("index.html", books=BOOKS)

if __name__ == "__main__":
    app.run(debug=True)