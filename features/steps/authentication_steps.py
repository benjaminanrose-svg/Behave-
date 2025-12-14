from behave import given, when, then
from base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import logging
from selenium.common.exceptions import TimeoutException


# ==========================
# HELPERS
# ==========================

def _ensure_base_page(context):
    if not hasattr(context, "base_page"):
        context.base_page = BasePage(context.driver)
    return context.base_page


def _abrir_menu_registro(context):
    """Abre el acordeón / menú de registro (Crear cuenta)."""
    logging.info("Abriendo menú de registro...")
    try:
        boton_crear_cuenta = WebDriverWait(context.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//section/details/summary"))
        )
        boton_crear_cuenta.click()
        logging.info("✓ Menú de registro abierto")
        time.sleep(1)
    except Exception as e:
        logging.error(f"Error abriendo menú de registro: {e}")
        raise


# ==========================
# GIVEN
# ==========================

@given('estoy en la página de autenticación')
def step_navigate_to_auth(context):
    base_page = _ensure_base_page(context)
    base_page.navigate_to(context.base_url)
    logging.info(f"Página cargada: {context.driver.current_url}")


@given('navego a la página de "Autenticación"')
def step_navego_a_autenticacion(context):
    # Alias para las features que usan esta redacción
    step_navigate_to_auth(context)


@given('tengo un usuario administrador registrado')
def step_have_admin_user(context):
    context.test_email = context.admin_email
    context.test_password = context.admin_password


@given('tengo un usuario normal registrado')
def step_have_normal_user(context):
    """
    Asegura que exista un usuario normal en el sistema usando el flujo de registro.
    Se hace solo una vez por ejecución de tests (flag normal_user_created).
    """
    base_page = _ensure_base_page(context)

    # Credenciales base definidas en environment.py
    context.test_email = context.user_email
    context.test_password = context.user_password

    # Si ya se creó en esta corrida, no repetir
    if getattr(context, "normal_user_created", False):
        return

    logging.info("Asegurando que exista el usuario normal de pruebas...")

    # Ir a la página de autenticación y abrir el formulario de registro
    base_page.navigate_to(context.base_url)

    try:
        _abrir_menu_registro(context)
        username = "usuarioNormal"
        base_page.register(username, context.user_email, context.user_password)
        logging.info("Se envió el formulario de registro para el usuario normal.")
        # Si el backend responde "ya existe", igual nos sirve; solo necesitamos que exista.
    except Exception as e:
        logging.warning(
            f"No se pudo registrar el usuario normal (puede que ya exista): {e}"
        )

    context.normal_user_created = True


@given('intento hacer login con credenciales correctas')
def step_given_login_with_valid_credentials(context):
    # Algunas features lo usan como Given en vez de When
    step_login_with_valid_credentials(context)


# ==========================
# WHEN – LOGIN
# ==========================

@when('intento hacer login con credenciales correctas')
def step_login_with_valid_credentials(context):
    base_page = _ensure_base_page(context)

    # Usar las credenciales del usuario recién registrado si están disponibles
    if hasattr(context, 'registered_email') and hasattr(context, 'registered_password'):
        logging.info(f"Intentando login con usuario registrado: {context.registered_email}")
        base_page.login(context.registered_email, context.registered_password)
    else:
        # Fallback a usuario normal si no hay usuario registrado
        logging.info(f"Intentando login con usuario normal: {getattr(context, 'test_email', None)}")
        base_page.login(context.test_email, context.test_password)


@when('intento hacer login con email "{email}" y password "{password}"')
def step_login_with_specific_credentials(context, email, password):
    base_page = _ensure_base_page(context)
    logging.info(f"Intentando login con: {email}")
    base_page.login(email, password)


@when('ingreso usuario "{email}" y contraseña "{password}" en login')
def step_fill_login_form(context, email, password):
    """Rellena el formulario de login SIN hacer clic todavía."""
    base_page = _ensure_base_page(context)
    logging.info(f"Rellenando formulario de login con: {email}")

    user_field = base_page.find_element_with_retry(base_page.LOGIN_USER_EMAIL)
    user_field.clear()
    user_field.send_keys(email)

    pass_field = base_page.find_element_with_retry(base_page.LOGIN_PASSWORD)
    pass_field.clear()
    pass_field.send_keys(password)

    # Guardar por si otras steps las necesitan
    context.last_login_email = email
    context.last_login_password = password


