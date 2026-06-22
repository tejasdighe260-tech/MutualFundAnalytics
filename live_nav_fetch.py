import requests
import pandas as pd

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url)

data = response.json()

df = pd.DataFrame(data["data"])

df.to_csv("data/raw/live_nav_history.csv", index=False)

print("Live NAV saved successfully")
