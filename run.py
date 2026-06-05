from dotenv import load_dotenv
load_dotenv()

from app import create_app
from app.scheduler import start_scheduler

app = create_app()

if __name__ == '__main__':
    # Start the background scheduler for reminders
    start_scheduler(app)
    app.run(host='0.0.0.0', debug=True, use_reloader=False) # Disable reloader when using APScheduler to avoid duplicate jobs
