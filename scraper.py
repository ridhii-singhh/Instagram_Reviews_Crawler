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

print("Login to Instagram manually then press ENTER")
input()

driver.get(PROFILE_URL)
time.sleep(6)

post_links = set()

print("Collecting post links...")

while len(post_links) < POST_LIMIT:

    links = driver.find_elements(By.TAG_NAME, "a")

    for link in links:
        href = link.get_attribute("href")
        if "/p/" in str(href):
            post_links.add(href)

    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(3)

post_links = list(post_links)[:POST_LIMIT]

print("Collected", len(post_links), "posts")

results = []

for i, post in enumerate(post_links):

    print("Scraping post", i + 1)

    driver.get(post)
    time.sleep(8)

    # load more comments
    while True:
        try:
            more = driver.find_element(By.XPATH, "//span[contains(text(),'View more comments')]")
            driver.execute_script("arguments[0].click();", more)
            time.sleep(2)
        except:
            break

    # ---------------- COMMENT EXTRACTION FIX ---------------- #

    comment_blocks = driver.find_elements(By.XPATH, "//ul/div/li")

    print("Comment blocks found:", len(comment_blocks))

    for block in comment_blocks:

        try:
            username = block.find_element(By.XPATH, ".//span[contains(@class,'_ap3a')]").text
        except:
            username = ""

        try:
            comment = block.find_element(
                By.XPATH,
                ".//span[@dir='auto' and not(contains(@class,'_ap3a'))]"
            ).text
        except:
            comment = ""

        try:
            date = block.find_element(By.XPATH, ".//time").get_attribute("datetime")
        except:
            date = ""

        if username != "" and comment != "":
            results.append({
                "post_url": post,
                "username": username,
                "comment": comment,
                "date": date
            })

    # -------------------------------------------------------- #

    time.sleep(3)


df = pd.DataFrame(results)

df.to_csv("profile_comments.csv", index=False)

with open("profile_comments.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4, ensure_ascii=False)

print("Saved profile_comments.csv and profile_comments.json")

driver.quit()