from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

options = Options()
options.binary_location = "/usr/bin/chromium"

options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--disable-features=VizDisplayCompositor")
options.add_argument("--disable-features=NetworkService")
options.add_argument("--disable-features=NetworkServiceInProcess")
options.add_argument("--dns-prefetch-disable")
options.add_argument("--remote-debugging-port=9222")

service = Service("/usr/bin/chromedriver")

driver = webdriver.Chrome(service=service, options=options)


# driver=webdriver.Chrome()
driver.get("https://universitaspertamina.ac.id")

# Wait 1
# driver.implicitly_wait(3)

# XPATH
# my_element=driver.find_element(By.XPATH, "//button[contains(@class, 'closed-modal')]")
# my_element.send_keys(Keys.ENTER)

# CSS Selector
# my_element=driver.find_element(By.CSS_SELECTOR, "button.closed-modal")
# my_element.click()

# Class Name
# try:
#     my_element=driver.find_element(By.CLASS_NAME,'closed-modal')
#     my_element.click()
# except:
#     print('No element with this class name. Skipping...')

# Wait 2
# wait=WebDriverWait(driver,3)
# my_element=wait.until(
#     EC.element_to_be_clickable((By.CSS_SELECTOR, "button.closed-modal"))
# )
# my_element.click()

time.sleep(10)
driver.quit()