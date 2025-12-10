from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

import Traveloka_booking.constants as const

class Booking(webdriver.Chrome):    
    def __init__(self, teardown=False):
        self.teardown = teardown
        
        options = webdriver.ChromeOptions()
        service = Service("/usr/bin/chromedriver")
        super(Booking, self).__init__(service=service, options=options)

        self.implicitly_wait(5)
        # self.maximize_window()


    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.teardown:
            self.quit()

    def land_first_page(self):
        self.get(const.BASE_URL)
        time.sleep(10)