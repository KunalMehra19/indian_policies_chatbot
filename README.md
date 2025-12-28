## 🏛️ Indian Welfare Scheme Chatbot (Prototype)

This is a prototype of an AI-powered assistant that matches Indian citizens with relevant government schemes based on their profile.

### 🚀 What We Built

We created a **Hybrid Filtering System** that combines Artificial Intelligence with local data processing:

1. **Frontend**: A simple web interface for users to chat.
2. **AI Layer (Gemini 2.0)**: Used to "read" the user's message and extract key data (Age, Income, Occupation) into a structured format.
3. **Backend (Flask)**: A Python server that takes the AI's output and matches it against a local database of 30+ schemes.

### 🛠️ Key Features

* **Entity Extraction**: Uses the latest Google Gen AI SDK to identify user details from natural language (e.g., *"I am a student earning 50k"*).
* **Smart Guardrails**: The bot won't show random results for greetings like "Hi"; it specifically asks for profile details first.
* **Crash Protection**: Includes safety logic to handle missing data (NoneType) and prevent server errors.
* **CORS Enabled**: Configured to allow seamless communication between the frontend and the local API.

### 📂 File Structure

* `backend/main.py`: The Flask server and AI logic.
* `sample_data.json`: The database containing scheme names, benefits, and eligibility criteria.
* `.env`: Secure storage for your Gemini API Key.

### ⚙️ How to Run

1. **Activate Virtual Environment**: `venv\Scripts\activate`
2. **Install Dependencies**: `pip install flask flask-cors google-genai python-dotenv`
3. **Start Backend**: `python main.py`
4. **Open Frontend**: Launch `index.html` in any browser.
