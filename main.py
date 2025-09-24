import folium
import logging
from src.parqueCanino import fetch_geojson_data, process_dog_parks
from src.vets import fetch_data_file, process_veterinary_centers
from src.config.config import (
    GEOJSON_URL,
    MALAGA_CENTER,
    ZOOM_LEVEL,
    TEXTS,
    VETS_FILE,
)

# Configuración de logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def main():
    """
    Función principal que genera un mapa por cada idioma disponible
    """
    logger.info("Iniciando generación de mapas de parques caninos")

    geo_json_data = fetch_geojson_data(GEOJSON_URL)
    vets_data = fetch_data_file(VETS_FILE)

    if not geo_json_data:
        logger.error("No se pudieron obtener los datos.")
        return
    if not vets_data:
        logger.error("No se pudieron obtener los datos de veterinarias.")
        return

    for lang_code, texts in TEXTS.items():
        logger.info(f"Generando mapa en idioma: {lang_code}")

        mapa = folium.Map(
            location=MALAGA_CENTER,
            zoom_start=ZOOM_LEVEL,
            tiles="OpenStreetMap",
            attr="Datos: Ayuntamiento de Málaga - Datos Abiertos",
            options={"closePopupOnClick": False},
        )

        # Capa de parques caninos
        fg_parques = process_dog_parks(geo_json_data, lang=lang_code)
        fg_parques_group = folium.FeatureGroup(
            name=texts.get("dog_parks", "Parques Caninos")
        ).add_child(fg_parques)
        mapa.add_child(fg_parques_group)

        # Capa de clínicas y hospitales
        fg_hospitals = folium.FeatureGroup(
            name=texts.get("hospitals", "Hospitales Veterinarios")
        )
        fg_clinics = folium.FeatureGroup(
            name=texts.get("clinics", "Clínicas Veterinarias")
        )

        for vet in vets_data:
            vet_type = (vet.get("type") or "").strip().lower()
            marker = process_veterinary_centers([vet], lang=lang_code)  
            if vet_type == "hospital":
                fg_hospitals.add_child(marker)
            elif vet_type == "clinic":
                fg_clinics.add_child(marker)

        # Añadir al mapa
        mapa.add_child(fg_hospitals)
        mapa.add_child(fg_clinics)

        # Control de capas
        mapa.add_child(folium.LayerControl())

        # Pantalla completa
        try:
            from folium.plugins import Fullscreen

            Fullscreen().add_to(mapa)
        except ImportError:
            logger.warning("Plugin Fullscreen no disponible")

        output_file = f"./output/maps_{lang_code}.html"
        mapa.save(output_file)
        logger.info(f"Mapa guardado: {output_file}")
        print(f"Archivo HTML generado: {output_file}")


if __name__ == "__main__":
    main()
