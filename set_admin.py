from app import app, db, User

# Apna email yahan likhein jo signup kiya hai
TARGET_EMAIL = "admin@mail.com" 

with app.app_context():
    u = User.query.filter_by(email=TARGET_EMAIL).first()
    if u:
        u.is_admin = True
        db.session.commit()
        print(f"{u.username} is now Admin!")
    else:
        print("User not found!")
