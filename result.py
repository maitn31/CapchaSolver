import time
import requests
import sys


def main():
    ID = sys.argv[1]
    result_url = "https://api.2captcha.com/getTaskResult"

    while True:
        result_response = requests.post(result_url, json={
            "clientKey": "1affb72265e305c41bed523fafa9732e",
            "taskId": ID
        })
        result_data = result_response.json()

        if result_data["status"] == "ready":
            answer = result_data["solution"]["text"]
            print(f"CAPTCHA Solved: {answer}")

            break
        else:
            print("Waiting for the result...")
            time.sleep(5)

if __name__ == "__main__":
    main()