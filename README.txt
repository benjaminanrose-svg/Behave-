# Instalar chorme-driver para la version de chorme instalada
# desde: https://developer.chrome.com/docs/chromedriver/downloads?hl=es-419

# Actualizar todas las ocurrencias del 'chrome_path' con el path de la instalación 
# de chrome driver

# Ejecutar los siguientes comandos en terminal CMD (no Power Shell)
python -m venv venv
venv\Scripts\activate
pip install behave selenium

behave .\features\steps\login.feature -t=@login_exitoso_datos_externos