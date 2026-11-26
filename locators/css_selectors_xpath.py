from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    # open site на страничке логин
    driver.get("https://telranedu.pages.dev/login") # открывает браузер каждый раз новую страницу
    # input("Press Enter to close the browser...") # необязательно, просто для проверки
    # links = driver.find_element(By.TAG_NAME, "a") # найди элемент по его названию
    # driver.get("https://icarro-v1.netlify.app/login")

    # by tag name поиск элементов по тегу
    div = driver.find_element(By.TAG_NAME, "div")
    div_1 = driver.find_element(By.CSS_SELECTOR, "div")
    div_2 = driver.find_element(By.XPATH, "//div")
    div_3 = driver.find_elements(By.XPATH, "//div")

    h1 = driver.find_element(By.TAG_NAME, "h1")
    h1_1 = driver.find_element(By.CSS_SELECTOR, "h1")
    h1_2 = driver.find_element(By.XPATH,"//h1")

    input_box = driver.find_element(By.TAG_NAME, "input")
    input_1 = driver.find_element(By.CSS_SELECTOR, "input")
    input_2 = driver.find_element(By.XPATH, "//input")


    a_list = driver.find_elements(By.TAG_NAME, "a") # собирает все элементы
    a_1 = driver.find_elements(By.CSS_SELECTOR, "a")
    a_2 = driver.find_elements(By.XPATH, "//a")


    print(len(a_list)) # 3

    # by class ".element" для Selenium
    container = driver.find_element(By.CLASS_NAME, "container") # .container > .product для динамических ID
    container1 = driver.find_element(By.CSS_SELECTOR, ".container")
    container_2 = driver.find_element(By.XPATH, "//div[@class='container']")

    navbar = driver.find_element(By.CLASS_NAME, "navbar-component_nav__1X_4m")
    navbar_1 = driver.find_element(By.CSS_SELECTOR, ".navbar-component_nav__1X_4m")
    navbar_2 = driver.find_element(By.XPATH, "//*[@class='navbar-component_nav__1X_4m']")

    form = driver.find_element(By.CLASS_NAME, "login_login__3EHKB")
    form_1 = driver.find_element(By.CSS_SELECTOR, ".login_login__3EHKB")
    form_2 = driver.find_element(By.XPATH,"//*[@class='login_login__3EHKB']")

    # by id "#element" для Selenium
    root = driver.find_element(By.ID, "root")
    root_1 = driver.find_element(By.CSS_SELECTOR, "#root")
    root_4 = driver.find_element(By.XPATH, "//*[@id='root']")

    # by id list - s на конце метода
    root_2 = driver.find_elements(By.ID, "root")
    root_3 = driver.find_elements(By.CSS_SELECTOR, "#root")

    # by attribute - все, что не определено как класс или айди [placeholder='Email]
    name_input = driver.find_element(By.CSS_SELECTOR, "[placeholder='Email']")
    name_input_4 = driver.find_element(By.XPATH, "//*[@placeholder='Email']")

    # по тегу* и атрибуту
    home = driver.find_element(By.CSS_SELECTOR, "[href='/home']")
    home_1 = driver.find_element(By.XPATH, "//*[@href='/home']")

    name_input_2 = driver.find_element(By.CSS_SELECTOR, "input[name='email']")
    name_input_3 = driver.find_element(By.XPATH, "//input[@name='email']")

    # by Name
    name_input_1 = driver.find_element(By.NAME, "email")
    name_input_5 = driver.find_element(By.XPATH,"//*[text()='Registration']")
    name_input_6 = driver.find_element(By.XPATH, "//*[contains(text(),'Registration')]")

    # by text only xPath
    login_button = driver.find_element(By.XPATH,"//*[text()='Login']")

    # parrent
    div_4 = driver.find_element(By.XPATH, "//h1/..")
    div_5 = driver.find_element(By.XPATH, "//h1/parent::div")
    div_6 = driver.find_element(By.XPATH, "//h1/parent::*")
    div_7 = driver.find_element(By.XPATH, "//h1/ancestor-or-self::*")  # нумерация

    # ancestors = driver.find_elements(By.XPATH, "//h1/ancestor::*")
    # for ancestor in ancestors:
    #     print(ancestor.tag_name)
    # html
    # body
    # div
    # div

    ancestors = driver.find_elements(By.XPATH, "//h1/ancestor::*")
    for ancestor in ancestors:
        print(ancestor.text)
    # PHONEBOOK
    # HOME
    # ABOUT
    # LOGIN
    #
    # Login
    # Registration
    # PHONEBOOK
    # HOME
    # ABOUT
    # LOGIN
    # ...

    # ancestor предки на всех вышестоящих уровнях
    div_9 = driver.find_element(By.XPATH, "//h1/ancestor::*") # всех покажет
    div_10 = driver.find_element(By.XPATH, "//h1/ancestor::body")
    div_8 = driver.find_element(By.XPATH, "//h1/ancestor::div[@id='root']")

    # для driver.get("https://icarro-v1.netlify.app/login")
    # start -> ^
    # starts = driver.find_elements(By.CSS_SELECTOR, ".[class^='login']") # найди элемент по началу имени атрибута
    # end -> $
    # end = driver.find_element(By.CSS_SELECTOR, "[class$='auth-page']") # найди элемент по концу имени атрибута
    # contains -> *
    # contains = driver.find_element(By.CSS_SELECTOR, "[class*='container']") # найди элемент по содержит в имени атрибута
finally:
    driver.quit() # закрывает браузер



# driver.close()

# //*[@id='root' and @class='container'] найди это и это
# //*[@id='root' or @class='container'] найди это или это
# div>div>form>input - CSS от родителя вниз, пробел - любого уровня
# //div/div/form/input - XPATH от родителя вниз
# //h1/.. - XPATH от ребенка вверх
# //h1/../h1/.. - XPATH от ребенка вверх на два уровня
# //h1/parrent::div -  XPATH от ребенка вверх на один уровень
# //h1/parrent::div/parrent::div -  XPATH от ребенка вверх на два уровня
# //h1/parent::* -  XPATH от ребенка вверх
# //h1/ancestor::div[@id='root'] - предки на всех вышестоящих уровнях
# //h1/following-sibling::* на том же уровне все соседи сверху вниз
# //a[@href='/login']/preceding-sibling::* на том же уровне все соседи снизу вверх
# //a[@href='/login']/preceding-sibling::a[2] на том же уровне все соседи снизу вверх - второй по счету