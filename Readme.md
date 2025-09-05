# 🤖 LangChain QA Assistant

A simple **Question Answering Assistant** built with **LangChain**, **Mistral AI**, and **Streamlit**.
Ask any question and get clear, concise, and respectful answers in real time.


---

## ✨ Features

* Uses **Mistral Large** model via `mistralai` provider.
* Friendly & professional QA assistant persona.
* Streamlit-based chat interface (runs in browser).
* Prompts designed with **LangChain’s ChatPromptTemplate**.
* Honest answers — doesn’t hallucinate unnecessarily.

---

## ⚙️ Installation

1. **Clone the repository**

```bash
git clone https://github.com/<your-username>/langchain-qa-assistant.git
cd langchain-qa-assistant
```

2. **Create and activate virtual environment**

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

3. **Install requirements**

```bash
pip install -r requirements.txt
```

4. **Set up environment variables**

* Copy `.env.example` to `.env`

```bash
cp .env.example .env
```

* Open `.env` and add your **Mistral API Key**:

```
MISTRAL_API_KEY=your_api_key_here
```

---

## ▶️ Usage

Run the Streamlit app:

```bash
streamlit run app.py
```

Then open the URL in your browser (usually `http://localhost:8501`).

Type your question into the input box and press **Generate**.

---

## 📂 Project Structure

```
langchain-qa-assistant/
│── app.py                 # Main Streamlit app
│── requirements.txt       # Python dependencies
│── .env.example           # Example environment config
│── README.md              # Documentation
```

---

## 📖 Example

**You:** What is LangChain?
**Assistant:** LangChain is a Python framework for building applications powered by large language models. It provides components like prompt templates, chains, memory, and integration with different model providers.

---

## 💡 Future Improvements

* Add conversation history (LangChain Memory).
* Extend to multi-model support (Gemma, LLaMA, etc.).
* Deploy on Hugging Face Spaces or Streamlit Cloud.
* Add voice input/output.

---

## 📜 License

MIT

---

## 🤝 Connect with Me

If you found this project useful or tried it in the hands-on session, let’s connect!
🔗 [Jyoti Nigam on LinkedIn](https://www.linkedin.com/in/jyotinigam-phoenix/)


---
