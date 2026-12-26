
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


class SearchResultsPage:

    PRODUCT_CARDS = (By.CSS_SELECTOR, "div[data-id]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def get_products(self):
        return self.wait.until(
            lambda d: d.find_elements(*self.PRODUCT_CARDS)
            if d.find_elements(*self.PRODUCT_CARDS)
            else False
        )
