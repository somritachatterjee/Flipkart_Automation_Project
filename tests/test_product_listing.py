
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


def test_product_listing(driver):
    driver.get("https://www.flipkart.com/search?q=iphone")

    wait = WebDriverWait(driver, 20)

    products = wait.until(
        lambda d: d.find_elements(
            By.CSS_SELECTOR,
            "div[data-id]"
        )
    )

    print("Products found:", len(products))

    assert len(products) > 0

