
import os
import json
import requests
from dotenv import load_dotenv

# Load API key
load_dotenv()
API_KEY = os.getenv("API_KEY")


# 1. Send API key through headers
print("\n--- API KEY ---")

try:
    response = requests.get(
        "https://httpbin.org/headers",
        headers={"X-API-Key": API_KEY},
        timeout=5
    )

    response.raise_for_status()

    data = response.json()
    print("Received API Key:", data["headers"]["X-Api-Key"])

except requests.exceptions.Timeout:
    print("Request timed out!")

except requests.exceptions.ConnectionError:
    print("Connection failed!")

except requests.exceptions.HTTPError:
    print("HTTP error occurred!")


# 2. Test timeout
print("\n--- TIMEOUT TEST ---")

try:
    response = requests.get(
        "https://httpbin.org/delay/10",
        timeout=3
    )

    response.raise_for_status()
    print("Request successful!")

except requests.exceptions.Timeout:
    print("Server is taking too long. Try again!")

except requests.exceptions.ConnectionError:
    print("Connection failed!")


# 3. Handle HTTP 500 error
print("\n--- HTTP ERROR ---")

try:
    response = requests.get(
        "https://httpbin.org/status/500",
        timeout=5
    )

    response.raise_for_status()

except requests.exceptions.HTTPError:
    print("Server error! Status:", response.status_code)

except requests.exceptions.Timeout:
    print("Request timed out!")

except requests.exceptions.ConnectionError:
    print("Connection failed!")


# 4. Read nested JSON and save it
print("\n--- NESTED JSON ---")

try:
    response = requests.get(
        "https://httpbin.org/json",
        timeout=5
    )

    response.raise_for_status()

    data = response.json()

    slideshow = data.get("slideshow", {})

    result = {
        "author": slideshow.get("author"),
        "title": slideshow.get("title"),
        "slides": slideshow.get("slides", [])
    }

    with open("result.json", "w") as file:
        json.dump(result, file, indent=4)

    print("Author:", result["author"])
    print("Title:", result["title"])
    print("JSON saved successfully!")

except requests.exceptions.Timeout:
    print("Request timed out!")

except requests.exceptions.ConnectionError:
    print("Connection failed!")

except requests.exceptions.HTTPError:
    print("HTTP error occurred!")
