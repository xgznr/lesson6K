from selenium import webdriver
from selenium.webdriver.common.by import By


def test_saucedemo_order_total():
    driver = webdriver.Firefox()
    driver.get("https://www.saucedemo.com/")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.ID, "add-to-cart-sauce-labs-bolt-t-shirt").click()
    driver.find_element(By.ID, "add-to-cart-sauce-labs-onesie").click()

    driver.find_element(
        By.CSS_SELECTOR, "a[class='shopping_cart_link']"
    ).click()
    driver.find_element(By.ID, "checkout").click()

    driver.find_element(By.ID, "first-name").send_keys("Evgen")
    driver.find_element(By.ID, "last-name").send_keys("Romanov")
    driver.find_element(
        By.ID, "postal-code").send_keys("800456")

    driver.find_element(By.ID, "continue").click()

    final_text = driver.find_element(
        By.CSS_SELECTOR, "div[class='summary_total_label']"
    ).text
    total_value = final_text
    print(final_text)

    assert "$58.29" in total_value, f"Ожидали $58.29, получили {total_value}"

    driver.quit()
