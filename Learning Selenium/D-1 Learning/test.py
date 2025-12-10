from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# options = Options()
# options.binary_location = "/usr/bin/chromium"
# options.add_argument("--no-sandbox")
# options.add_argument("--disable-dev-shm-usage")

# service = Service("/usr/bin/chromedriver")

# driver = webdriver.Chrome(service=service, options=options)

# driver.get("https://google.com")

# input_element = driver.find_element(By.CLASS_NAME, "gLFyf")
# input_element.send_keys("Duck!"+Keys.ENTER)


# time.sleep(10)

# driver.quit()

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

driver.get("https://duckduckgo.com/")

search_box = driver.find_element(By.ID, "searchbox_input")
search_box.send_keys("Duck!"+Keys.ENTER)

time.sleep(5)
driver.quit()