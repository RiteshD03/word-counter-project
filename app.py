from flask import Flask, render_template, request
from file_reader import read_any_file, count_words_in_text

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    word_count = None

    if request.method == "POST":
        if "file" not in request.files:
            return render_template("index.html", error="No file uploaded!")

        file = request.files["file"]
        filename = file.filename

        content = read_any_file(file, filename)

        if content is None:
            return render_template("index.html", error="Unsupported file type!")

        word_count = count_words_in_text(content)

    return render_template("index.html", word_count=word_count)

if __name__ == "__main__":
    app.run(debug=True)
