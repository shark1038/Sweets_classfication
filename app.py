import os
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, logout_user, login_required, current_user, UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import uuid
from datetime import datetime
import json
import re
import base64

# Import your YOLO detection function
from detect import detect_sweets

app = Flask(__name__)
app.secret_key = 'supersecretkey'  # Change this in production

# Create required folders
if not os.path.exists('database'):
    os.makedirs('database')
if not os.path.exists('static/uploads'):
    os.makedirs('static/uploads')
if not os.path.exists('static/css'):
    os.makedirs('static/css')
if not os.path.exists('static/images'):
    os.makedirs('static/images')

# Use absolute path for DB
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['UPLOAD_FOLDER'] = os.path.join(basedir, 'static', 'uploads')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'sweets.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload

# Database setup
db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

# Add custom Jinja2 filter for parsing JSON
@app.template_filter('fromjson')
def fromjson_filter(value):
    try:
        return json.loads(value)
    except:
        return []

# -------------------- MODELS --------------------
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)
    uploads = db.relationship('Upload', backref='user', lazy=True)

class Upload(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(255), nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    detection_results = db.Column(db.Text)  # JSON string of detection results

class Sweet(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text)
    image_url = db.Column(db.String(255))
    video_url = db.Column(db.String(255))

    ingredients = db.relationship('Ingredient', backref='sweet', lazy=True, cascade="all, delete-orphan")
    recipe_steps = db.relationship('RecipeStep', backref='sweet', lazy=True, cascade="all, delete-orphan")

class Ingredient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    quantity = db.Column(db.String(50))
    sweet_id = db.Column(db.Integer, db.ForeignKey('sweet.id'), nullable=False)

class RecipeStep(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    step_number = db.Column(db.Integer)
    instruction = db.Column(db.Text)
    sweet_id = db.Column(db.Integer, db.ForeignKey('sweet.id'), nullable=False)

# -------------------- LOGIN MANAGER --------------------
@login_manager.user_loader
def load_user(user_id):
    # Fix for SQLAlchemy deprecation warning
    return db.session.get(User, int(user_id))

# -------------------- HELPER FUNCTIONS --------------------
def allowed_file(filename):
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_uploaded_file(file):
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        # Add unique identifier to prevent filename collisions
        unique_filename = f"{uuid.uuid4().hex}_{filename}"
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(file_path)
        return file_path, f"/static/uploads/{unique_filename}"
    return None, None

def find_sweet_by_name(sweet_name):
    """Find a sweet by name with flexible matching"""
    # Try exact match first
    sweet = Sweet.query.filter_by(name=sweet_name).first()
    if sweet:
        return sweet
        
    # Try case-insensitive match
    sweet = Sweet.query.filter(Sweet.name.ilike(sweet_name)).first()
    if sweet:
        return sweet
        
    # Try partial match (sweet name contains the search term or vice versa)
    sweets = Sweet.query.all()
    for s in sweets:
        if sweet_name.lower() in s.name.lower() or s.name.lower() in sweet_name.lower():
            return s
            
    # Try removing spaces and special characters for comparison
    def normalize(name):
        return re.sub(r'[^a-zA-Z0-9]', '', name.lower())
        
    normalized_search = normalize(sweet_name)
    for s in sweets:
        if normalized_search == normalize(s.name):
            return s
            
    return None

# -------------------- ROUTES --------------------
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
        
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Validation
        if not email or not password:
            flash('Email and password are required', 'error')
            return redirect(url_for('signup'))
            
        if password != confirm_password:
            flash('Passwords do not match', 'error')
            return redirect(url_for('signup'))
            
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash('Email already exists', 'error')
            return redirect(url_for('signup'))

        # Create new user
        hashed_pw = generate_password_hash(password)
        user = User(email=email, password=hashed_pw)
        db.session.add(user)
        db.session.commit()
        
        # Log in the new user
        login_user(user)
        flash('Account created successfully!', 'success')
        return redirect(url_for('dashboard'))

    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
        
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            flash('Logged in successfully!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid email or password', 'error')
            return redirect(url_for('login'))

    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logged out successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')

@app.route('/upload', methods=['GET', 'POST'])
@login_required
def upload():
    if request.method == 'POST':
        # Check if the post request has the file part
        if 'image' not in request.files:
            flash('No file part', 'error')
            return redirect(request.url)
            
        file = request.files['image']
        
        # If user does not select file, browser also
        # submit an empty part without filename
        if file.filename == '':
            flash('No selected file', 'error')
            return redirect(request.url)
            
        if file and allowed_file(file.filename):
            file_path, file_url = save_uploaded_file(file)
            
            if not file_path:
                flash('Error saving file', 'error')
                return redirect(request.url)
                
            # Detect sweets in the image
            detections = detect_sweets(file_path)
            
            # Save upload record to database
            upload = Upload(
                filename=file_url,
                user_id=current_user.id,
                detection_results=json.dumps(detections)
            )
            db.session.add(upload)
            db.session.commit()
            
            return redirect(url_for('results', upload_id=upload.id))
            
    return render_template('upload.html')

@app.route('/webcam', methods=['GET', 'POST'])
@login_required
def webcam():
    if request.method == 'POST':
        # Handle base64 image data from webcam
        image_data = request.form.get('image')
        if not image_data:
            flash('No image captured', 'error')
            return redirect(url_for('webcam'))
            
        # Save the base64 image
        # Remove the data URL prefix
        image_data = image_data.split(',')[1]
        image_bytes = base64.b64decode(image_data)
        
        # Create a unique filename
        filename = f"{uuid.uuid4().hex}.jpg"
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file_url = f"/static/uploads/{filename}"
        
        # Save the file
        with open(file_path, 'wb') as f:
            f.write(image_bytes)
            
        # Detect sweets in the image
        detections = detect_sweets(file_path)
        
        # Save upload record to database
        upload = Upload(
            filename=file_url,
            user_id=current_user.id,
            detection_results=json.dumps(detections)
        )
        db.session.add(upload)
        db.session.commit()
        
        return redirect(url_for('results', upload_id=upload.id))
            
    return render_template('webcam.html')

# Add the missing results route
@app.route('/results/<int:upload_id>')
@login_required
def results(upload_id):
    # Get the upload from the database
    upload = Upload.query.get_or_404(upload_id)
    
    # Make sure the upload belongs to the current user
    if upload.user_id != current_user.id:
        flash('Unauthorized access', 'danger')
        return redirect(url_for('dashboard'))
    
    return render_template('results.html', upload=upload)

@app.route('/api/sweet/<sweet_name>')
@login_required
def get_sweet_details(sweet_name):
    # Use the flexible matching function
    sweet = find_sweet_by_name(sweet_name)
    
    if not sweet:
        return jsonify({'error': 'Sweet not found'}), 404
        
    # Format the sweet data
    sweet_data = {
        'id': sweet.id,
        'name': sweet.name,
        'description': sweet.description,
        'image_url': sweet.image_url,
        'video_url': sweet.video_url,
        'ingredients': [
            {'name': ing.name, 'quantity': ing.quantity}
            for ing in sweet.ingredients
        ],
        'recipe_steps': [
            {'step_number': step.step_number, 'instruction': step.instruction}
            for step in sorted(sweet.recipe_steps, key=lambda x: x.step_number)
        ]
    }
    
    return jsonify(sweet_data)

@app.route('/history')
@login_required
def history():
    uploads = Upload.query.filter_by(user_id=current_user.id).order_by(Upload.timestamp.desc()).all()
    return render_template('history.html', uploads=uploads)

@app.route('/vr/<int:upload_id>')
@login_required
def vr_view(upload_id):
    upload = Upload.query.get_or_404(upload_id)
    
    # Make sure the upload belongs to the current user
    if upload.user_id != current_user.id:
        flash('Unauthorized access', 'error')
        return redirect(url_for('dashboard'))
        
    # Parse the detection results
    try:
        detections = json.loads(upload.detection_results)
        if not isinstance(detections, list):
            detections = []
    except:
        detections = []
    
    return render_template('vr_view.html', upload=upload, detections=detections)

@app.route('/seed')
def seed_database():
    # Only allow this in development
    if app.debug:
        from seed_data import seed_data
        seed_data(db, Sweet, Ingredient, RecipeStep)
        flash('Database seeded successfully!', 'success')
    return redirect(url_for('index'))

# Add a route to serve the CSS file
@app.route('/static/css/style.css')
def serve_css():
    return app.send_static_file('css/style.css')

# -------------------- MAIN --------------------
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
