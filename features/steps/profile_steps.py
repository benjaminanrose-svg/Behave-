from behave import given, when, then
from base_page import BasePage
import os
import time
from selenium.webdriver.common.by import By



@given('navego a la página de perfil')
def step_navigate_to_profile(context):
    context.base_page.navigate_to(f"{context.base_url}/profile")

@given('tengo un avatar configurado')
def step_have_avatar_configured(context):
    # Asumimos que el usuario ya tiene avatar
    context.execute_steps('''
        Given navego a la página de perfil
        When subo una imagen de avatar "avatar_default.jpg"
    ''')

@when('modifico el nombre a "{nombre}"')
def step_modify_name(context, nombre):
    context.base_page.enter_text((By.ID, "profileName"), nombre)

@when('modifico los apellidos a "{apellidos}"')
def step_modify_lastname(context, apellidos):
    context.base_page.enter_text((By.ID, "profileLastName"), apellidos)

@when('limpio el campo de nombre')
def step_clear_name_field(context):
    context.base_page.enter_text((By.ID, "profileName"), "")

@when('guardo los cambios del perfil')
def step_save_profile_changes(context):
    context.base_page.click_element((By.ID, "saveProfileBtn"))

@when('subo una imagen de avatar "{filename}"')
def step_upload_avatar(context, filename):
    # Crear archivo de prueba temporal si no existe
    test_files_dir = "test_files"
    os.makedirs(test_files_dir, exist_ok=True)
    
    file_path = os.path.join(test_files_dir, filename)
    
    # Simular upload
    upload_input = context.base_page.find_element((By.ID, "avatarUpload"))
    upload_input.send_keys(file_path)
    time.sleep(2)  # Esperar procesamiento

@when('intento subir un archivo "{filename}" como avatar')
def step_upload_invalid_avatar(context, filename):
    context.execute_steps(f'''
        When subo una imagen de avatar "{filename}"
    ''')

@then('los cambios deben persistir al recargar la página')
def step_verify_persistence(context):
    context.driver.refresh()
    time.sleep(2)
    current_name = context.base_page.get_element_text((By.ID, "profileName"))
    assert current_name == "Juan Carlos", f"Nombre no persistió: {current_name}"

@then('debo ver la imagen de avatar actualizada')
def step_verify_avatar_updated(context):
    assert context.base_page.is_element_visible((By.ID, "userAvatar"))

@then('debo ver un mensaje de confirmación')
def step_verify_confirmation_message(context):
    assert context.base_page.is_element_visible((By.ID, "profileMessage"))

@then('el campo email debe estar deshabilitado para edición')
def step_verify_email_readonly(context):
    email_field = context.base_page.find_element((By.ID, "profileEmail"))
    assert not email_field.is_enabled(), "El campo email debería ser de solo lectura"