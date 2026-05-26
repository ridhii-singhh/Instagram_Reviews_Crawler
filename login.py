import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def login(driver, username, password):
    
    driver.get("https://www.instagram.com/accounts/login/")
    wait = WebDriverWait(driver, 30)

# accept cookies if present
    try:
        cookie = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Allow')]"))
        )
        cookie.click()
    except:
        pass

# wait for username field (changed from username -> email)
    username_input = wait.until(
        EC.presence_of_element_located((By.NAME, "email"))
    )

# wait for password field (changed from password -> pass)
    password_input = wait.until(
        EC.presence_of_element_located((By.NAME, "pass"))
    )

    username_input.send_keys(username)
    password_input.send_keys(password)

# login button using visible text
    login_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//span[text()='Log in']"))
    )   

    login_button.click()

    time.sleep(10)

    # handle "Save login info"
    try:
        not_now = driver.find_element(By.XPATH, "//button[contains(text(),'Not Now')]")
        not_now.click()
    except:
        pass