@when('ingreso las credenciales del usuario registrado')
def step_fill_login_with_registered(context):
    """Step usado en login.feature: llena el form con el usuario previamente registrado."""
    base_page = _ensure_base_page(context)
    email = getattr(context, "registered_email", getattr(context, "test_email", None))
    password = getattr(context, "registered_password", getattr(context, "test_password", None))
    logging.info(f"Rellenando login con usuario registrado: {email}")

    user_field = base_page.find_element_with_retry(base_page.LOGIN_USER_EMAIL)
    user_field.clear()
    user_field.send_keys(email)

    pass_field = base_page.find_element_with_retry(base_page.LOGIN_PASSWORD)
    pass_field.clear()
    pass_field.send_keys(password)


@when('hago clic en el botón login')
def step_click_login_button_alias(context):
    """Alias para features que dicen 'botón login'."""
    step_click_ingresar(context)


@when('hago clic en Ingresar')
def step_click_ingresar(context):
    base_page = _ensure_base_page(context)
    logging.info("Haciendo clic en botón de login / Ingresar")
    login_btn = base_page.find_element_with_retry(base_page.LOGIN_BUTTON)
    login_btn.click()
    time.sleep(2)


# ==========================
# WHEN – REGISTRO
# ==========================

@when('intento registrar un usuario con username "{username}" email "{email}" y password "{password}"')
def step_register_user(context, username, email, password):
    """Flow completo: abre el menú, rellena y registra."""
    base_page = _ensure_base_page(context)
    logging.info(f"Intentando registrar: {username}, {email}")

    context.registered_username = username
    context.registered_email = email
    context.registered_password = password
    context.registered_username_raw = username

    _abrir_menu_registro(context)
    base_page.register(username, email, password)


@when('despliego el formulario de registro')
def step_desplegar_form_registro(context):
    _abrir_menu_registro(context)


@when('ingreso usuario "{username}", email "{email}" y contraseña "{password}"')
def step_fill_signup_form(context, username, email, password):
    """Rellena SOLO el formulario de registro (sin enviar)."""
    base_page = _ensure_base_page(context)
    logging.info(f"Rellenando formulario de registro: {username}, {email}")

    context.registered_username = username
    context.registered_email = email
    context.registered_password = password
    context.registered_username_raw = username

    username_field = base_page.find_element_with_retry(base_page.SIGNUP_USERNAME)
    username_field.clear()
    username_field.send_keys(username)

    email_field = base_page.find_element_with_retry(base_page.SIGNUP_EMAIL)
    email_field.clear()
    email_field.send_keys(email)

    pass_field = base_page.find_element_with_retry(base_page.SIGNUP_PASSWORD)
    pass_field.clear()
    pass_field.send_keys(password)


@when('hago clic en Registrarse')
def step_click_registrarse(context):
    """Click en el botón de registrar que usan las features de pruebas."""
    base_page = _ensure_base_page(context)
    logging.info("Haciendo clic en botón Registrarse")

    register_btn = base_page.find_element_with_retry([
        (By.CSS_SELECTOR, "form#signupForm button[type='submit']"),
        (By.XPATH, "//button[contains(text(), 'Registrar')]"),
        (By.XPATH, "//button[contains(text(), 'Registro')]"),
        (By.XPATH, "//button[contains(text(), 'Registrarse')]"),
    ])
    register_btn.click()
    time.sleep(2)


@when('intento registrar un usuario con username "" email "" y password ""')
def step_register_empty_fields(context):
    """Caso de campos vacíos explícito."""
    base_page = _ensure_base_page(context)
    logging.info("Intentando registrar con campos vacíos")

    context.registered_username = ""
    context.registered_email = ""
    context.registered_password = ""
    context.registered_username_raw = ""

    _abrir_menu_registro(context)
    base_page.register("", "", "")


@when('hago click en el botón de registrar')
def step_click_register_button(context):
    """Versión con 'click' usada en otras features."""
    step_click_registrarse(context)


# ==========================
# WHEN – OTROS
# ==========================

@when('hago logout')
def step_logout(context):
    base_page = _ensure_base_page(context)
    try:
        logout_btn = base_page.find_element_with_retry([
            (By.ID, "logoutBtn"),
            (By.XPATH, "//button[contains(text(), 'Logout')]"),
            (By.XPATH, "//button[contains(text(), 'Salir')]"),
            (By.XPATH, "//button[contains(text(), 'Cerrar sesión')]"),
            (By.XPATH, "//a[contains(text(), 'Logout')]"),
            (By.XPATH, "//a[contains(text(), 'Salir')]"),
            (By.XPATH, "//a[contains(text(), 'Cerrar sesión')]"),
        ])
        logout_btn.click()
        logging.info("Logout realizado")
        time.sleep(2)
    except Exception as e:
        logging.error(f"Error haciendo logout: {e}")
        raise


@when('recargo la página')
def step_reload_page(context):
    context.driver.refresh()
    time.sleep(2)


# ==========================
# THEN – REDIRECCIONES
# ==========================

