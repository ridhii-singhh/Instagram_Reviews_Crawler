import time
from selenium.webdriver.common.by import By

def get_profile_info(driver, profile_url):

    driver.get(profile_url)
    time.sleep(5)

    username = driver.find_element(By.XPATH, "//h2//span").text
    name = driver.find_element(By.XPATH, "//span[@dir='auto']").text

    stats = driver.find_elements(By.XPATH, "//header//ul/li")

    posts = stats[0].text
    followers = stats[1].text
    following = stats[2].text

    return {
        "username": username,
        "name": name,
        "posts": posts,
        "followers": followers,
        "following": following
    }