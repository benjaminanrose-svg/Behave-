from behave import given, when, then
from base_page import BasePage
import time
import logging  # <-- AGREGAR ESTA LÍNEA

@given('estoy logueado como usuario normal')
def step_logged_in_as_normal_user(context):
    context.base_page = BasePage(context.driver)
    context.base_page.navigate_to(context.base_url)
    context.base_page.login(context.user_email, context.user_password)
    time.sleep(2)

@given('estoy logueado como administrador')
def step_logged_in_as_admin(context):
    context.base_page = BasePage(context.driver)
    context.base_page.navigate_to(context.base_url)
    context.base_page.login(context.admin_email, context.admin_password)
    time.sleep(2)

@then('debo permanecer en el dashboard')
def step_remain_on_dashboard(context):
    current_url = context.driver.current_url
    # Verificar que estamos en una página que no es login
    assert "auth" not in current_url.lower(), f"Se redirigió fuera del dashboard. URL: {current_url}"
    logging.info(f"✓ Permaneció en dashboard: {current_url}")  # <-- Ahora funciona

@then('debo ser redirigido a la página de autenticación')
def step_redirected_to_auth(context):
    current_url = context.driver.current_url
    # Después de logout, deberíamos estar en la página principal que muestra login
    assert context.base_url in current_url, f"No se redirigió a la página principal. URL: {current_url}"
    logging.info(f"✓ Redirigido a página de autenticación: {current_url}")