import pandas as pd
import requests as req


url = "https://en.wikipedia.org/wiki/List_of_The_Simpsons_episodes"

headers ={
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

response = req.get(url, headers=headers)

Simpsons = pd.read_html(response.text)

print(len(Simpsons))
print(Simpsons[1])

