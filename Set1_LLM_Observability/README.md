
# Project--- LLM Observability and Logging

## 1. Project Introduction

Large Language Models (LLMs) are widely used in AI to understand user prompts and generate human like response.

Connecting LLM to an Application simply is not enough, we need to monitor its perfomance as well.

This LLMs based application is developed to demonstrate the concept of monitoring and tracking LLM powered applications.

This is a Project which demonstrate an AI Application created using Gemini API.

It takes the prompts from user and sends to the Gemini models and recive the response and display the result to user terminal.

Along with generating AI responses, It also collect the performance information like response time and token usage and record and save in `.log` file.

It uses Structured JSON logging  to store or record user prompts, AI responses, response time, token usage and errors.

## 2. Features

- Integrated Gemini API.
- User  can give prompts and AI will response accordingly.
- Tracking Response time.
- Tracking Token usage.
- Structured JSON logging.
- Error logging.
- Log file generation.

## 3. Technologies Used

- Python 3.14
- Google Gemini API
- JSON
- Python Logging Module
- urllib
- python-dotenv
- VS Code

## 4. Project Structure

```text
OS3_AI_Assignment/
│
├── .env
├── .gitignore
├── README.md
│
└── Set1_LLM_Observability/
    ├── app.py
    └── logs/
        └── ai_logs.log
```

## 5. Installation

Installed Python and created a virtual environment.

Activated the virtual environment.

Installed the required package and libraries:

```bash
pip install python-dotenv
```

## 6. API Configuration

Created a `.env` file in the root project folder(OS3_AI_Assignment).

Added our Gemini API key within it as `GEMINI_API_KEY`.

```text
GEMINI_API_KEY=my API_KEY_HERE
```
`Can't share my GEMINI_API_KEY due to Security reasons. Please generate your OWN GEMINI_API_KEY from Google AI Studio and add it to your .env file`

## 7. How to Run

- We can run the code as we run our regular codes by clicking the `Run button in VS Code`.
- Run the following command from the project root:

```bash
python Set1_LLM_Observability/app.py
```

Enter any question you wanted to ask when prompted.

The application sends the question you asked to Gemini and then displays the AI response with response time and token usage.

## 8. Logging

All logs are stored and saved in:

`Set1_LLM_Observability/logs/ai_logs.log`

Each successful request records:

- Timestamp
- Log level
- User prompt
- AI response
- Response time
- Token usage

`Errors are also recorded in JSON format.`

## 9. Expected Logging

```text
2026-11-25 09:50:27,124 | INFO | {"timestamp": "2026-11-25T09:50:27.124291", "level": "INFO", "prompt": "hello ", "response": "Hello! How can I help you today?", "response_time_seconds": 1.42, "token_usage": 11}
```

## 10. Expected Output

```text
===== AI OBSERVABILITY APPLICATION =====

Enter your question: hello

Gemini Response:
Hello! How can I help you today?

Response Time: 1.42 seconds
Token Usage: 11
```

## 11. Conclusion

This project demonstrates basic LLM observability by tracking AI requests, responses, performance, token usage, and errors through structured logging.

By intigrating the Google Gemini API with Python, the application accepts the user prompts,generate AI responses and also monitor the performance of it.

This project successfully demonstrate how observability can be implimented in a LLM powered application.