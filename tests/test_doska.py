from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait
from locators import DoskaLocators
from helpers import HelpfullMethods
from data import TestData


class TestRegistrationUser():

    def test_registration_user(self, driver):
        # Нажать кнопку «Вход и регистрация»
        driver.find_element(*DoskaLocators.BTN_LOGIN_REG).click()
        # Нажать кнопку «Нет аккаунта»
        btn_without_account = WebDriverWait(driver, 2).until(ec.element_to_be_clickable(DoskaLocators.BTN_WITHOUT_ACCOUNT))
        btn_without_account.click()
        # Заполнить все поля формы регистрации и нажать кнопку «Создать аккаунт»
        WebDriverWait(driver, 2).until(ec.visibility_of_element_located(DoskaLocators.INPUT_ENTER_EMAIL))
        random_email = HelpfullMethods.generate_random_email()
        driver.find_element(*DoskaLocators.INPUT_ENTER_EMAIL).send_keys(random_email)
        driver.find_element(*DoskaLocators.INPUT_ENTER_PASS).send_keys(TestData.password)
        driver.find_element(*DoskaLocators.INPUT_REPEAT_PASS).send_keys(TestData.password)
        driver.find_element(*DoskaLocators.BTN_CREATE_ACCOUNT).click()
        # Проверить: произошёл переход на главную страницу, в правом верхнем углу 
        # около кнопки «Разместить объявление» отображается аватар пользователя и имя User.
        assert WebDriverWait(driver, 2).until(ec.visibility_of_element_located(DoskaLocators.ICN_AVATAR))
        assert driver.find_element(*DoskaLocators.TXT_USER_NAME)


class TestRegistrationErrors():

    def test_invalid_email(self, driver):
        # Нажать кнопку «Вход и регистрация»
        driver.find_element(*DoskaLocators.BTN_LOGIN_REG).click()
        # Нажать кнопку «Нет аккаунта»
        btn_without_account = WebDriverWait(driver, 2).until(ec.element_to_be_clickable(DoskaLocators.BTN_WITHOUT_ACCOUNT))
        btn_without_account.click()
        # Заполнить поле Email формы регистрации и нажать кнопку «Создать аккаунт»
        WebDriverWait(driver, 2).until(ec.visibility_of_element_located(DoskaLocators.INPUT_ENTER_EMAIL))
        invalid_email = HelpfullMethods.generate_random_invalid_email()
        driver.find_element(*DoskaLocators.INPUT_ENTER_EMAIL).send_keys(invalid_email)
        driver.find_element(*DoskaLocators.INPUT_ENTER_PASS).send_keys(TestData.password)
        driver.find_element(*DoskaLocators.INPUT_REPEAT_PASS).send_keys(TestData.password)
        driver.find_element(*DoskaLocators.BTN_CREATE_ACCOUNT).click()
        # Проверить: поля Email, «Пароль», «Повторите пароль» выделены красным, под полем Email отображается сообщение «Ошибка»
        WebDriverWait(driver, 2).until(ec.visibility_of_element_located(DoskaLocators.TXT_ERROR))
        assert driver.find_element(*DoskaLocators.TXT_ERROR)

    def test_existing_user(self, driver):
        # Нажать кнопку «Вход и регистрация»
        driver.find_element(*DoskaLocators.BTN_LOGIN_REG).click()
        # Нажать кнопку «Нет аккаунта»
        btn_without_account = WebDriverWait(driver, 2).until(ec.element_to_be_clickable(DoskaLocators.BTN_WITHOUT_ACCOUNT))
        btn_without_account.click()
        # Заполнить все поля формы регистрации данными уже существующего в системе пользователя и нажать кнопку «Создать аккаунт»
        WebDriverWait(driver, 2).until(ec.visibility_of_element_located(DoskaLocators.INPUT_ENTER_EMAIL))
        driver.find_element(*DoskaLocators.INPUT_ENTER_EMAIL).send_keys(TestData.email)
        driver.find_element(*DoskaLocators.INPUT_ENTER_PASS).send_keys(TestData.password)
        driver.find_element(*DoskaLocators.INPUT_REPEAT_PASS).send_keys(TestData.password)
        driver.find_element(*DoskaLocators.BTN_CREATE_ACCOUNT).click()
        # Проверить: поля Email, «Пароль», «Повторите пароль» выделены красным, под полем Email отображается сообщение «Ошибка»
        WebDriverWait(driver, 2).until(ec.visibility_of_element_located(DoskaLocators.TXT_ERROR))
        assert driver.find_element(*DoskaLocators.TXT_ERROR)