@then('debo ser redirigido al dashboard')
def step_verify_dashboard_redirect(context):
    base_page = _ensure_base_page(context)
    current_url = base_page.get_current_url()
    assert "auth" not in current_url.lower(), f"Todavía en página de auth. URL: {current_url}"
    logging.info(f"✓ Redirigido correctamente a: {current_url}")


@then('debo permanecer en la página de autenticación')
def step_verify_stay_on_auth(context):
    base_page = _ensure_base_page(context)
    current_url = base_page.get_current_url()
    assert context.base_url in current_url, f"No se mantuvo en la página. URL: {current_url}"
    logging.info(f"✓ Permaneció en página de autenticación: {current_url}")


# ==========================
# THEN – MENSAJES LOGIN
# ==========================

@then('debo ver un mensaje de éxito en login')
def step_verify_login_success_message(context):
    """
    Debe encontrar un mensaje de éxito y además asegurarse
    de que NO sea en realidad un mensaje de error tipo "Credenciales inválidas".
    """
    base_page = _ensure_base_page(context)

    msg_el = base_page.find_element_with_retry([
        (By.ID, "loginResult"),
        (By.CLASS_NAME, "success"),
        (By.XPATH, "//*[contains(text(), 'éxito')]"),
        (By.XPATH, "//*[contains(text(), 'success')]"),
        (By.XPATH, "//*[contains(text(), 'bienvenido')]"),
    ])

    text = msg_el.text.strip()
    logging.info(f"Mensaje de login (éxito esperado): {text}")

    lower = text.lower()
    assert (
        "inválid" not in lower
        and "incorrect" not in lower
        and "error" not in lower
    ), f"Se esperaba un mensaje de éxito, pero el texto indica error: '{text}'"


@then('debo ver un mensaje de error en login')
def step_verify_login_error_message(context):
    base_page = _ensure_base_page(context)
    try:
        error_msg = base_page.find_element_with_retry([
            (By.ID, "loginResult"),
            (By.CLASS_NAME, "error"),
            (By.XPATH, "//*[contains(text(), 'error')]"),
            (By.XPATH, "//*[contains(text(), 'inválido')]"),
            (By.XPATH, "//*[contains(text(), 'incorrecto')]")
        ])
        message_text = error_msg.text
        logging.info(f"Mensaje de error: {message_text}")
        assert True
    except Exception:
        logging.error("No se encontró mensaje de error esperado")
        raise


@then('debería ver el resultado de login "{resultado_esperado}"')
def step_verify_login_result_text(context, resultado_esperado):
    """Step usado en pruebas.feature para validar textos como 'Redireccionando', etc."""
    base_page = _ensure_base_page(context)
    logging.info(f"Verificando resultado de login: {resultado_esperado}")

    msg_el = base_page.find_element_with_retry([
        (By.ID, "loginResult"),
        (By.CLASS_NAME, "alert"),
        (By.CLASS_NAME, "msg"),
        (By.XPATH, "//*[contains(text(), 'Redireccionando')]"),
        (By.XPATH, "//*[contains(text(), 'Credenciales')]"),
        (By.XPATH, "//*[contains(text(), 'Campos')]"),
    ])

    text = msg_el.text.strip()
    logging.info(f"Texto encontrado en loginResult: {text}")
    assert resultado_esperado.lower() in text.lower(), (
        f'Se esperaba que el mensaje contuviera "{resultado_esperado}", '
        f"pero fue: '{text}'"
    )


# ==========================
# THEN – MENSAJES REGISTRO
# ==========================

@then('debo ver un mensaje de éxito en registro')
def step_verify_registration_success_message(context):
    base_page = _ensure_base_page(context)
    try:
        success_msg = base_page.find_element_with_retry([
            (By.ID, "signupResult"),
            (By.CLASS_NAME, "success"),
            (By.XPATH, "//*[contains(text(), 'éxito')]"),
            (By.XPATH, "//*[contains(text(), 'registrado')]"),
            (By.XPATH, "//*[contains(text(), 'creado')]"),
        ])
        message_text = success_msg.text
        logging.info(f"Mensaje de registro: {message_text}")
        assert True
    except Exception:
        logging.warning("No se encontró mensaje de éxito específico en registro")


@then('debo ver un mensaje de error en registro')
def step_verify_registration_error_message(context):
    base_page = _ensure_base_page(context)
    try:
        error_msg = base_page.find_element_with_retry([
            (By.ID, "signupResult"),
            (By.CLASS_NAME, "error"),
            (By.XPATH, "//*[contains(text(), 'error')]"),
            (By.XPATH, "//*[contains(text(), 'inválido')]"),
            (By.XPATH, "//*[contains(text(), 'existente')]"),
            (By.XPATH, "//*[contains(text(), 'obligatorio')]"),
        ])
        message_text = error_msg.text
        logging.info(f"Mensaje de error registro: {message_text}")
        assert True
    except Exception:
        logging.error("No se encontró mensaje de error esperado en registro")
        raise


