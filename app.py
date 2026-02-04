import os, uuid, datetime
from flask import Flask, render_template, request, redirect, url_for, flash, abort
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from functools import wraps # Admin security ke liye

app = Flask(__name__)
app.secret_key = 'super_secret_key_123'

# --- DB Setup ---
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(BASE_DIR, 'memories.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

login_manager = LoginManager(app)
login_manager.login_view = 'login' # Agar login nahi hai to yahan bhejega

# --- Folders ---
UPLOAD_IMG = os.path.join(BASE_DIR, 'static/images')
UPLOAD_VID = os.path.join(BASE_DIR, 'static/videos')
os.makedirs(UPLOAD_IMG, exist_ok=True)
os.makedirs(UPLOAD_VID, exist_ok=True)

# --- Models ---
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True)
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(200))
    is_admin = db.Column(db.Boolean, default=False) # Admin Power
    posts = db.relationship('Post', backref='author', lazy=True)

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))
    description = db.Column(db.Text)
    filename = db.Column(db.String(200))
    file_type = db.Column(db.String(10)) # 'image' or 'video'
    visibility = db.Column(db.String(10)) # 'public' or 'private'
    timestamp = db.Column(db.DateTime, default=datetime.datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

@login_manager.user_loader
def load_user(uid): return db.session.get(User, int(uid))

# --- ADMIN DECORATOR (Security Check) ---
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Agar user login hi nahi hai, to login page par bhejo
        if not current_user.is_authenticated:
            return redirect(url_for('login', next=request.url))
        # Agar login hai par Admin nahi hai
        if not current_user.is_admin:
            flash("You do not have permission to access the Admin Panel.", "error")
            return redirect(url_for('home'))
        return f(*args, **kwargs)
    return decorated_function

# --- BASIC ROUTES ---
@app.route('/')
def home():
    slider_posts = Post.query.filter_by(visibility='public', file_type='image').order_by(Post.timestamp.desc()).limit(8).all()
    return render_template('index.html', slider_posts=slider_posts)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

# --- PHOTO GALLERY ---
@app.route('/gallery/photos')
def gallery_photos():
    posts = Post.query.filter_by(file_type='image', visibility='public').order_by(Post.timestamp.desc()).all()
    return render_template('gallery_photos.html', posts=posts)

# --- VIDEO GALLERY ---
@app.route('/gallery/videos')
def gallery_videos():
    posts = Post.query.filter_by(file_type='video', visibility='public').order_by(Post.timestamp.desc()).all()
    return render_template('gallery_videos.html', posts=posts)

# --- UPLOAD PHOTO ---
@app.route('/upload/photo', methods=['GET', 'POST'])
@login_required
def upload_photo():
    if request.method == 'POST':
        f = request.files.get('file')
        if f:
            fname = str(uuid.uuid4())[:8] + "_" + secure_filename(f.filename)
            f.save(os.path.join(UPLOAD_IMG, fname))
            new_p = Post(title=request.form['title'], description=request.form['desc'], 
                         filename=fname, file_type='image', 
                         visibility=request.form['vis'], user_id=current_user.id)
            db.session.add(new_p)
            db.session.commit()
            flash("Photo Uploaded Successfully!", "success")
            return redirect(url_for('profile'))
    return render_template('upload_photo.html')

# --- UPLOAD VIDEO ---
@app.route('/upload/video', methods=['GET', 'POST'])
@login_required
def upload_video():
    if request.method == 'POST':
        f = request.files.get('file')
        if f:
            fname = str(uuid.uuid4())[:8] + "_" + secure_filename(f.filename)
            f.save(os.path.join(UPLOAD_VID, fname))
            new_p = Post(title=request.form['title'], description=request.form['desc'], 
                         filename=fname, file_type='video', 
                         visibility=request.form['vis'], user_id=current_user.id)
            db.session.add(new_p)
            db.session.commit()
            flash("Video Uploaded Successfully!", "success")
            return redirect(url_for('profile'))
    return render_template('upload_video.html')

@app.route('/profile')
@login_required
def profile():
    user_posts = Post.query.filter_by(user_id=current_user.id).order_by(Post.timestamp.desc()).all()
    return render_template('profile.html', posts=user_posts)

# --- AUTH ROUTES ---
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        u = User.query.filter_by(email=request.form['email']).first()
        if u and check_password_hash(u.password, request.form['password']):
            login_user(u)
            # Agar user /admin access karne ki koshish kar raha tha, to wahan bhej do
            next_page = request.args.get('next')
            if next_page:
                return redirect(next_page)
            return redirect(url_for('profile'))
        flash("Invalid Credentials", "error")
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        # Default user admin nahi hoga (is_admin=False)
        pw = generate_password_hash(request.form['password'], method='scrypt')
        u = User(username=request.form['username'], email=request.form['email'], password=pw)
        db.session.add(u)
        db.session.commit()
        login_user(u)
        return redirect(url_for('profile'))
    return render_template('signup.html')

@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('home'))

@app.route('/view/<int:post_id>')
def view_memory(post_id):
    post = Post.query.get_or_404(post_id)
    return render_template('view_memory.html', post=post)

# --- ADMIN ROUTES (Hidden URL only) ---
@app.route('/admin')
@admin_required # Ye check karega ki user Admin hai ya nahi
def admin_dashboard():
    all_users = User.query.all()
    all_posts = Post.query.order_by(Post.timestamp.desc()).all()
    return render_template('admin.html', users=all_users, posts=all_posts)

@app.route('/admin/delete_post/<int:post_id>')
@admin_required
def delete_post_admin(post_id):
    post = Post.query.get_or_404(post_id)
    try:
        # File delete logic
        if post.file_type == 'image':
            path = os.path.join(UPLOAD_IMG, post.filename)
        else:
            path = os.path.join(UPLOAD_VID, post.filename)
        
        if os.path.exists(path):
            os.remove(path)
    except Exception as e:
        print(f"Error deleting file: {e}")

    db.session.delete(post)
    db.session.commit()
    flash('Post deleted by Admin.', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/delete_user/<int:user_id>')
@admin_required
def delete_user_admin(user_id):
    user = User.query.get_or_404(user_id)
    if user.is_admin:
        flash("You cannot delete another Admin!", "error")
        return redirect(url_for('admin_dashboard'))
        
    db.session.delete(user)
    db.session.commit()
    flash(f'User {user.username} has been deleted.', 'success')
    return redirect(url_for('admin_dashboard'))

if __name__ == '__main__':
    with app.app_context(): db.create_all()
    app.run(debug=True, port=5000)
