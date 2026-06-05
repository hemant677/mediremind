# Medicine Reminder System

A comprehensive, responsive web application and Progressive Web App (PWA) designed to help users manage their medication schedules and receive timely reminders.

## Features

- **User Authentication:** Secure registration and login using Flask-Login and Bcrypt.
- **Medicine Management:** Add, edit, and track medications including dosages and frequencies.
- **Automated Reminders:** Background job scheduling using `APScheduler` to check for due medications.
- **Notifications & Alarms:**
  - In-browser visual modal popups.
  - Audible beep alarms using the Web Audio API.
  - Browser push notifications.
- **AI Chatbot Assistant:** Built-in "MediBot" powered by the Gemini API (`google-genai`) to answer health and medication-related questions.
- **Progressive Web App (PWA):** Installable on mobile devices (iOS/Android) with offline service worker support and custom home screen icons.
- **Admin Dashboard:** Overview of system usage.

## Tech Stack

- **Backend:** Python, Flask, Flask-SQLAlchemy, SQLite, APScheduler
- **Frontend:** HTML5, CSS3, Bootstrap 5, Vanilla JavaScript
- **AI Integration:** Google Gemini API (`google-genai`)

## Installation & Setup

1. **Install dependencies:**
   Make sure you have Python installed, then run:
   ```bash
   pip install -r requirements.txt
   ```
   *(If you don't have a requirements.txt yet, the primary packages are `Flask`, `Flask-SQLAlchemy`, `Flask-Login`, `Flask-Bcrypt`, `APScheduler`, `google-genai`, and `python-dotenv`).*

2. **Environment Configuration:**
   Create a `.env` file in the root directory and add your Gemini API key:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

3. **Run the Application:**
   Start the Flask development server:
   ```bash
   python run.py
   ```
   The application will be available at `http://127.0.0.1:5000` (and on your local network IP for mobile access).

## Usage on Mobile

To install the app on your phone:
1. Ensure your phone and computer are on the same Wi-Fi network.
2. Find your computer's local IP address (e.g., using `ipconfig` on Windows).
3. Open Safari or Chrome on your phone and navigate to `http://<YOUR_IP>:5000`.
4. Tap "Share" -> "Add to Home Screen" (iOS) or "Install App" (Android).
