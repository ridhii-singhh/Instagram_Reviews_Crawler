import json
import time
import random

from utils import create_driver
from login import login
from posts import get_post_links
from comments import get_comments
from sentiment import analyze
from config import USERNAME,PASSWORD

driver = create_driver()

login(driver,USERNAME,PASSWORD)

profile_url = input("Enter profile URL: ")
post_limit = int(input("Number of posts: "))

driver.get(profile_url)

post_links = get_post_links(driver,post_limit)

data=[]

for post in post_links:

    print("Scraping:",post)

    comments = get_comments(driver,post)

    post_data={
        "post_url":post,
        "comments":[]
    }

    for c in comments:

        sentiment,score = analyze(c["comment"])

        c["sentiment"]=sentiment
        c["score"]=score

        post_data["comments"].append(c)

    data.append(post_data)

    time.sleep(random.uniform(5,9))


with open("output/reviews.json","w",encoding="utf-8") as f:
    json.dump(data,f,indent=4)

print("Scraping completed")