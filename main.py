from selenium import webdriver
import requests
from selenium.webdriver.common.by import By
import time
import pickle
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from dotenv import load_dotenv
import os

load_dotenv()

options = Options()
options.add_argument("--user-data-dir=/path/to/chrome-profile")
user = os.getenv("user")
passw = os.getenv("passw")
course_id = os.getenv("course_id")
section_id = os.getenv("section_id")

if not all((user, passw, course_id, section_id)):
    raise RuntimeError("Missing user, passw, course_id, or section_id in .env")


URL = "https://buzzport.gatech.edu/my"
# driver = webdriver.Chrome()
driver = webdriver.Chrome(options=options)

driver.get(URL)

wait = WebDriverWait(driver, 20)


driver.find_element(By.ID, "username").send_keys(user)
driver.find_element(By.ID, "password").send_keys(passw)
driver.find_element(By.NAME, "submitbutton").click()

# time.sleep(10)
WebDriverWait(driver, 20).until(
    EC.element_to_be_clickable((By.CLASS_NAME, "button"))
).click()

# print("Approve the Duo push on your phone...")
# time.sleep(5)  # wait 5 seconds for page to load
# driver.find_element(By.CLASS_NAME, "button").click()

time.sleep(2)
new_url = "https://registration.banner.gatech.edu/StudentRegistrationSsb/ssb/registration/registerPostSignIn?mode=registration"
driver.get(new_url)

wait.until(
    EC.element_to_be_clickable((By.ID, "select2-chosen-1"))
).click()

search_box = wait.until(
    EC.presence_of_element_located((By.CLASS_NAME, "select2-input"))
)

search_box.send_keys("Fall 2026")

wait.until(
    EC.element_to_be_clickable((By.ID, "202602"))
).click()
driver.find_element(By.ID, "term-go").click()

course_input = wait.until(
    EC.visibility_of_element_located((By.ID, "txt_courseNumber"))
)

course_input.send_keys(course_id)
search_button = wait.until(
    EC.element_to_be_clickable((By.ID, "search-go"))
)

# Click the button
search_button.click()
time.sleep(3)
row = driver.find_element(
    By.CSS_SELECTOR, f"tr.odd[data-id='{section_id}']"
)

try:
    # Check if it has a div with class 'status-full'
    status_div = row.find_element(By.CLASS_NAME, "status-full")
    print(f"Row {row.get_attribute('data-id')} contains status-full: {status_div.text}")
except:
    print(f"Row {row.get_attribute('data-id')} does NOT contain status-full")

time.sleep(25)


