import os
import json
from flask import Flask, request, jsonify
from flask import render_template # Add this import at the top

from flask_cors import CORS
from dotenv import load_dotenv, find_dotenv
from google import genai 

# 1. Setup Environment and Client
load_dotenv(find_dotenv())
app = Flask(__name__,template_folder='../frontend')
CORS(app)

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 2. Load JSON
json_path = os.path.join(os.path.dirname(__file__), '..', 'sample_data.json')
with open(json_path, 'r', encoding='utf-8') as f:
    schemes_db = json.load(f)

def extract_entities(user_text):
    """Parses text into JSON. Returns defaults if detection fails."""
    prompt = f"Extract age (int or null), income (int or null), and occupation (str or null) from: '{user_text}'. Return ONLY JSON."
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash-lite', 
            contents=prompt
        )
        text = response.text.strip()
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0]
        elif "```" in text:
            text = text.split("```")[1].split("```")[0]
        return json.loads(text.strip())
    except Exception as e:
        print(f"AI Error: {e}")
        return {"age": None, "income": None, "occupation": None}
    

@app.route('/')
def home():
    # This serves your index.html file to the user
    return render_template('test.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    user_input = request.json.get('message', '')
    user_data = extract_entities(user_input)
    
    # --- SAFE PARAMETER CHECKING ---
    u_occ = (user_data.get('occupation') or "").lower()
    
    u_inc = user_data.get('income')
    
    u_age = user_data.get('age') if user_data.get('age') is not None else 0

    if not u_occ and (u_inc is None or u_inc == 0) and u_age == 0:
        return jsonify({
            "eligible_schemes": [],
            "message": "I didn't catch those details. Could you tell me your job, age, or income?"
        })

    matches = []
    search_income = u_inc if u_inc is not None else 9999999

    # --- BASIC MATCHING LOGIC ---
    for s in schemes_db:
        eligibility_text = s.get('eligibility', '').lower()
        occ_match = (u_occ == "") or (u_occ in eligibility_text)
        
        inc_limit = s.get('income_limit', 9999999)
        inc_match = search_income <= inc_limit
        
        max_age_limit = s.get('max_age', 100)
        age_match = (u_age == 0) or (u_age <= max_age_limit)

        if occ_match and inc_match and age_match:
            matches.append({
                "title": s['scheme_name'],
                "benefit": s.get('benefits', 'View details'),
                "link": s.get('details_url', '#')
            })

    return jsonify({
        "extracted_data": user_data,
        "eligible_schemes": matches[:3]
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)