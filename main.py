import folium
import logging
from src.parqueCanino import fetch_geojson_data, process_dog_parks
from src.config.config import GEOJSON_URL, MALAGA_CENTER, ZOOM_LEVEL, TEXTS

# Configuración de logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def main():
    """
    Función principal que genera un mapa por cada idioma disponible
    """
    logger.info("Iniciando generación de mapas de parques caninos")


    geo_json_data = fetch_geojson_data(GEOJSON_URL)
    if not geo_json_data:
        logger.error("No se pudieron obtener los datos.")
        return

    for lang_code, texts in TEXTS.items():
        logger.info(f"Generando mapa en idioma: {lang_code}")

        mapa = folium.Map(
            location=MALAGA_CENTER,
            zoom_start=ZOOM_LEVEL,
            tiles='OpenStreetMap',
            attr='Datos: Ayuntamiento de Málaga - Datos Abiertos',
            options={'closePopupOnClick': False}
        )

        fg_parques = process_dog_parks(geo_json_data, lang=lang_code)  
        mapa.add_child(fg_parques)

        mapa.add_child(folium.LayerControl())

        try:
            from folium.plugins import Fullscreen
            Fullscreen().add_to(mapa)
        except ImportError:
            logger.warning("Plugin Fullscreen no disponible")

        output_file = f"./output/parqueCanino_{lang_code}.html"
        mapa.save(output_file)
        logger.info(f"Mapa guardado: {output_file}")
        print(f"Archivo HTML generado: {output_file}")

if __name__ == "__main__":
    main()
