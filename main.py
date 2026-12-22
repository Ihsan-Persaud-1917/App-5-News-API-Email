import requests as rq
import os

API_KEY = os.getenv('API_KEY')
url = 'https://api.spaceflightnewsapi.net/v4/articles/'

data = rq.get(url, params={'limit':2})
articles = data.json()

for article in articles['results']:
    print(article['title'])
    print(article['authors'][0]['name'])
