import requests
import os

def realtime_search(query):

    url = "https://www.searchapi.io/api/v1/search"

    params = {
        "engine":"google",
        "q":query,
        "api_key":os.getenv("SEARCH_API_KEY")
    }

    r = requests.get(url, params=params)

    data = r.json()

    return data["organic_results"][0]["snippet"]
