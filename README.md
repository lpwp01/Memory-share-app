# ✨ MemoryShare

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0-green?style=for-the-badge&logo=flask)
![Bootstrap](https://img.shields.io/badge/Frontend-Glassmorphism-pink?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-orange?style=for-the-badge)

**MemoryShare** is a modern, aesthetic media sharing platform built with Flask. It features a stunning **Glassmorphism UI**, secure authentication, and a dedicated **Admin Panel** to manage users and content. 

Created by **lpwp_creation** (2025).

---

## 🌟 Features

*   **🎨 Modern UI:** Beautiful "Aurora" background with Glassmorphism navigation and cards.
*   **🔐 Secure Authentication:** User Login, Signup, and Logout functionality.
*   **📸 Media Uploads:** Support for uploading both **Images** and **Videos**.
*   **👁️ Privacy Controls:** Users can set posts as **Public** or **Private**.
*   **👑 Super Admin Panel:** A hidden dashboard to manage/delete users and posts.
*   **📱 Responsive Design:** Fully optimized for Desktop and Mobile devices.
*   **📂 Gallery View:** Separate dedicated galleries for Photos and Videos.

---

## 🛠️ Tech Stack

*   **Backend:** Python, Flask, Flask-SQLAlchemy, Flask-Login.
*   **Database:** SQLite (Local) / PostgreSQL (Production).
*   **Frontend:** HTML5, CSS3 (Custom Glass Effect), JavaScript.
*   **Deployment:** Render / Gunicorn.

---

## 🚀 Installation & Setup

Follow these steps to run the project locally on your machine.

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/memory_share_app.git
cd memory_share_app
2. Create a Virtual Environment (Optional but Recommended)
code
Bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
3. Install Dependencies
code
Bash
pip install -r requirements.txt
4. Run the Application
code
Bash
python app.py
The app will start at http://127.0.0.1:5000/.
👑 Super Admin Setup
By default, new users are not admins. The Admin Panel URL (/admin) is hidden and protected. To make yourself an Admin, follow these steps:
Sign Up normally in the app (e.g., email: admin@mail.com).
Open your terminal/command prompt.
Create a script named set_admin.py or run these commands in the python shell:
code
Python
# python set_admin.py

from app import app, db, User

TARGET_EMAIL = "admin@mail.com"  # Change this to your email

with app.app_context():
    user = User.query.filter_by(email=TARGET_EMAIL).first()
    if user:
        user.is_admin = True
        db.session.commit()
        print(f"Success! {user.username} is now an Admin.")
    else:
        print("User not found! Please signup first.")
Access the Dashboard:
Go to: http://127.0.0.1:5000/admin
You will now see the Admin Dashboard to manage users and posts.
📂 Project Structure
code
Bash
memory_app/
├── app.py              # Main application file (Routes & Models)
├── memories.db         # Database file (Created after running app)
├── requirements.txt    # Project dependencies
├── .gitignore          # Files to ignore in Git
├── static/
│   ├── css/            # Stylesheets (base.css, etc.)
│   ├── js/             # JavaScript files
│   ├── images/         # User uploaded images
│   └── videos/         # User uploaded videos
└── templates/
    ├── base.html       # Base layout (Navbar & Footer)
    ├── admin.html      # Admin Dashboard
    ├── index.html      # Home Page
    └── ...             # Other HTML pages
🌍 Deployment (Render)
To deploy this app on Render.com:
Push your code to GitHub.
Create a New Web Service on Render.
Connect your repository.
Build Command: pip install -r requirements.txt
Start Command: gunicorn app:app
Add Environment Variable: SECRET_KEY.
🤝 Contributing
Fork the repository.
Create a new branch (git checkout -b feature-name).
Commit your changes (git commit -m 'Add some feature').
Push to the branch (git push origin feature-name).
Open a Pull Request.
<p align="center">
Created with ❤️ by <b>lpwp_creation</b> | 2025
</p>
```
## 📸 Screenshots

### 🏠 Home Page
![Home Page](static/screen-shots/home.png)

### 👑 Admin Dashboard
![Admin Panel](static/screen-shots/admin-page.png)

### 📤 Upload Page
![Upload Photo](static/screen-shots/upload-photo.png)

<!-- Agar Video Upload bhi dikhana hai to niche wali line uncomment karein -->
<!-- ![Upload Video](static/screen-shots/upload-video.png) -->

### 🖼️ Gallery
![Gallery](static/screen-shots/gallery.png)

### 🔐 Authentication (Login & Signup)
<p float="left">
  <img src="static/screen-shots/login.png" alt="Login" width="45%" />
  <img src="static/screen-shots/singup.png" alt="Signup" width="45%" /> 
</p>

