from flask import Blueprint, render_template, url_for, redirect, jsonify
from flask_login import login_required, current_user
from app import db
from app.models import Schedule, Medicine
from datetime import datetime

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return render_template('index.html')

@main_bp.route('/dashboard')
@login_required
def dashboard():
    today = datetime.now().date()
    
    # Get today's schedules
    today_schedules = Schedule.query.filter(
        Schedule.user_id == current_user.id,
        db.func.date(Schedule.scheduled_time) == today
    ).order_by(Schedule.scheduled_time).all()
    
    # Get missed schedules
    missed_schedules = Schedule.query.filter(
        Schedule.user_id == current_user.id,
        Schedule.status == 'missed'
    ).order_by(Schedule.scheduled_time.desc()).limit(5).all()

    # Upcoming reminders (today, pending)
    upcoming_schedules = [s for s in today_schedules if s.status == 'pending']
    
    return render_template('dashboard.html', 
                           today_schedules=today_schedules, 
                           missed_schedules=missed_schedules,
                           upcoming_schedules=upcoming_schedules)

@main_bp.route('/api/reminders/due')
@login_required
def check_due_reminders():
    now = datetime.now()
    # Find pending schedules that are due (time is now or passed within last 5 minutes)
    due_schedules = Schedule.query.filter(
        Schedule.user_id == current_user.id,
        Schedule.status == 'pending',
        Schedule.scheduled_time <= now,
        Schedule.scheduled_time >= now - __import__('datetime').timedelta(minutes=5)
    ).all()
    
    # Check snoozed
    snoozed_schedules = Schedule.query.filter(
        Schedule.user_id == current_user.id,
        Schedule.status == 'pending',
        Schedule.snoozed_until != None,
        Schedule.snoozed_until <= now
    ).all()
    
    schedules_to_notify = due_schedules + snoozed_schedules
    
    if schedules_to_notify:
        data = [{
            'id': s.id,
            'medicine_name': s.medicine.name,
            'dosage': s.medicine.dosage,
            'time': s.scheduled_time.strftime('%I:%M %p')
        } for s in schedules_to_notify]
        return jsonify({'due': True, 'reminders': data})
    
    return jsonify({'due': False, 'reminders': []})
