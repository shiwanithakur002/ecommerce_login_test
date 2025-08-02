def test_login(driver):
    driver.get("https://automationexercise.com/login")
    driver.find_element("name", "email").send_keys("test@example.com")
    driver.find_element("name", "password").send_keys("test123")
    driver.find_element("xpath", "//button[contains(text(), 'Login')]").click()
    assert "account" in driver.current_url.lower()
