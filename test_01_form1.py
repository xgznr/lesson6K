from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_zip_code_validation():

    driver = webdriver.Edge()

    driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/data-types.html")

    driver.find_element(By.NAME, "first-name").send_keys("Иван")
    driver.find_element(By.NAME, "last-name").send_keys("Петров")
    driver.find_element(By.NAME, "address").send_keys("Ленина, 55-3")
    driver.find_element(By.NAME, "e-mail").send_keys("test@skypro.com")
    driver.find_element(By.NAME, "phone").send_keys("+7985899998787")
    driver.find_element(By.NAME, "zip-code").clear()  # Оставляем пустым
    driver.find_element(By.NAME, "city").send_keys("Москва")
    driver.find_element(By.NAME, "country").send_keys("Россия")
    driver.find_element(By.NAME, "job-position").send_keys("QA")
    driver.find_element(By.NAME, "company").send_keys("SkyPro")

    button = driver.find_element(By.CSS_SELECTOR, "button[type=submit]")
    button.click()

    wait = WebDriverWait(driver, 10)
    zip_field = wait.until(EC.presence_of_element_located((By.ID, "zip-code")))

    zip_field = driver.find_element(By.ID, "zip-code")
    print(f"Класс поля Zip-code: {zip_field.get_attribute('class')}")
    assert "alert-danger" in driver.find_element(
        By.ID, "zip-code").get_attribute("class")

    assert "alert-success" in driver.find_element(
        By.ID, "first-name").get_attribute("class")

    driver.quit()
