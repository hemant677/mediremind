import os
from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from google import genai

chatbot_bp = Blueprint('chatbot', __name__)

api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None

@chatbot_bp.route('/api/chat', methods=['POST'])
@login_required
def chat():
    data = request.get_json()
    user_message = data.get('message')

    if not user_message:
        return jsonify({'error': 'Message is required'}), 400

    if not client:
        return jsonify({
            'reply': "I'm currently offline because my Gemini API key is missing. Please add `GEMINI_API_KEY` to the `.env` file to activate me!"
        })

    # Prompt engineering to give the bot a persona
    system_prompt = f"You are 'MediBot', a helpful AI assistant built into the Medicine Reminder System. You are talking to {current_user.name}. Keep your answers concise, empathetic, and strictly related to health, medications, and using the app. Disclaimer: Remind the user that you are an AI and they should consult a doctor for serious medical advice."
    
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_message,
            config=genai.types.GenerateContentConfig(
                system_instruction=system_prompt,
            )
        )
        return jsonify({'reply': response.text})
    except Exception as e:
        print(f"Chatbot Error: {e}", flush=True)
        return jsonify({'reply': f"API Error: Please verify your Gemini API Key in the .env file. (Details: {str(e)})"}), 500
