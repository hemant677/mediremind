from datetime import datetime
from app import db, login_manager
from flask_login import UserMixin

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(60), nullable=False)
    role = db.Column(db.String(10), nullable=False, default='user') # 'user' or 'admin'
    emergency_contact = db.Column(db.String(120), nullable=True)
    medicines = db.relationship('Medicine', backref='patient', lazy=True, cascade='all, delete-orphan')

class Medicine(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    dosage = db.Column(db.String(50), nullable=False)
    frequency = db.Column(db.String(50), nullable=False) # e.g., 'Daily', 'Weekly', 'Custom'
    duration = db.Column(db.Integer, nullable=False) # in days
    category = db.Column(db.String(50), nullable=False)
    image_file = db.Column(db.String(50), nullable=False, default='default_med.png')
    time_of_day = db.Column(db.String(10), nullable=False, default='09:00') # Base time for daily
    schedules = db.relationship('Schedule', backref='medicine', lazy=True, cascade='all, delete-orphan')

class Schedule(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    medicine_id = db.Column(db.Integer, db.ForeignKey('medicine.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False) # Denormalized for easier querying
    scheduled_time = db.Column(db.DateTime, nullable=False)
    status = db.Column(db.String(20), nullable=False, default='pending') # 'pending', 'taken', 'missed'
    snoozed_until = db.Column(db.DateTime, nullable=True)
