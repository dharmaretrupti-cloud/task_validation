import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

ACEINT_TOKEN = os.getenv("ACEINT_TOKEN")

INTERVIEW_PLAN_URL = os.getenv("INTERVIEW_PLAN_URL")



def build_payload(role, experience, duration):
    with open("payload.json","r") as file:
        payload = json.load(file)

    payload["draft"]["title"] = role
    payload["draft"]["role"] = role
    payload["draft"]["experience_level"] = experience
    payload["draft"]["duration"] = duration

    return payload

def generate_topics(role, experience, duration):

    token = os.getenv("ACEINT_TOKEN")

    payload = build_payload(
         role,
         experience,
         duration
    )

    # header provide additional information required for the API to process the request correctly.

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Origin": "https://test-workspace.aceint.ai",
        "Referer": "https://test-workspace.aceint.ai/",
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/126.0.0.0 Safari/537.36"
        ),
    }

    response = requests.post(
        INTERVIEW_PLAN_URL,
        json=payload,
        headers=headers,
        timeout=60
    )

    if response.status_code != 200:
        raise RuntimeError(
            f"API Error {response.status_code}: {response.text}"
        )

    result = response.json()

    return result