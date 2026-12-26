
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait


class HomePage:

    SEARCH_BOX = (By.NAME, "q")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open(self):
        self.driver.get("https://www.flipkart.com/")

    def search_product(self, product):
        search_box = self.wait.until(
            lambda d: d.find_element(*self.SEARCH_BOX)
        )
        search_box.send_keys(product)
        search_box.send_keys(Keys.ENTER)

