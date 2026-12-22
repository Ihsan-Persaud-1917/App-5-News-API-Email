import requests as rq
import os
#from send_email import email_send

API_KEY = os.getenv('API_KEY')
url = 'https://api.spaceflightnewsapi.net/v4/articles/'

data = rq.get(url, params={'limit':2})
articles = data.json()

message = "Subject: Today's News\n"
for article in articles['results']:
    if article['title'] is not None:
        item = '\n' + article['title'] \
                + ' (' + article['authors'][0]['name'] + ')' \
                + '\n' + article['url'] \
                + '\n'
        message = message + item
    
print(message)
message = message.encode('utf-8')
# email_send(message)