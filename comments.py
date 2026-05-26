import time
from selenium.webdriver.common.by import By

def load_all_comments(driver):

    while True:

        try:
            btn = driver.find_element(By.XPATH,"//span[contains(text(),'Load more comments')]")
            driver.execute_script("arguments[0].click();",btn)
            time.sleep(2)

        except:
            break


def get_comments(driver, post_url):

    driver.get(post_url)
    time.sleep(5)

    load_all_comments(driver)

    comments=[]

    blocks = driver.find_elements(By.XPATH,"//ul//li")

    for block in blocks:

        try:

            username = block.find_element(By.XPATH,".//h3").text
            comment = block.find_element(By.XPATH,".//span").text
            date = block.find_element(By.TAG_NAME,"time").get_attribute("datetime")

            comments.append({
                "username":username,
                "comment":comment,
                "date":date
            })

        except:
            pass

    return comments