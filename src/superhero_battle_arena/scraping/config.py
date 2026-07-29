from pathlib import Path

# Obtener la ruta raiz del proyecto
PROJECT_ROOT = Path(__file__).resolve().parents[3]

# Directorios 
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw" # Almacenan datos originales 
PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed" # Datasets procesados y preparados
BROWSER_BINARY = "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"

DEFAULT_TIMEOUT = 10 # Tiempo maximo que Selenium espera
PAGE_LOAD_TIMEOUT = 30 # Tiempo maximo para que la pagina termine de cargar 
HEADLESS = True

# Si la carpeta no existe, se crean automaticamente 
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)