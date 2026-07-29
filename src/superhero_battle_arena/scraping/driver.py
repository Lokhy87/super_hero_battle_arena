from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from superhero_battle_arena.scraping.config import (
    BROWSER_BINARY,
    DEFAULT_TIMEOUT,
    HEADLESS,
    PAGE_LOAD_TIMEOUT
)

def create_driver() -> webdriver.Chrome: 
    """Crea y devuelve un navegador Chrome configurado."""

    options = Options()
    options.binary_location = BROWSER_BINARY

    # Configuracion que se pasara a Chrome
    if HEADLESS: 
        options.add_argument("--headless=new")

    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-notifications")

    driver = webdriver.Chrome(options=options) 

    driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)
    driver.implicitly_wait(DEFAULT_TIMEOUT)

    return driver