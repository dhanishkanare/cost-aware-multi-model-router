# 🤖 Cost-Aware Multi-Model Router

A Python and Streamlit-based AI application that intelligently routes user requests between multiple Large Language Models (LLMs) based on request complexity and confidence.

The system uses a fast model for simple requests and automatically escalates complex or uncertain requests to a stronger model.

The project also includes cost tracking, evaluation, logging, and automated routing tests.

---

## 🚀 Features

- 🤖 Multi-model AI routing
- ⚡ Fast model for simple requests
- 🧠 Strong model for complex requests
- 🔀 Automatic model escalation
- 📊 Confidence-based routing
- 💰 Cost tracking
- 🧪 Router evaluation and testing
- 📝 Application logging
- 🌐 Streamlit web interface
- 🔐 Environment-based API key configuration
- 📁 Data and log storage

---

## 🏗️ System Architecture

```text
                         User Question
                              │
                              ▼
                       ┌──────────────┐
                       │  Streamlit   │
                       │    app.py    │
                       └──────┬───────┘
                              │
                              ▼
                       ┌──────────────┐
                       │    Router    │
                       │   router.py  │
                       └──────┬───────┘
                              │
                    ┌─────────┴─────────┐
                    │                   │
                 Simple              Complex
                 Request              Request
                    │                   │
                    ▼                   ▼
             ┌─────────────┐    ┌─────────────┐
             │ Fast Model  │    │ Strong Model│
             │ gpt-oss-20b │    │gpt-oss-120b │
             └──────┬──────┘    └──────┬──────┘
                    │                   │
                    └─────────┬─────────┘
                              │
                              ▼
                            Answer
                              │
                 ┌────────────┼────────────┐
                 ▼            ▼            ▼
             Cost Track    Evaluation    Logging
```

---

## 🤖 Models

The application uses two models through the Groq API.

### Fast Model

```text
openai/gpt-oss-20b
```

The fast model is intended for simple and straightforward requests.

### Strong Model

```text
openai/gpt-oss-120b
```

The stronger model is used when the router determines that a request is complex or requires additional reasoning.

> Both models are accessed through Groq. An OpenAI API key is not required.

---

## 📂 Project Structure

```text
COST_AWARE_ROUTER_PROJECT/
│
├── data/
│   └── Application data and evaluation-related files
│
├── logs/
│   └── Application and routing logs
│
├── .env
│   └── Environment variables and API configuration
│
├── .gitignore
│   └── Files excluded from Git
│
├── app.py
│   └── Streamlit application and user interface
│
├── cost_tracker.py
│   └── Tracks model usage and estimated costs
│
├── evaluator.py
│   └── Evaluates routing/model performance
│
├── logger.py
│   └── Handles application and routing logs
│
├── models.py
│   └── Handles communication with Groq models
│
├── requirements.txt
│   └── Python project dependencies
│
├── router.py
│   └── Main model-routing and escalation logic
│
└── test_router.py
    └── Tests the routing functionality
```

---

## 🔄 How the Router Works

The system follows a cost-aware routing strategy.

### Step 1 — User submits a question

The user enters a question through the Streamlit interface.

### Step 2 — Request analysis

The router analyzes the request and determines its complexity and confidence.

### Step 3 — Fast model

If the request is simple and the router has sufficient confidence, the request is sent to:

```text
openai/gpt-oss-20b
```

### Step 4 — Escalation

If the request is complex or uncertain, the router escalates the request to:

```text
openai/gpt-oss-120b
```

### Step 5 — Result

The application displays:

- Answer
- Model used
- Confidence
- Whether escalation occurred
- Routing reason
- Request complexity

---

## 🧪 Example

### Simple Question

```text
What is Python?
```

Possible result:

```text
Model Used: openai/gpt-oss-20b
Confidence: 95%
Escalated: No
Routing reason: Fast model is sufficient
Complexity: low
```

### Complex Question

```text
Design a production-ready architecture for an AI system
serving 10 million users, including model routing,
caching, databases, security, monitoring, and disaster recovery.
```

Possible result:

```text
Model Used: openai/gpt-oss-120b
Confidence: ...
Escalated: Yes
Routing reason: Complex request requires stronger model
Complexity: high
```

---

## 💰 Cost Tracking

The project includes a dedicated:

```text
cost_tracker.py
```

module for tracking model usage and estimating the cost associated with different model requests.

This allows the application to compare the use of fast and stronger models and supports the goal of reducing unnecessary use of expensive models.

---

## 📊 Evaluation

The:

```text
evaluator.py
```

module is responsible for evaluating the performance of the routing system.

The evaluation can be used to analyze whether requests are being routed to an appropriate model.

Important evaluation factors can include:

- Routing accuracy
- Model selection
- Confidence
- Escalation rate
- Response quality
- Cost efficiency

---

## 📝 Logging

The project includes:

```text
logger.py
```

for application and routing logs.

Logs are stored in:

```text
logs/
```

Logging helps with debugging, monitoring, and analyzing routing behavior.

---

## 🧪 Testing

The project includes:

```text
test_router.py
```

for testing the routing functionality.

Run the tests with:

```bash
python test_router.py
```

If your project uses `pytest`, you can also run:

```bash
pytest
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project directory:

```bash
cd COST_AWARE_ROUTER_PROJECT
```

---

### 2. Create a virtual environment

On Windows:

```bash
python -m venv .venv
```

Activate it:

```bash
.venv\Scripts\activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 API Configuration

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key_here
```

Replace:

```text
your_groq_api_key_here
```

with your actual Groq API key.

### ⚠️ Important

Never upload your API key to GitHub.

Your `.gitignore` should contain:

```text
.env
.venv/
__pycache__/
```

---

## ▶️ Running the Application

Start the Streamlit application with:

```bash
streamlit run app.py
```

After starting the application, Streamlit will provide a local URL.

Usually:

```text
http://localhost:8501
```

Open the URL in your browser.

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Groq API
- Large Language Models (LLMs)
- python-dotenv
- Logging
- Automated testing

---

## 🎯 Project Objective

The objective of this project is to demonstrate how an AI application can intelligently select between different language models based on the complexity and confidence of a user request.

Instead of sending every request to a large and potentially more expensive model, the system attempts to use a faster model for simple requests and only escalates difficult requests when necessary.

This approach aims to balance:

```text
Cost + Speed + Response Quality
```

---

## 📈 Future Improvements

Possible future improvements include:

- Add additional AI models
- Improve complexity classification
- Improve confidence scoring
- Add token-level cost tracking
- Add response latency tracking
- Add model performance dashboards
- Add caching for repeated questions
- Add automatic model fallback
- Add persistent evaluation datasets
- Add more comprehensive automated tests
- Add authentication and user management

---

## 🔐 Security

API keys should always be stored in environment variables.

Do not place API keys directly inside Python source files.

For example, use:

```env
GROQ_API_KEY=your_api_key
```

instead of:

```python
GROQ_API_KEY = "your_actual_api_key"
```

---

## 👨‍💻 Author

**Your Name**

---

## 📄 License

This project is intended for educational and demonstration purposes.