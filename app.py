import requests
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")


def main():
    try:
        params = {
            "part": "snippet,contentDetails",
            "channelId": "UC_x5XG1OV2P6uZZ5FSM9Ttw",
            "maxResults": 25,
            "key": API_KEY,
        }

        response = requests.get(
            "https://youtube.googleapis.com/youtube/v3/playlists", params=params
        )
        print(response.status_code)
        print(response.json())
    except Exception as e:
        raise e


if __name__ == "__main__":
    main()
