from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Temporary storage (no database)
books = []

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        title = request.form["title"]
        author = request.form["author"]
        price = request.form["price"]

        books.append({
            "title": title,
            "author": author,
            "price": price
        })

        return redirect(url_for("home"))

    return render_template("index.html", books=books)


@app.route("/delete/<int:index>")
def delete(index):
    books.pop(index)
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
