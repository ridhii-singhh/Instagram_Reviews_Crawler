import time
import json
import pandas as pd

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


PROFILE_URL = "https://www.instagram.com/tbahama/"
POST_LIMIT = 3

options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

driver.get("https://www.instagram.com")

print("Login to Instagram manually, then press ENTER here")
input()

driver.get(PROFILE_URL)
time.sleep(6)

post_links = set()

print("Collecting post links...")

while len(post_links) < POST_LIMIT:

    posts = driver.find_elements(By.XPATH, "//article//a")

    for post in posts:
        try:
            href = post.get_attribute("href")
            if href and "/p/" in href:
                post_links.add(href)
        except:
            pass

    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(4)

post_links = list(post_links)[:POST_LIMIT]

print("Collected", len(post_links), "posts")

results = []

for i, post in enumerate(post_links):

    print("Scraping post", i + 1)

    driver.get(post)
    time.sleep(6)

    # load all comments
    while True:
        try:
            more = driver.find_element(By.XPATH, "//span[contains(text(),'View more comments')]")
            more.click()
            time.sleep(2)
        except:
            break

    time.sleep(3)

    comment_blocks = driver.find_elements(By.XPATH, "//ul/div/li")

    print("Comments found:", len(comment_blocks))

    for block in comment_blocks:

        try:
            username = block.find_element(By.XPATH, ".//span[contains(@class,'_ap3a')]").text
        except:
            username = ""

        try:
            comment = block.find_element(By.XPATH, ".//span[@dir='auto']").text
        except:
            comment = ""

        try:
            date = block.find_element(By.XPATH, ".//time").get_attribute("datetime")
        except:
            date = ""

        try:
            likes = block.find_element(By.XPATH, ".//span[contains(text(),'like')]").text
        except:
            likes = "0"

        if comment.strip() != "":
            results.append({
                "post_url": post,
                "username": username,
                "comment": comment,
                "date": date,
                "likes": likes
            })

    time.sleep(3)


df = pd.DataFrame(results)

df.to_csv("profile_comments.csv", index=False)

with open("profile_comments.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4, ensure_ascii=False)

print("Saved profile_comments.csv and profile_comments.json")

driver.quit()