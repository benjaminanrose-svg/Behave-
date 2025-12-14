from behave import given, when, then
from base_page import BasePage
from selenium.webdriver.common.by import By
import time

@given('existe la canción "{song_name}" en el catálogo')
def step_song_exists_in_catalog(context, song_name):
    # Asumimos que la canción existe
    context.search_song = song_name

@given('existen canciones que contienen "{term}" en el título')
def step_songs_with_term_exist(context, term):
    # Asumimos que existen canciones con ese término
    context.search_term = term

@given('he realizado una búsqueda de "{term}"')
def step_performed_search(context, term):
    context.execute_steps(f'''
        When ingreso "{term}" en el campo de búsqueda
        And presiono Enter
    ''')
    time.sleep(1)

@given('veo resultados filtrados')
def step_see_filtered_results(context):
    results = context.driver.find_elements(By.CLASS_NAME, "song-item")
    assert len(results) > 0, "No hay resultados filtrados"

@when('ingreso "{text}" en el campo de búsqueda')
def step_enter_search_text(context, text):
    context.base_page.enter_text(context.base_page.SEARCH_INPUT, text)

@when('presiono Enter')
def step_press_enter(context):
    from selenium.webdriver.common.keys import Keys
    search_input = context.base_page.find_element(context.base_page.SEARCH_INPUT)
    search_input.send_keys(Keys.ENTER)

@when('limpio la búsqueda')
def step_clear_search(context):
    clear_btn = context.base_page.find_element((By.ID, "clearSearchBtn"))
    clear_btn.click()

@then('debo ver la canción "{song_name}" en los resultados')
def step_verify_song_in_results(context, song_name):
    assert context.base_page.is_element_visible(
        (By.XPATH, f"//div[contains(text(), '{song_name}')]")
    ), f"Canción {song_name} no encontrada en resultados"

@then('no debo ver otras canciones')
def step_verify_no_other_songs(context):
    songs = context.driver.find_elements(By.CLASS_NAME, "song-item")
    assert len(songs) == 1, f"Se encontraron {len(songs)} canciones, se esperaba 1"

@then('debo ver sugerencias de autocompletado')
def step_verify_autocomplete_suggestions(context):
    assert context.base_page.is_element_visible((By.ID, "autocomplete-suggestions"))

@then('las sugerencias deben contener "{term}"')
def step_verify_suggestions_contain_term(context, term):
    suggestions = context.base_page.find_element((By.ID, "autocomplete-suggestions"))
    assert term in suggestions.text, f"Término {term} no encontrado en sugerencias"

@then('debo ver el mensaje "{message}"')
def step_verify_message(context, message):
    assert context.base_page.is_element_visible(
        (By.XPATH, f"//*[contains(text(), '{message}')]")
    )

@then('los resultados deben cargarse en menos de {seconds} segundos')
def step_verify_search_performance(context, seconds):
    start_time = time.time()
    context.execute_steps('Then debo ver resultados de búsqueda')
    end_time = time.time()
    search_time = end_time - start_time
    assert search_time < float(seconds), f"Búsqueda tomó {search_time:.2f} segundos"

@then('debo ver la lista completa de canciones')
def step_verify_complete_list(context):
    all_songs = context.driver.find_elements(By.CLASS_NAME, "song-item")
    assert len(all_songs) > 0, "No se restauró la lista completa"

@then('el campo de búsqueda debe estar vacío')
def step_verify_search_field_empty(context):
    search_input = context.base_page.find_element(context.base_page.SEARCH_INPUT)
    assert search_input.get_attribute("value") == "", "Campo de búsqueda no está vacío"