class TestLoginLogout():

    def test_login_user(self, driver):
        # Нажать кнопку «Вход и регистрация»
        driver.find_element(*DoskaLocators.BTN_LOGIN_REG).click()
        # Заполнить все поля формы авторизации и нажать кнопку «Войти»
        WebDriverWait(driver, 2).until(ec.visibility_of_element_located(DoskaLocators.INPUT_ENTER_EMAIL))
        driver.find_element(*DoskaLocators.INPUT_ENTER_EMAIL).send_keys(TestData.email)
        driver.find_element(*DoskaLocators.INPUT_ENTER_PASS).send_keys(TestData.password)
        driver.find_element(*DoskaLocators.BTN_ENTER).click()
        # Проверить: произошёл переход на главную страницу, в правом верхнем углу около кнопки «Разместить объявление»
        # отображается аватар пользователя и имя User.
        assert WebDriverWait(driver, 2).until(ec.visibility_of_element_located(DoskaLocators.ICN_AVATAR))
        assert driver.find_element(*DoskaLocators.TXT_USER_NAME)

    def test_logout_user(self, driver):
        # Авторизоваться под заранее созданным пользователем
        driver.find_element(*DoskaLocators.BTN_LOGIN_REG).click()
        WebDriverWait(driver, 2).until(ec.visibility_of_element_located(DoskaLocators.INPUT_ENTER_EMAIL))
        driver.find_element(*DoskaLocators.INPUT_ENTER_EMAIL).send_keys(TestData.email)
        driver.find_element(*DoskaLocators.INPUT_ENTER_PASS).send_keys(TestData.password)
        driver.find_element(*DoskaLocators.BTN_ENTER).click()
        # Нажать кнопку «Выйти»
        logout_btn = WebDriverWait(driver, 2).until(ec.visibility_of_element_located(DoskaLocators.TXT_LOGOUT))
        logout_btn.click()
        # Проверить: аватар пользователя и имя User больше не отображается в правом верхнем углу около кнопки «Разместить объявление»,
        # там теперь отображается кнопка «Вход и регистрация»
        WebDriverWait(driver, 1).until_not(ec.visibility_of_element_located(DoskaLocators.ICN_AVATAR))
        assert driver.find_element(*DoskaLocators.BTN_LOGIN_REG)


class TestCreateAd():

    def test_create_ad_without_login(self, driver):
        # Нажать кнопку «Разместить объявление»
        driver.find_element(*DoskaLocators.TXT_PLACE_AD).click()
        WebDriverWait(driver, 1).until(ec.visibility_of_element_located(DoskaLocators.POPUP_MODAL))
        # Проверить: отображается модальное окно с заголовком «Чтобы разместить объявление, авторизуйтесь»
        assert driver.find_element(*DoskaLocators.TXT_TITLE).text == TestData.txt_create_ad_err

    def test_create_ad_with_login(self, driver):
        # Авторизоваться под заранее созданным пользователем
        driver.find_element(*DoskaLocators.BTN_LOGIN_REG).click()
        WebDriverWait(driver, 2).until(ec.visibility_of_element_located(DoskaLocators.INPUT_ENTER_EMAIL))
        driver.find_element(*DoskaLocators.INPUT_ENTER_EMAIL).send_keys(TestData.email)
        driver.find_element(*DoskaLocators.INPUT_ENTER_PASS).send_keys(TestData.password)
        driver.find_element(*DoskaLocators.BTN_ENTER).click()
        WebDriverWait(driver, 2).until(ec.visibility_of_element_located(DoskaLocators.ICN_AVATAR))
        # Заполнить все поля формы: «Название», «Описание товара», «Стоимость» — стоимость должна быть указана в числовом формате
        driver.find_element(*DoskaLocators.TXT_PLACE_AD).click()
        btn_submit = driver.find_element(*DoskaLocators.BTN_SUBMIT)
        driver.execute_script("arguments[0].scrollIntoView();", btn_submit)
        driver.find_element(*DoskaLocators.INPUT_TITLE).send_keys(TestData.title_ad)
        driver.find_element(*DoskaLocators.INPUT_DESCRIPTION).send_keys(TestData.description)
        driver.find_element(*DoskaLocators.INPUT_COST).send_keys(TestData.cost)
        # Выбрать из Dropdown «Категорию» и «Город»
        all_dropdown = driver.find_elements(*DoskaLocators.BTN_DROPDOWN)
        WebDriverWait(driver, 2).until(ec.element_to_be_clickable(all_dropdown[0])).click()
        driver.find_element(*DoskaLocators.TXT_TECHNOLOGY).click()
        WebDriverWait(driver, 2).until(ec.element_to_be_clickable(all_dropdown[1])).click()
        driver.find_element(*DoskaLocators.TXT_SPB).click()
        # Выбрать RabioButton «Состояние товара»
        driver.find_element(*DoskaLocators.RBN_REGULAR).click()
        # Нажать кнопку «Опубликовать»
        btn_submit.click()
        # Перейти в профиль пользователя
        driver.execute_script("window.scrollTo(0, 0);")
        WebDriverWait(driver, 10).until(ec.visibility_of_element_located(DoskaLocators.BTN_ARROW_LEFT))
        driver.find_element(*DoskaLocators.ICN_AVATAR).click()
        WebDriverWait(driver, 10).until(ec.visibility_of_element_located(DoskaLocators.BTN_ARROW_LEFT))
        arrow_left = driver.find_element(*DoskaLocators.BTN_ARROW_LEFT)
        driver.execute_script("arguments[0].scrollIntoView();", arrow_left)
        # Проверить: в блоке «Мои объявления» отображается созданное объявление
        assert driver.find_element(*DoskaLocators.TXT_TITLE_AD).text == TestData.title_ad
