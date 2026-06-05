from flask import Blueprint, render_template, flash, redirect, url_for
from flask_login import login_required, current_user
from app.models import User, Medicine, Schedule
from app import db

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.before_request
@login_required
def restrict_admin():
    if current_user.role != 'admin':
        flash('You are not authorized to view this page.', 'danger')
        return redirect(url_for('main.dashboard'))

@admin_bp.route('/dashboard')
def dashboard():
    users_count = User.query.count()
    medicines_count = Medicine.query.count()
    schedules_count = Schedule.query.count()
    
    return render_template('admin/dashboard.html', 
                           users_count=users_count, 
                           medicines_count=medicines_count,
                           schedules_count=schedules_count)
