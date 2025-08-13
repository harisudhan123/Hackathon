from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from bson.objectid import ObjectId
import datetime

app = Flask(__name__)

# MongoDB connection
client = MongoClient('mongodb+srv://Harisudhank:harisudhan478@hari.croxrix.mongodb.net/')
db = client['reading_list']
books_collection = db['books']

@app.route('/')
def index():
    books = books_collection.find()
    return render_template('index.html', books=books)

@app.route('/add', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        total_pages = int(request.form['total_pages'])
        current_page = int(request.form['current_page'])
        status = request.form['status']
        goal_date = request.form['goal_date']
        
        progress = (current_page / total_pages) * 100 if total_pages > 0 else 0
        
        book = {
            'title': title,
            'author': author,
            'total_pages': total_pages,
            'current_page': current_page,
            'progress': progress,
            'status': status,
            'goal_date': goal_date,
            'added_date': datetime.datetime.now()
        }
        books_collection.insert_one(book)
        return redirect(url_for('index'))
    return render_template('add_book.html')

@app.route('/update/<id>', methods=['GET', 'POST'])
def update_book(id):
    book = books_collection.find_one({'_id': ObjectId(id)})
    if request.method == 'POST':
        current_page = int(request.form['current_page'])
        status = request.form['status']
        progress = (current_page / book['total_pages']) * 100 if book['total_pages'] > 0 else 0
        
        books_collection.update_one(
            {'_id': ObjectId(id)},
            {'$set': {
                'current_page': current_page,
                'progress': progress,
                'status': status
            }}
        )
        return redirect(url_for('index'))
    return render_template('update_book.html', book=book)

@app.route('/delete/<id>')
def delete_book(id):
    books_collection.delete_one({'_id': ObjectId(id)})
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)