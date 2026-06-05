from apscheduler.schedulers.background import BackgroundScheduler
import atexit
from app import db
from app.models import Schedule, Medicine
from datetime import datetime, timedelta

def check_reminders(app):
    with app.app_context():
        now = datetime.now()
        # Find schedules that are pending and their time has come (or passed within last 5 mins to avoid spam)
        due_schedules = Schedule.query.filter(
            Schedule.status == 'pending',
            Schedule.scheduled_time <= now,
            Schedule.scheduled_time >= now - timedelta(minutes=5)
        ).all()
        
        # Also check snoozed ones
        snoozed_schedules = Schedule.query.filter(
            Schedule.status == 'pending',
            Schedule.snoozed_until != None,
            Schedule.snoozed_until <= now
        ).all()

        schedules_to_notify = due_schedules + snoozed_schedules

        for schedule in schedules_to_notify:
            # Here we would normally send an email or push notification
            print(f"🔔 REMINDER: Time to take {schedule.medicine.name} ({schedule.medicine.dosage}) - User: {schedule.user_id}")
            
            # Reset snooze if it was triggered
            if schedule.snoozed_until and schedule.snoozed_until <= now:
                schedule.snoozed_until = None
                db.session.commit()

def start_scheduler(app):
    scheduler = BackgroundScheduler()
    scheduler.add_job(func=check_reminders, args=[app], trigger="interval", seconds=60)
    scheduler.start()
    
    # Shut down the scheduler when exiting the app
    atexit.register(lambda: scheduler.shutdown())
