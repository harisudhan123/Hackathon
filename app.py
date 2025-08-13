from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)

# MongoDB Connection
client = MongoClient("mongodb+srv://Harisudhank:harisudhan478@hari.croxrix.mongodb.net/")  # Change if using Atlas
db = client["reading_list_db"]
books_collection = db["books"]

# Home Page - List books
@app.route('/')
def index():
    books = list(books_collection.find().sort("_id", 1))  # Keep flow same
    return render_template('index.html', books=books)

# Add Book
@app.route('/add', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        status = request.form['status']
        progress = int(request.form['progress'])
        goal = request.form['goal']

        books_collection.insert_one({
            "title": title,
            "author": author,
            "status": status,
            "progress": progress,
            "goal": goal
        })
        return redirect(url_for('index'))
    return render_template('add_book.html')

# Edit Book
@app.route('/edit/<id>', methods=['GET', 'POST'])
def edit_book(id):
    book = books_collection.find_one({"_id": ObjectId(id)})
    if request.method == 'POST':
        books_collection.update_one({"_id": ObjectId(id)}, {
            "$set": {
                "title": request.form['title'],
                "author": request.form['author'],
                "status": request.form['status'],
                "progress": int(request.form['progress']),
                "goal": request.form['goal']
            }
        })
        return redirect(url_for('index'))
    return render_template('edit_book.html', book=book)

# Delete Book
@app.route('/delete/<id>')
def delete_book(id):
    books_collection.delete_one({"_id": ObjectId(id)})
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
