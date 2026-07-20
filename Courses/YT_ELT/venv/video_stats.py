import requests
import json

import os
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(dotenv_path=os.path.join(BASE_DIR, ".env"))

API_KEY = os.getenv("API_KEY")
CHANNEL_HANDLE = "MrBeast"

def get_playlist_id():

    try: 

        url = f"https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={CHANNEL_HANDLE}&key={API_KEY}"


        response = requests.get(url)

        response.raise_for_status()

        # print(respone)

        data = response.json()

        # print(json.dumps(data,indent=4))

        channel_item = data['items'][0]

        channel_playlistId = channel_item["contentDetails"]["relatedPlaylists"]['uploads']

        print(channel_playlistId)

        return channel_playlistId

    except requests.exceptions.RequestException as e:
        raise e

if __name__ == "__main__":
    print("get_playlist_id will be executed")
    get_playlist_id()