from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import WebDriverException
import os
import logging
from datetime import datetime
import time
import sys


def setup_logging():
    """Configuración de logging mejorada"""
    log_dir = "reports/logs"
    os.makedirs(log_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = os.path.join(log_dir, f"test_run_{timestamp}.log")

    # Configurar logging más detallado
    logging.basicConfig(
        level=logging.DEBUG,  # DEBUG para más información
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),
            logging.StreamHandler(sys.stdout),
        ],
    )

    # Reducir verbosidad de algunos loggers
    logging.getLogger("selenium").setLevel(logging.INFO)
    logging.getLogger("urllib3").setLevel(logging.INFO)


def before_all(context):
    """Configuración global antes de toda la ejecución"""
    setup_logging()
    # logging interno de behave
    context.config.setup_logging()

    logger = logging.getLogger(__name__)
    logger.info("=== INICIANDO EJECUCIÓN DE PRUEBAS ECHOVIBE ===")
    logger.info("Configurando ambiente de pruebas...")

    # Configuración global
    context.base_url = "http://127.0.0.1:8000"
    context.timeout = 15
    context.implicit_wait = 10

    # Credenciales de prueba
    context.admin_email = "nuevo@echovibe.com"
    context.admin_password = "P4sswOrdAdm1n"
    context.user_email = "nuevo@echovibe.com"
    context.user_password = "P4sswOrdUsr123"

    logger.info(f"URL base configurada: {context.base_url}")
    logger.info(f"Timeout configurado: {context.timeout} segundos")


def before_feature(context, feature):
    """Antes de cada feature"""
    logger = logging.getLogger(__name__)
    logger.info(f"╔{'═' * 70}╗")
    logger.info(f"║ Ejecutando Feature: {feature.name:64} ║")
    logger.info(f"╚{'═' * 70}╝")


def before_scenario(context, scenario):
    """Antes de cada escenario - Configuración WebDriver"""
    logger = logging.getLogger(__name__)
    logger.info(f"▶ Iniciando escenario: {scenario.name}")

    try:
        chrome_options = Options()

        # Opciones para mejor compatibilidad
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--disable-popup-blocking")
        chrome_options.add_argument("--ignore-certificate-errors")

        # SI QUIERES HEADLESS, DESCOMENTA:
        # chrome_options.add_argument("--headless=new")

        chrome_options.add_experimental_option(
            "excludeSwitches", ["enable-logging"]
        )
        chrome_options.add_experimental_option(
            "prefs",
            {
                "download.default_directory": os.path.join(
                    os.getcwd(), "downloads"
                ),
                "download.prompt_for_download": False,
                "download.directory_upgrade": True,
                "safebrowsing.enabled": True,
            },
        )

        logger.info("Inicializando Chrome WebDriver...")
        context.driver = webdriver.Chrome(options=chrome_options)

        # Timeouts
        context.driver.implicitly_wait(context.implicit_wait)
        context.driver.set_page_load_timeout(context.timeout)
        context.driver.set_script_timeout(context.timeout)

        context.driver.maximize_window()
        logger.info("WebDriver configurado exitosamente")

        # BasePage en contexto
        from base_page import BasePage
        context.base_page = BasePage(context.driver)

    except WebDriverException as e:
        logger.error(f"Error al inicializar WebDriver: {e}")
        raise
    except Exception as e:
        logger.error(f"Error inesperado en before_scenario: {e}")
        raise


def after_scenario(context, scenario):
    """Después de cada escenario - Limpieza"""
    logger = logging.getLogger(__name__)

    try:
        status = getattr(scenario, "status", "unknown")
        logger.info(f"◀ Finalizando escenario: {scenario.name} - Estado: {status}")

        # Screenshot si falló
        if status == "failed":
            logger.warning(f"Escenario falló: {scenario.name}")
            try:
                if hasattr(context, "base_page"):
                    scenario_name = (
                        scenario.name.replace(" ", "_")
                        .replace("/", "_")
                    )
                    screenshot_path = context.base_page.take_screenshot(
                        f"FAILED_{scenario_name}"
                    )
                    logger.info(
                        f"Screenshot del fallo guardado: {screenshot_path}"
                    )
            except Exception as e:
                logger.error(f"Error al tomar screenshot: {e}")

        # Cerrar browser
        if hasattr(context, "driver") and context.driver:
            try:
                context.driver.quit()
                logger.info("WebDriver cerrado exitosamente")
            except Exception as e:
                logger.warning(f"Error al cerrar WebDriver: {e}")
            finally:
                context.driver = None

        if hasattr(context, "base_page"):
            del context.base_page

    except Exception as e:
        logger.error(f"Error en after_scenario: {e}")


def after_step(context, step):
    """Después de cada step - Logging"""
    time.sleep(1)
    logger = logging.getLogger(__name__)

    if step.status == "failed":
        logger.error(f"STEP FALLIDO: {step.name}")
        try:
            if hasattr(context, "driver") and context.driver:
                current_url = context.driver.current_url
                logger.error(f"URL actual en el fallo: {current_url}")

                if hasattr(context, "base_page"):
                    step_name = (
                        step.name.replace(" ", "_")
                        .replace("/", "_")[:50]
                    )
                    context.base_page.take_screenshot(
                        f"STEP_FAILED_{step_name}"
                    )
        except Exception as e:
            logger.error(f"Error al obtener info de debugging: {e}")

    elif step.status == "passed":
        logger.debug(f"Step exitoso: {step.name}")


def after_feature(context, feature):
    """Después de cada feature"""
    logger = logging.getLogger(__name__)
    logger.info(f"✓ Feature completado: {feature.name}")


def after_all(context):
    """Después de toda la ejecución - Resumen final"""
    logger = logging.getLogger(__name__)

    logger.info("═" * 70)
    logger.info("=== EJECUCIÓN DE PRUEBAS FINALIZADA ===")

    try:
        if hasattr(context, "config") and hasattr(
            context.config, "stdout_capture"
        ):
            stats = context.config.stdout_capture.getvalue()
            if stats:
                logger.info("Resumen de ejecución:")
                for line in stats.split("\n")[-10:]:
                    if line.strip():
                        logger.info(f"  {line}")
    except Exception:
        pass

    logger.info("═" * 70)
