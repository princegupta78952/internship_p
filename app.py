import os
from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Database Configuration (SQLite)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///reviews.db'
db = SQLAlchemy(app)

# Gemini API Configuration
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-2.5-flash')

# Database Model (Table)
class Review(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    rating = db.Column(db.Integer, nullable=False)
    text = db.Column(db.Text, nullable=False)

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/add_review', methods=['POST'])
def add_review():
    data = request.json
    new_review = Review(name=data['name'], rating=data['rating'], text=data['review'])
    db.session.add(new_review)
    db.session.commit()
    return jsonify({"message": "Review added successfully!"})

@app.route('/get_reviews', methods=['GET'])
def get_reviews():
    reviews = Review.query.all()
    review_list = [{"name": r.name, "rating": r.rating, "text": r.text} for r in reviews]
    return jsonify(review_list)

@app.route('/ai_summary', methods=['GET'])
def ai_summary():
    reviews = Review.query.all()
    if not reviews:
        return jsonify({"summary": "No reviews yet."})
    
    
    all_text = " ".join([r.text for r in reviews])
    prompt = f"Summarize these product reviews in one short professional sentence: {all_text}"
    
    response = model.generate_content(prompt)
    return jsonify({"summary": response.text})

if __name__ == '__main__':
    app.run(debug=True)