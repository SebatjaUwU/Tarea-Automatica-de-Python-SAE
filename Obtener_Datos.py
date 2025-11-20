from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import os
from datetime import datetime
# Carpeta donde se guardarán los reportes
download_dir = os.path.join(os.getcwd(), "Reportes")

# Crear la carpeta si no existe
if not os.path.exists(download_dir):
    os.makedirs(download_dir)

# Cargar variables de entorno desde .env


# Inicializar el navegador (asegúrate de tener instalado el driver de Chrome o el que uses)
driver = webdriver.Chrome()
# Configurar opciones para abrir en modo incógnito
chrome_options = Options()
# chrome_options.add_argument("--incognito")
chrome_options.add_argument("--start-maximized") 

prefs = {
    "download.default_directory": download_dir,  # Carpeta de descargas
    "download.prompt_for_download": False,       # No preguntar
    "download.directory_upgrade": True,
    "safebrowsing.enabled": True
}
chrome_options.add_experimental_option("prefs", prefs)

# Iniciar el navegador en modo incógnito
driver = webdriver.Chrome(options=chrome_options)
# Abrir la página de login
driver.get("https://tramites.saesas.gov.co/login")

# Esperar un poco para que cargue
time.sleep(2)

# Localizar los campos por atributo name
email_input = driver.find_element(By.NAME, "email")
password_input = driver.find_element(By.NAME, "password")

# Usar variables de entorno para mayor seguridad
usuario = os.getenv("SAESAS_USER", "TU_USUARIO")
clave = os.getenv("SAESAS_PASS", "TU_CONTRASEÑA")


print("Iniciando sesión con el usuario:", usuario)
print("Usando la clave:",clave)  # No mostrar la clave real

# Escribir las credenciales
email_input.send_keys(usuario)
password_input.send_keys(clave)
# Localizar y hacer clic en el botón de login
# Debes inspeccionar el HTML para confirmar el selector correcto del botón
login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
login_button.click()
time.sleep(5)
driver.get("https://tramites.saesas.gov.co/node/index")
# Esperar unos segundos para ver el resultado
time.sleep(3)
driver.find_element(By.XPATH, "(//button[contains(., 'Exportar a Excel')])[1]").click()
time.sleep(10)
# Renombrar el archivo descargado con fecha y hora
# Suponiendo que el archivo se llama "export.xlsx" (ajusta según el nombre real)
original_file = os.path.join(download_dir, "inmuebles.xlsx")
if os.path.exists(original_file):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    new_file = os.path.join(download_dir, f"Reporte_{timestamp}.xlsx")
    os.rename(original_file, new_file)
    print(f"Archivo guardado como: {new_file}")
else:
    print("No se encontró el archivo descargado")

time.sleep(3)
# Cerrar el navegador
driver.quit()


