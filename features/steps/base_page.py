from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import logging
import time
import os


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.logger = logging.getLogger(__name__)

        # Selectores con alternativas
        self.LOGIN_FORM = [
            (By.ID, "loginForm"),
            (By.CSS_SELECTOR, "form[action*='login']"),
            (By.CSS_SELECTOR, "form")
        ]

        self.LOGIN_USER_EMAIL = [
            (By.ID, "loginUserOrEmail"),
            (By.NAME, "username"),
            (By.NAME, "email"),
            (By.CSS_SELECTOR, "input[type='text']"),
            (By.CSS_SELECTOR, "input[type='email']"),
            (By.CSS_SELECTOR, "input[placeholder*='usuario']"),
            (By.CSS_SELECTOR, "input[placeholder*='email']")
        ]

        self.LOGIN_PASSWORD = [
            (By.ID, "loginPassword"),
            (By.NAME, "password"),
            (By.CSS_SELECTOR, "input[type='password']"),
            (By.CSS_SELECTOR, "input[placeholder*='contraseña']")
        ]

        self.LOGIN_BUTTON = [
            (By.CSS_SELECTOR, "form#loginForm button[type='submit']"),
            (By.CSS_SELECTOR, "button[type='submit']"),
            (By.CSS_SELECTOR, "input[type='submit']"),
            (By.XPATH, "//button[contains(text(), 'Login')]"),
            (By.XPATH, "//button[contains(text(), 'Iniciar')]"),
            (By.XPATH, "//button[contains(text(), 'Ingresar')]")
        ]

        self.SIGNUP_FORM = [
            (By.ID, "signupForm"),
            (By.CSS_SELECTOR, "form[action*='register']"),
            (By.CSS_SELECTOR, "form[action*='signup']")
        ]

        self.SIGNUP_USERNAME = [
            (By.ID, "signupUsername"),
            (By.NAME, "username"),
            (By.CSS_SELECTOR, "input[placeholder*='usuario']")
        ]

        self.SIGNUP_EMAIL = [
            (By.ID, "signupEmail"),
            (By.NAME, "email"),
            (By.CSS_SELECTOR, "input[type='email']")
        ]

        self.SIGNUP_PASSWORD = [
            (By.ID, "signupPassword"),
            (By.NAME, "password"),
            (By.CSS_SELECTOR, "input[type='password']")
        ]

        self.SIGNUP_BUTTON = [
            (By.CSS_SELECTOR, "form#signupForm button[type='submit']"),
            (By.XPATH, "//button[contains(text(), 'Registrar')]"),
            (By.XPATH, "//button[contains(text(), 'Registro')]")
        ]

    # ========= MÉTODOS GENERALES USADOS POR LOS STEPS =========

    def find_element(self, locator, timeout=10):
        """
        Encuentra un solo elemento usando un locator (By, value).
        Es el que usan tus steps: context.base_page.find_element(...)
        """
        self.logger.info(f"Buscando elemento con: {locator}")
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            self.logger.info(f"✓ Elemento encontrado con: {locator}")
            return element
        except TimeoutException as e:
            self.logger.error(f"❌ No se pudo encontrar elemento {locator}: {e}")
            self.take_screenshot("find_element_error")
            raise

    def enter_text(self, locator, text, clear=True, timeout=10):
        """
        Escribe texto en un campo.
        Es el que llaman los steps de perfil:
        context.base_page.enter_text((By.ID, "profileName"), nombre)
        """
        element = self.find_element(locator, timeout)
        if clear:
            element.clear()
        element.send_keys(text)
        self.logger.info(f"Texto '{text}' ingresado en {locator}")

    def click(self, locator, timeout=10):
        """
        Hace clic en un elemento (por si lo necesitas en otros steps).
        """
        self.logger.info(f"Haciendo clic en: {locator}")
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            element.click()
            self.logger.info(f"✓ Clic en elemento: {locator}")
        except TimeoutException as e:
            self.logger.error(f"❌ No se pudo hacer clic en {locator}: {e}")
            self.take_screenshot("click_error")
            raise

    def get_text(self, locator, timeout=10):
        """
        Obtiene el texto de un elemento (útil para asserts).
        """
        element = self.find_element(locator, timeout)
        text = element.text
        self.logger.info(f"Texto obtenido de {locator}: '{text}'")
        return text

    # ========= MÉTODOS EXISTENTES (AJUSTADOS PARA REUSAR find_element) =========

    def find_element_with_retry(self, locators_list, timeout=10):
        """Busca elemento probando múltiples selectores"""
        for locator in locators_list:
            try:
                return self.find_element(locator, timeout)
            except TimeoutException:
                self.logger.warning(f"✗ Elemento no encontrado con: {locator}")
                continue

        # Si ninguno funciona, tomar screenshot y lanzar error
        self.take_screenshot("element_not_found")
        raise TimeoutException(
            f"No se pudo encontrar el elemento con ninguno de los selectores: {locators_list}"
        )

    def navigate_to(self, url):
        """Navegar a URL con verificación"""
        self.logger.info(f"Navegando a: {url}")
        try:
            self.driver.get(url)
            # Esperar a que la página cargue
            WebDriverWait(self.driver, 15).until(
                lambda driver: driver.execute_script("return document.readyState") == "complete"
            )
            self.logger.info(f"✓ Página cargada: {self.driver.current_url}")

            # Tomar screenshot para debugging
            self.take_screenshot("page_loaded")

        except Exception as e:
            self.logger.error(f"Error cargando página {url}: {e}")
            self.take_screenshot("page_load_error")
            raise

    def login(self, username, password):
        """Método de login mejorado"""
        self.logger.info(f"Intentando login con usuario: {username}")

        try:
            # Buscar y llenar campos
            user_field = self.find_element_with_retry(self.LOGIN_USER_EMAIL)
            user_field.clear()
            user_field.send_keys(username)

            pass_field = self.find_element_with_retry(self.LOGIN_PASSWORD)
            pass_field.clear()
            pass_field.send_keys(password)

            # Hacer click en botón
            login_btn = self.find_element_with_retry(self.LOGIN_BUTTON)
            login_btn.click()

            self.logger.info("Login attempt completed")

            # Esperar a que procese el login
            time.sleep(2)

        except Exception as e:
            self.logger.error(f"Error durante login: {e}")
            self.take_screenshot("login_error")
            raise

    def register(self, username, email, password):
        """Método de registro"""
        self.logger.info(f"Registrando usuario: {username}, email: {email}")

        try:
            # Buscar y llenar campos de registro
            username_field = self.find_element_with_retry(self.SIGNUP_USERNAME)
            username_field.clear()
            username_field.send_keys(username)

            email_field = self.find_element_with_retry(self.SIGNUP_EMAIL)
            email_field.clear()
            email_field.send_keys(email)

            pass_field = self.find_element_with_retry(self.SIGNUP_PASSWORD)
            pass_field.clear()
            pass_field.send_keys(password)

            # Hacer click en botón de registro
            register_btn = self.find_element_with_retry(self.SIGNUP_BUTTON)
            register_btn.click()

            self.logger.info("Registration attempt completed")

            # Esperar a que procese el registro
            time.sleep(2)

        except Exception as e:
            self.logger.error(f"Error durante registro: {e}")
            self.take_screenshot("registration_error")
            raise

    def take_screenshot(self, filename):
        """Tomar screenshot"""
        screenshots_dir = "reports/screenshots/"
        os.makedirs(screenshots_dir, exist_ok=True)
        timestamp = str(int(time.time()))
        filepath = os.path.join(screenshots_dir, f"{filename}_{timestamp}.png")
        self.driver.save_screenshot(filepath)
        self.logger.info(f"Screenshot guardado: {filepath}")
        return filepath

    def is_element_visible(self, locator, timeout=5):
        """Verificar si elemento es visible"""
        try:
            wait = WebDriverWait(self.driver, timeout)
            wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def get_current_url(self):
        """Obtener URL actual"""
        return self.driver.current_url
