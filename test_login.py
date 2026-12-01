from selenium import webdriver
from selenium.webdriver.common.by import By

URL = "https://telranedu.pages.dev/login"

def test_login_page(): # проверяем, что поле ввода отражается на странице
    # options = webdriver.ChromeOptions() # чтобы не открывал страницу
    # options.add_argument("--headless")
    # driver = webdriver.Chrome(options=options)
    driver = webdriver.Chrome()
    try:
        driver.get(URL)
        element = driver.find_element(By.NAME,'email')
        assert element.is_displayed()

    finally:
        driver.quit()

def test_login_button_is_displayed():
    driver = webdriver.Chrome()

    try:
        driver.get(URL)

        button_login = driver.find_element(By.XPATH,"//button[text()='Login']")
        assert button_login.is_displayed()

    finally:driver.quit()
# проверяем отображение
def test_registration_button_is_displayed(): # проверяем отображение
    driver = webdriver.Chrome()

    try:
        driver.get(URL)
        button_reg = driver.find_element(By.XPATH,"//button[text()='Registration']")
        assert button_reg.is_displayed()

    finally:driver.quit()

def test_login_button_is_enabled(): # проверяем кликабельность
    driver = webdriver.Chrome()

    try:
        driver.get(URL)

        button_login = driver.find_element(By.XPATH,"//button[text()='Login']")
        assert button_login.is_enabled()

    finally:driver.quit()

# уходим от дублирования кода фикстура: открытие





