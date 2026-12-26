
from selenium.webdriver.support.ui import WebDriverWait


def test_flipkart_homepage(driver):
    driver.get("https://www.flipkart.com/")

    WebDriverWait(driver, 20).until(
        lambda d: d.execute_script("return document.readyState") == "complete"
    )

    print("Page Title:", driver.title)
    print("Current URL:", driver.current_url)

    assert "flipkart.com" in driver.current_url.lower()

