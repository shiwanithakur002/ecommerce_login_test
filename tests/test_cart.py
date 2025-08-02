def test_add_to_cart(driver):
    driver.get("https://automationexercise.com/products")
    driver.execute_script("window.scrollBy(0, 600);")
    driver.find_element("xpath", "(//a[contains(text(),'Add to cart')])[1]").click()
    driver.find_element("xpath", "//u[contains(text(),'View Cart')]").click()
    assert "Shopping Cart" in driver.page_source
