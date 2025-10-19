from flask import Flask, request, jsonify, redirect, render_template
from flask_sqlalchemy import SQLAlchemy
import string
import random
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///urls.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Database Model
class URL(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    original_url = db.Column(db.String(2048), nullable=False)
    short_code = db.Column(db.String(10), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    clicks = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f'<URL {self.short_code}>'

# Generate unique short code
def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits
    while True:
        short_code = ''.join(random.choice(characters) for _ in range(length))
        if not URL.query.filter_by(short_code=short_code).first():
            return short_code

# Create database tables
with app.app_context():
    db.create_all()

# Routes
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    
    if not data or 'url' not in data:
        return jsonify({'error': 'URL is required'}), 400
    
    original_url = data['url']
    
    # Validate URL
    if not original_url.startswith(('http://', 'https://')):
        original_url = 'https://' + original_url
    
    # Check if URL already exists
    existing_url = URL.query.filter_by(original_url=original_url).first()
    if existing_url:
        short_url = request.host_url + existing_url.short_code
        return jsonify({
            'original_url': original_url,
            'short_code': existing_url.short_code,
            'short_url': short_url,
            'message': 'URL already shortened'
        }), 200
    
    # Generate new short code
    short_code = generate_short_code()
    
    # Save to database
    new_url = URL(original_url=original_url, short_code=short_code)
    db.session.add(new_url)
    db.session.commit()
    
    short_url = request.host_url + short_code
    
    return jsonify({
        'original_url': original_url,
        'short_code': short_code,
        'short_url': short_url,
        'message': 'URL shortened successfully'
    }), 201

@app.route('/<short_code>')
def redirect_to_url(short_code):
    url = URL.query.filter_by(short_code=short_code).first()
    
    if url:
        # Increment click counter
        url.clicks += 1
        db.session.commit()
        return redirect(url.original_url)
    else:
        return jsonify({'error': 'Short URL not found'}), 404

@app.route('/api/stats/<short_code>')
def get_stats(short_code):
    url = URL.query.filter_by(short_code=short_code).first()
    
    if url:
        return jsonify({
            'short_code': url.short_code,
            'original_url': url.original_url,
            'clicks': url.clicks,
            'created_at': url.created_at.isoformat()
        }), 200
    else:
        return jsonify({'error': 'Short URL not found'}), 404

@app.route('/api/urls', methods=['GET'])
def get_all_urls():
    urls = URL.query.order_by(URL.created_at.desc()).all()
    return jsonify([{
        'short_code': url.short_code,
        'original_url': url.original_url,
        'clicks': url.clicks,
        'created_at': url.created_at.isoformat()
    } for url in urls]), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)
