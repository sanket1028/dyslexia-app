from flask import Flask, jsonify, request
from flask_cors import CORS
from dotenv import load_dotenv
from services.langchain_service import WordGeneratorService

load_dotenv()
app = Flask(__name__)
CORS(app)
word_generator = WordGeneratorService()

@app.route('/api/generate-word', methods=['GET'])
def generate_word():
    try:
        result = word_generator.generate_word_with_options()
        return jsonify(result), 200
    except Exception as e:
            
        return jsonify({"error": str(e)}), 500

@app.route('/api/log-attempt', methods=['POST'])
def log_attempt():
    try:
        data = request.get_json()
        word = data.get('word')
        correct = data.get('correct')
        
        if word is None or correct is None:
            return jsonify({"error": "Missing word or correct flag"}), 400
            
        word_generator.log_attempt(word, correct)
        return jsonify({"success": True}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/user', methods=['POST'])
def update_user():
    try:
        data = request.get_json()
        name = data.get('name')
        age = data.get('age')
        difficulty_level = data.get('difficultyLevel')
        
        if not name or not age or not difficulty_level:
            return jsonify({"error": "Missing required user details"}), 400
            
        user_data = {
            "name": name,
            "age": age,
            "difficultyLevel": difficulty_level
        }
        
        # Store user data in service
        word_generator.update_user_settings(user_data)
        return jsonify({"success": True, "user": user_data}), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)