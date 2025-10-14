from selenium.webdriver.common.by import By


class DoskaLocators:

    BTN_LOGIN_REG = By.XPATH, '//*[text()="Вход и регистрация"]'
    BTN_WITHOUT_ACCOUNT = By.XPATH, '//*[text()="Нет аккаунта"]'
    INPUT_ENTER_EMAIL = By.XPATH, '//*[@placeholder="Введите Email"]'
    INPUT_ENTER_PASS = By.XPATH, '//*[@placeholder="Пароль"]'
    INPUT_REPEAT_PASS = By.XPATH, '//*[@placeholder="Повторите пароль"]'
    BTN_CREATE_ACCOUNT = By.XPATH, '//*[text()="Создать аккаунт"]'
    ICN_AVATAR = By.XPATH, '//div[@class="flexRow"]/button'
    TXT_USER_NAME = By.XPATH, '//*[@class="profileText name" and text()="User."]'
    TXT_INVALID_EMAIL = By.XPATH, '//*[text()="Пароли не совпадают"]'
    TXT_ERROR = By.XPATH, '//*[text()="Ошибка"]'
    BTN_ENTER = By.XPATH, '//*[text()="Войти" and @type="submit"]'
    TXT_LOGOUT = By.XPATH, '//*[text()="Выйти"]'
    TXT_PLACE_AD = By.XPATH, '//*[text()="Разместить объявление"]'
    POPUP_MODAL = By.XPATH, '*//form[contains(@class,"popUp_shell")]'
    TXT_TITLE = By.XPATH, '//*/h1'
    INPUT_TITLE = By.XPATH, '//*[@placeholder="Название"]'
    BTN_DROPDOWN = By.XPATH, '*//button[contains(@class,"dropDownMenu_arrowDown")]'
    TXT_TECHNOLOGY = By.XPATH, '//*[text()="Технологии"]'
    TXT_SPB = By.XPATH, '//*[text()="Санкт-Петербург"]'
    INPUT_DESCRIPTION = By.XPATH, '//*[@placeholder="Описание товара"]'
    INPUT_COST = By.XPATH, '//*[@placeholder="Стоимость"]'
    BTN_SUBMIT = By.XPATH, '//*[@type="submit"]'
    RBN_REGULAR = By.XPATH, '*//div[contains(@class,"radioUnput_inputRegular")]'
    TXT_TITLE_AD = By.XPATH, '*//div[@class="about"]/h2'
    BTN_ARROW_LEFT = By.XPATH, '//*[@class="arrowButton arrowButton--left undefined"]'






    
