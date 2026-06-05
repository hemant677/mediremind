import os
from flask import Blueprint, render_template, url_for, flash, redirect, request, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from app import db
from app.models import Medicine, Schedule
from datetime import datetime, timedelta

medicine_bp = Blueprint('medicine', __name__)

def save_image(image_file):
    if not image_file:
        return 'default_med.png'
    filename = secure_filename(image_file.filename)
    if filename == '':
        return 'default_med.png'
    # Adding a timestamp to prevent overwriting
    filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{filename}"
    filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
    image_file.save(filepath)
    return filename

def generate_schedules(medicine):
    """Generate schedule entries based on frequency and duration."""
    # This is a simple generator. Real app needs more complex logic for 'Daily', 'Weekly' etc.
    start_date = datetime.now().date()
    time_obj = datetime.strptime(medicine.time_of_day, '%H:%M').time()
    
    if medicine.frequency == 'Daily':
        for i in range(medicine.duration):
            schedule_date = start_date + timedelta(days=i)
            schedule_time = datetime.combine(schedule_date, time_obj)
            
            # Skip if it's in the past for today
            if schedule_time < datetime.now():
                schedule_time = schedule_time + timedelta(days=1)
                
            schedule = Schedule(medicine_id=medicine.id, user_id=medicine.user_id, scheduled_time=schedule_time)
            db.session.add(schedule)
            
    # Commit is handled by the caller

@medicine_bp.route('/medicines')
@login_required
def list_medicines():
    medicines = Medicine.query.filter_by(user_id=current_user.id).all()
    return render_template('medicines/list.html', medicines=medicines)

@medicine_bp.route('/medicine/new', methods=['GET', 'POST'])
@login_required
def new_medicine():
    if request.method == 'POST':
        name = request.form.get('name')
        dosage = request.form.get('dosage')
        frequency = request.form.get('frequency')
        duration = int(request.form.get('duration', 7))
        category = request.form.get('category')
        time_of_day = request.form.get('time_of_day', '09:00')
        
        image_file = request.files.get('image')
        image_filename = save_image(image_file)
        
        medicine = Medicine(
            user_id=current_user.id, name=name, dosage=dosage, 
            frequency=frequency, duration=duration, category=category,
            time_of_day=time_of_day, image_file=image_filename
        )
        db.session.add(medicine)
        db.session.commit() # Commit to get medicine.id
        
        generate_schedules(medicine)
        db.session.commit()
        
        flash('Medicine added successfully!', 'success')
        return redirect(url_for('medicine.list_medicines'))
        
    return render_template('medicines/form.html', legend='New Medicine')

@medicine_bp.route('/schedule/<int:schedule_id>/take', methods=['POST'])
@login_required
def take_medicine(schedule_id):
    schedule = Schedule.query.get_or_404(schedule_id)
    if schedule.user_id != current_user.id:
        return 'Unauthorized', 403
    
    schedule.status = 'taken'
    db.session.commit()
    flash('Marked as taken!', 'success')
    return redirect(request.referrer or url_for('main.dashboard'))

@medicine_bp.route('/schedule/<int:schedule_id>/snooze', methods=['POST'])
@login_required
def snooze_medicine(schedule_id):
    schedule = Schedule.query.get_or_404(schedule_id)
    if schedule.user_id != current_user.id:
        return 'Unauthorized', 403
    
    # Snooze for 30 minutes
    schedule.snoozed_until = datetime.now() + timedelta(minutes=30)
    db.session.commit()
    flash('Remind me in 30 minutes!', 'info')
    return redirect(request.referrer or url_for('main.dashboard'))