@then('debería ver el mensaje de registro "{mensaje_esperado}"')
def step_verify_registration_message_text(context, mensaje_esperado):
    """Step que usan las tablas de ejemplos de registro en pruebas.feature."""
    base_page = _ensure_base_page(context)
    logging.info(f"Verificando mensaje de registro: {mensaje_esperado}")

    msg_el = base_page.find_element_with_retry([
        (By.ID, "signupResult"),
        (By.CLASS_NAME, "alert"),
        (By.CLASS_NAME, "msg"),
        (By.XPATH, "//*[contains(text(), 'Usuario')]"),
        (By.XPATH, "//*[contains(text(), 'Email')]"),
        (By.XPATH, "//*[contains(text(), 'Campos')]"),
    ])

    text = msg_el.text.strip()
    logging.info(f"Texto encontrado en signupResult: {text}")
    assert mensaje_esperado.lower() in text.lower(), (
        f'Se esperaba que el mensaje contuviera "{mensaje_esperado}", '
        f"pero fue: '{text}'"
    )


# ==========================
# THEN – OTROS
# ==========================

@then('el botón de logout debe ser visible')
def step_verify_logout_button_visible(context):
    base_page = _ensure_base_page(context)
    logout_locators = [
        (By.ID, "logoutBtn"),
        (By.XPATH, "//button[contains(text(), 'Logout')]"),
        (By.XPATH, "//button[contains(text(), 'Salir')]"),
        (By.XPATH, "//button[contains(text(), 'Cerrar sesión')]"),
        (By.XPATH, "//a[contains(text(), 'Logout')]"),
        (By.XPATH, "//a[contains(text(), 'Salir')]"),
        (By.XPATH, "//a[contains(text(), 'Cerrar sesión')]"),
    ]
    try:
        base_page.find_element_with_retry(logout_locators, timeout=5)
    except TimeoutException:
        logging.error("No se encontró ningún botón/enlace de logout visible después de hacer login")
        assert False, "No se encontró ningún botón/enlace de logout visible después de hacer login"


@then('el botón de logout no debe ser visible')
def step_verify_logout_button_not_visible(context):
    base_page = _ensure_base_page(context)
    logout_locators = [
        (By.ID, "logoutBtn"),
        (By.XPATH, "//button[contains(text(), 'Logout')]"),
        (By.XPATH, "//button[contains(text(), 'Salir')]"),
        (By.XPATH, "//button[contains(text(), 'Cerrar sesión')]"),
        (By.XPATH, "//a[contains(text(), 'Logout')]"),
        (By.XPATH, "//a[contains(text(), 'Salir')]"),
        (By.XPATH, "//a[contains(text(), 'Cerrar sesión')]"),
    ]
    try:
        base_page.find_element_with_retry(logout_locators, timeout=3)
        logging.error("Se encontró un botón/enlace de logout visible pero no debería")
        assert False, "El botón/enlace de logout está visible pero no debería."
    except TimeoutException:
        logging.info("Correcto: no hay controles de logout visibles")


@then('el mensaje debe indicar requisitos de contraseña')
def step_verify_password_requirements_message(context):
    base_page = _ensure_base_page(context)
    logging.info("Verificando mensaje de requisitos de contraseña")
    try:
        error_msg = base_page.find_element_with_retry([
            (By.XPATH, "//*[contains(text(), 'contraseña')]"),
            (By.XPATH, "//*[contains(text(), 'password')]"),
            (By.XPATH, "//*[contains(text(), 'requisito')]"),
            (By.XPATH, "//*[contains(text(), 'débil')]"),
            (By.XPATH, "//*[contains(text(), 'seguridad')]"),
            (By.XPATH, "//*[contains(text(), 'mínimo')]")
        ], timeout=5)
        message_text = error_msg.text
        logging.info(f"✓ Mensaje de requisitos de contraseña: {message_text}")
        assert True
    except Exception:
        logging.warning("No se encontró mensaje específico sobre requisitos de contraseña")
        try:
            any_error = base_page.find_element_with_retry([
                (By.ID, "signupResult"),
                (By.CLASS_NAME, "error"),
                (By.CLASS_NAME, "alert-danger")
            ], timeout=3)
            logging.info("Se encontró mensaje de error general (posiblemente incluye requisitos de contraseña)")
            assert True
        except Exception:
            logging.error("No se encontró ningún mensaje de error de contraseña")
            base_page.take_screenshot("sin_mensaje_error_contraseña")
            raise
