from urllib.parse import urljoin

from bs4 import BeautifulSoup


# URL base utilizada para construir las rutas completas de las imágenes.
BASE_URL = "https://www.superherodb.com"


def get_table_value(cells, element):
    """
    Busca un elemento dentro de la tabla de información del personaje
    (por ejemplo "Creator", "Gender" o "Species") y devuelve su valor.
    """

    element_cell = None

    # Recorremos todas las celdas hasta encontrar la que contiene
    # el nombre del atributo que estamos buscando.
    for cell in cells:
        if cell.get_text(strip=True) == element:
            element_cell = cell
            break

    # El valor siempre se encuentra en la siguiente celda de la fila.
    if element_cell:
        value_cell = element_cell.find_next_sibling("td")

        return (
            value_cell.get_text(strip=True)
            if value_cell
            else None
        )

    return None


def get_power_stats(soup):
    """
    Extrae todas las estadísticas del personaje y las devuelve
    en forma de diccionario.
    """

    power_stats = {}

    # Cada estadística está contenida en un bloque "stat-bar".
    stat_bars = soup.find_all("div", class_="stat-bar")

    for stat_bar in stat_bars:
        label_element = stat_bar.find("label")
        value_element = stat_bar.find("div", class_="stat-value")

        # Si el bloque está incompleto lo ignoramos.
        if not label_element or not value_element:
            continue

        stat_name = label_element.get_text(strip=True).lower()
        stat_value_text = value_element.get_text(strip=True)

        # Convertimos el valor a entero siempre que sea posible.
        try:
            stat_value = int(stat_value_text)
        except ValueError:
            stat_value = None

        power_stats[stat_name] = stat_value

    return power_stats


def parse_hero(html):
    """
    Analiza el HTML de un personaje y devuelve un diccionario
    con toda la información relevante.
    """

    soup = BeautifulSoup(html, "html.parser")

    # Nombre del personaje.
    name_element = soup.find("h1")
    name = (
        name_element.get_text(strip=True)
        if name_element
        else None
    )

    # Nombre real del personaje.
    real_name_element = soup.find("h2")
    real_name = (
        real_name_element.get_text(strip=True)
        if real_name_element
        else None
    )

    # Imagen principal del personaje.
    image_element = soup.find("img", alt=name)

    image_path = (
        image_element.get("src")
        if image_element
        else None
    )

    # Convertimos la ruta relativa en una URL absoluta.
    image_url = (
        urljoin(BASE_URL, image_path)
        if image_path
        else None
    )

    # Recuperamos todas las celdas de la tabla de información.
    cells = soup.find_all("td")

    publisher = get_table_value(cells, "Creator")
    alignment = get_table_value(cells, "Alignment")
    gender = get_table_value(cells, "Gender")
    species = get_table_value(cells, "Species")
    height = get_table_value(cells, "Height")
    weight = get_table_value(cells, "Weight")

    # Extraemos las estadísticas de combate.
    power_stats = get_power_stats(soup)

    # Devolvemos toda la información estructurada en un diccionario.
    return {
        "name": name,
        "real_name": real_name,
        "image_url": image_url,
        "publisher": publisher,
        "alignment": alignment,
        "gender": gender,
        "species": species,
        "intelligence": power_stats.get("intelligence"),
        "strength": power_stats.get("strength"),
        "speed": power_stats.get("speed"),
        "durability": power_stats.get("durability"),
        "power": power_stats.get("power"),
        "combat": power_stats.get("combat"),
        "height": height,
        "weight": weight,
    }