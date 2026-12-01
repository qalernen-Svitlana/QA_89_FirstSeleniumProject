import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

URL = "https://telranedu.pages.dev/login"


@pytest.fixture # уходим от дублирования кода фикстура: создаем не функцию, а заготовку - декоратор
def driver_browser():
    driver = webdriver.Chrome()
    driver.get(URL)

    yield driver # передача ресурса в функцию: что сделать до функции (до yield) и что сделать после ее отработки (после yield)

    driver.quit()

def test_login_page(driver_browser): # сокращаем код с первого файла на повторяющиеся действия в фикстуре
    element = driver_browser.find_element(By.NAME, 'email')
    assert element.is_displayed()

