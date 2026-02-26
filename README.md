# groq-chatbot
**GROQ-ChatBot**

This mini project was created as part of an assignment given by my lecturer, Mario Zahariev, during the Programming Fundamentals course at SoftUni.

## 🌟 Overview
This is a simple web-based chatbot powered by **Flask** and the **Groq API**. It allows users to interact with a powerful AI model through a clean and intuitive web interface.

## 🛠️ Tech Stack
* **Backend:** Python, Flask
* **AI Integration:** Groq API (using `requests`)
* **Environment Management:** `python-dotenv`
* **Frontend:** HTML, CSS (Flask templates)

## 🚀 Features
* Real-time communication with Groq's AI models.
* Secure API key management using environment variables.
* Lightweight and easy to run locally.

  ## ⚙️ Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/groq-chatbot.git](https://github.com/YOUR_USERNAME/groq-chatbot.git)

2. **Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate

3. **Install dependencies:
   ```bash
   pip install flask requests python-dotenv
4. **Environment Variables:
   Create a .env file in the root directory and add your credentials(ensure this file is in your .gitignore):
    API_KEY=your_groq_api_key_here
    API_URL=[https://api.groq.com/openai/v1/chat/completions](https://api.groq.com/openai/v1/chat/completions)
    MODEL=llama3-8b-8192

5. **Run the application:
   ```bash
   python app.py
OR
  ```bash
  py app.py
