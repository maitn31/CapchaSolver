import requests
import base64
import sys
import pyperclip
import time
from dotenv import load_dotenv
import os

def main():
    image_url = sys.argv[1]
# --- STEP 1: Download image from URL (for normal images only) ---
    image_path = "downloaded_image.png"

    response = requests.get(image_url)
    load_dotenv()
    api_key = os.getenv("API_KEY")

    if response.status_code == 200:
        with open(image_path, "wb") as f:
            f.write(response.content)
        print("Image downloaded successfully.")
    else:
        print("Failed to download image:", response.status_code)

    # --- STEP 2: Encode the downloaded image ---
    with open(image_path, "rb") as image_file:
        encoded_image = base64.b64encode(image_file.read()).decode("utf-8")

    url = "https://api.2captcha.com/createTask"

    data = {
        "clientKey": api_key,
        "task": {
            "type": "ImageToTextTask",
            "body": encoded_image,
            "phrase": False,
            "case": True
        }
    }

    response = requests.post(url, json=data)
    response_data = response.json()

    if response_data["errorId"] == 0:
        task_id = response_data["taskId"]
        print(f"Task created successfully. Task ID: {task_id}")

    else:
        print(f"Error: {response_data['errorDescription']}")

    result_url = "https://api.2captcha.com/getTaskResult"
    while True:
        result_response = requests.post(result_url, json={
            "clientKey": api_key,
            "taskId": task_id
        })
        result_data = result_response.json()

        if result_data["status"] == "ready":
            answer = result_data["solution"]["text"]
            print(f"CAPTCHA Solved: {answer}")
            pyperclip.copy(answer)
            break
        else:
            print("Waiting for the result...")
            time.sleep(5)

if __name__ == "__main__":
    main()