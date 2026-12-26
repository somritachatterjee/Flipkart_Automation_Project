
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage


def test_flipkart_product_search(driver):
    home = HomePage(driver)
    home.open()
    home.search_product("iPhone")

    results = SearchResultsPage(driver)
    products = results.get_products()

    print("Products found:", len(products))

    assert len(products) > 0
