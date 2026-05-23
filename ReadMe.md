# AI Mood Chatbot 🤖

AI-powered chatbot built using Streamlit, LangChain, and Mistral AI that dynamically changes personality based on user-selected mood.

Users can interact with:
- 😡 Angry AI
- 😂 Funny AI
- 😢 Sad AI

The chatbot maintains conversation history using Streamlit session state and generates contextual responses according to the selected personality.

---

## 🚀 Features

- Multiple AI personalities
- Real-time chat interface
- Conversation memory using session state
- Dynamic personality switching
- Clean Streamlit UI
- Reset chat functionality
- Powered by Mistral AI + LangChain

---

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- Mistral AI
- python-dotenv

---

## 📂 Project Structure

```bash
AI-Mood-Chatbot/
│
├── assets/
│   ├── angry.png
│   ├── funny.png
│   └── sad.png
│
├── ui_chatbot.py
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/your-username/AI-Mood-Chatbot.git

cd AI-Mood-Chatbot
```

### 2. Create Virtual Environment

#### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

#### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the root directory:

```env
MISTRAL_API_KEY=your_api_key_here
```

---

## ▶️ Run the Application

```bash
streamlit run ui_chatbot.py
```

---

## 🧠 Architecture

User Input → Streamlit UI → LangChain Messages → Mistral AI → AI Response

---

# Screenshots

<h2>😡 Angry Mode</h2>

<p align="center">
  <img src="assets/angry.png" width="700"/>
</p>

<h2>😂 Funny Mode</h2>

<p align="center">
  <img src="assets/funny.png" width="700"/>
</p>

<h2>😢 Sad Mode</h2>

<p align="center">
  <img src="assets/sad.png" width="700"/>
</p>

---

## 🚀 Future Improvements

- Streaming responses
- Persistent chat memory
- Database integration
- Authentication system
- More AI personalities
- Voice input/output


