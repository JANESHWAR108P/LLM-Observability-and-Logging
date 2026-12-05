
import os
import json
import time
import logging
import urllib.request
import urllib.error
from datetime import datetime
from dotenv import load_dotenv

# Load API key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.1-flash-lite"

# Create logs folder
os.makedirs("Set1_LLM_Observability/logs", exist_ok=True)

# Configure logging
logging.basicConfig(
    filename="Set1_LLM_Observability/logs/ai_logs.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8"
)

def ask_gemini(prompt):

    if not API_KEY:
        print("API key not found!")
        return

    url = (
        f"https://generativelanguage.googleapis.com/v1beta/"
        f"models/{MODEL}:generateContent"
    )

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }

    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": API_KEY
        },
        method="POST"
    )

    start_time = time.time()

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))

        end_time = time.time()
        response_time = round(end_time - start_time, 2)

        answer = result["candidates"][0]["content"]["parts"][0]["text"]

        # Approximate token count
        usage = result.get("usageMetadata", {})
        token_count = usage.get("totalTokenCount", "Not available")

        # Save logs
        log_data = {
            "timestamp": datetime.now().isoformat(),
            "level": "INFO",
            "prompt": prompt,
            "response": answer,
            "response_time_seconds": response_time,
            "token_usage": token_count
        }

        logging.info(json.dumps(log_data, ensure_ascii=False))

        print("\nGemini Response:")
        print(answer)

        print("\nResponse Time:", response_time, "seconds")
        print("Token Usage:", token_count)

   
    except urllib.error.HTTPError as error:
        error_message = error.read().decode("utf-8")

        error_log = {
            "timestamp": datetime.now().isoformat(),
            "level": "ERROR",
            "error_type": "HTTPError",
            "error_code": error.code,
            "message": error_message
        }

        logging.error(json.dumps(error_log, ensure_ascii=False))
        print("API Error:", error.code, error_message)

    except Exception as error:

        error_log = {
            "timestamp": datetime.now().isoformat(),
            "level": "ERROR",
            "error_type": type(error).__name__,
            "message": str(error)
        }

        logging.error(json.dumps(error_log, ensure_ascii=False))
        print("Error:", error)



# Main program
print("===== AI OBSERVABILITY APPLICATION =====")

user_prompt = input("\nEnter your question: ")

if user_prompt.strip():
    ask_gemini(user_prompt)
else:
    print("Please enter a valid question.")
