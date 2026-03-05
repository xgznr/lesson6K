from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_slow_calculator():
    driver = webdriver.Chrome()
    driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"
        )

    locator_delay = driver.find_element(By.CSS_SELECTOR, "#delay")
    locator_delay.clear()
    locator_delay.send_keys("45")

    driver.find_element(By.XPATH, "//span[contains(text(), '7')]").click()
    driver.find_element(By.XPATH, "//span[contains(text(), '+')]").click()
    driver.find_element(By.XPATH, "//span[contains(text(), '8')]").click()
    driver.find_element(By.XPATH, "//span[contains(text(), '=')]").click()

    wait = WebDriverWait(driver, 50)
    wait.until(
        EC.text_to_be_present_in_element((By.CSS_SELECTOR, ".screen"), "15")
    )

    final_text = driver.find_element(By.CSS_SELECTOR, ".screen").text
    assert final_text == "15", f"Ожидали 15, но получили {final_text}"

    print("Тест пройден: результат 15 появился!")

    driver.quit()
