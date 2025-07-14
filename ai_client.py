import requests
from config import AI_API_URL

def call_internal_ai(question):
    payload = {"question": question}
    try:
        response = requests.post(AI_API_URL, json=payload)
        if response.ok:
            return response.json().get("answer", "")
    except Exception as e:
        print("Error contacting AI:", e)
    return ""
