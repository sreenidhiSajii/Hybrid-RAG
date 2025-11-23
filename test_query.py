# test_query.py
import requests
import json

API_URL = "http://localhost:8000/query"

# Change this question to test different behaviour
QUESTION = "Who is the Prime Minister of India?"
# e.g. for an 'I don't know' case: "Who is the Prime Minister of India?"


def main():
    payload = {
        "question": QUESTION,
        "top_k": 5,
    }

    print(f"Sending question: {QUESTION} - test_query.py:18")
    resp = requests.post(API_URL, json=payload)

    print("Status code: - test_query.py:21", resp.status_code)
    try:
        data = resp.json()
        print(json.dumps(data, indent=2, ensure_ascii=False))
    except Exception as e:
        print("Error reading response: - test_query.py:26", e)
        print("Raw text: - test_query.py:27", resp.text)


if __name__ == "__main__":
    main()
