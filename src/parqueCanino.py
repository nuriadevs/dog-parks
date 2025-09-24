"""
Script para generar un mapa interactivo de parques caninos en Málaga
Utiliza datos abiertos del Ayuntamiento de Málaga y la librería Folium
"""

import folium
import requests
from branca.element import IFrame
import logging
from typing import Dict, Any, Optional
from src.config.config import (
    BASE_COLOR_PARKS,
    TEXTS
)


# Configuración de logging para debugging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def fetch_geojson_data(url: str) -> Optional[Dict[str, Any]]:
    """
    Obtiene los datos GeoJSON desde la URL

    Args:
        url (str): URL del endpoint GeoJSON

    Returns:
        Optional[Dict[str, Any]]: Datos GeoJSON o None si hay error
    """
    try:
        logger.info(f"Obteniendo datos desde: {url}")
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logger.error(f"Error al obtener datos GeoJSON: {e}")
        return None
    except ValueError as e:
        logger.error(f"Error al parsear JSON: {e}")
        return None


def extract_coordinates(feature: Dict[str, Any]) -> tuple[float, float]:
    """
    Extrae las coordenadas de una feature GeoJSON

    Args:
        feature (Dict[str, Any]): Feature del GeoJSON

    Returns:
        tuple[float, float]: Latitud y longitud
    """
    coords = feature["geometry"]["coordinates"]
    return coords[1], coords[0]


def extract_extension_info(properties: Dict[str, Any]) -> tuple[str, str]:
    """
    Extrae información de extensión y fuente de las propiedades

    Args:
        properties (Dict[str, Any]): Propiedades de la feature

    Returns:
        tuple[str, str]: Extensión y fuente
    """
    extension_info = properties.get("INFOESP", [])

    extension = "Datos no disponibles"
    fuente = "Datos no disponibles"

    if extension_info and isinstance(extension_info, list) and len(extension_info) > 0:
        first_info = extension_info[0]
        if isinstance(first_info, dict):
            extension = first_info.get("Extension", extension)
            fuente = first_info.get("Fuente", fuente)

    return extension, fuente


def create_popup_content(
    nombre: str,
    direccion: str,
    acceso_pmr: str,
    extension: str,
    fuente: str,
    open_street_view: str,
    lang: str = "es",
) -> str:
    texts = TEXTS[lang]

    """
    Crea el contenido HTML para el popup del marcador
    
    Args:
        nombre (str): Nombre del parque
        direccion (str): Dirección del parque
        acceso_pmr (str): Acceso para personas con movilidad reducida
        extension (str): Extensión del parque
        fuente (str): Información sobre fuente de agua
        street_view_url (str): URL de Google Street View
        
    Returns:
        str: HTML del popup
    """

    return f"""
<div style="
    max-width: 28rem; 
    width: 100%;
    background: linear-gradient(135deg, #ffffff 0%, #f8fcfd 100%);
    border: 0.125rem solid {BASE_COLOR_PARKS}; 
    border-radius: 0.75rem;
    padding: 1rem;
    box-shadow: 0 0.5rem 1.5rem rgba(46, 139, 87, 0.15), 0 0.25rem 0.625rem rgba(0, 0, 0, 0.1);
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    box-sizing: border-box;
">

    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    
    <div style="display: flex; flex-direction: column; gap: 0.75rem;">
        <h2 style="
            color: {BASE_COLOR_PARKS};
            margin: 0;
            font-size: 1.25rem;
            font-weight: 600;
            border-bottom: 0.125rem solid {BASE_COLOR_PARKS};
            padding-bottom: 0.75rem;
            display: flex;
            align-items: center;
            gap: 0.75rem;
            word-break: break-word;
            line-height: 1.3;
        ">
            <i class="fas fa-dog" style="
                font-size: 1.5rem;
                flex-shrink: 0;
                margin-top: -0.0625rem; 
            "></i>
            <span style="
                display: inline-block;
                vertical-align: middle;
            ">{nombre}</span>
        </h2>
    </div>

    <div style="display: flex; flex-direction: column; gap: 0.75rem; margin-top: 1rem;">
    
        <!-- Dirección -->
        <div style="
            display: flex;
            align-items: flex-start;
            gap: 0.75rem;
            padding: 0.5rem 0;
            border-bottom: 0.0625rem solid {BASE_COLOR_PARKS}20;
            flex-wrap: wrap;
        ">
            <div style="
                width: 1.75rem;
                height: 1.75rem;
                background: {BASE_COLOR_PARKS}15;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                flex-shrink: 0;
            ">
                <i class="fas fa-map-marker-alt" style="color: {BASE_COLOR_PARKS}; font-size: 0.875rem;"></i>
            </div>
            <div style="flex: 1; min-width: 0;">
                <span style="
                    color: {BASE_COLOR_PARKS};
                    font-weight: 600;
                    font-size: 0.875rem;
                    display: block;
                    margin-bottom: 0.25rem;
                ">{texts['address']}</span>
                <span style="
                    color: #34495e;
                    font-size: 0.875rem;
                    word-break: break-word;
                    line-height: 1.3;
                ">{direccion}</span>
            </div>
        </div>

        <!-- Acceso PMR -->
        {f'''
        <div style="display: flex; align-items: center; gap: 0.75rem; padding: 0.5rem 0; flex-wrap: wrap;">
            <div style="
                width: 1.75rem;
                height: 1.75rem;
                background: {BASE_COLOR_PARKS}15;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                flex-shrink: 0;
            ">
                <i class="fas fa-mail-bulk" style="color: {BASE_COLOR_PARKS}; font-size: 0.875rem;"></i>
            </div>
            <div style="flex: 1;">
                <span style="color: {BASE_COLOR_PARKS}; font-weight: 600; font-size: 0.875rem;">{texts['wheelchair_access']}:</span>
                <span style="color: #34495e; font-size: 0.875rem; margin-left: 0.5rem;">{acceso_pmr}</span>
            </div>
        </div>
        ''' if acceso_pmr else ''}

        <!-- Área -->
        {f'''
        <div style="
            display: flex;
            align-items: flex-start;
            gap: 0.75rem;
            padding: 0.5rem 0;
            border-bottom: 0.0625rem solid {BASE_COLOR_PARKS}20;
            flex-wrap: wrap;
        ">
            <div style="
                width: 1.75rem;
                height: 1.75rem;
                background: {BASE_COLOR_PARKS}15;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                flex-shrink: 0;
            ">
                <i class="fas fa-phone" style="color: {BASE_COLOR_PARKS}; font-size: 0.875rem;"></i>
            </div>
            <div style="flex: 1; min-width: 0;">
                <span style="
                    color: {BASE_COLOR_PARKS};
                    font-weight: 600;
                    font-size: 0.875rem;
                    display: block;
                    margin-bottom: 0.5rem;
                ">{texts['area']}</span>
                                <span style="color: #34495e; font-size: 0.875rem; margin-left: 0.5rem; word-break: break-word;">{extension}</span>
            </div>
        </div>
        ''' if extension else ''}

        <!-- Fuente -->
        {f'''
        <div style="display: flex; align-items: flex-start; gap: 0.75rem; padding: 0.5rem 0; flex-wrap: wrap;">
            <div style="
                width: 1.75rem;
                height: 1.75rem;
                background: {BASE_COLOR_PARKS}15;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                flex-shrink: 0;
            ">
                <i class="fas fa-clock" style="color: {BASE_COLOR_PARKS}; font-size: 0.875rem;"></i>
            </div>
            <div style="flex: 1;">
                <span style="color: {BASE_COLOR_PARKS}; font-weight: 600; font-size: 0.875rem;">{texts['water_fountain']}:</span>
                <span style="color: #34495e; font-size: 0.875rem; margin-left: 0.5rem; word-break: break-word;">{fuente}</span>
            </div>
        </div>
        ''' if fuente else ''}

        <!-- Street View -->
        {f'''
        <div style="
            display: flex;
            align-items: center;
            gap: 0.75rem;
            padding: 0.5rem 0;
            border-top: 0.0625rem solid {BASE_COLOR_PARKS}20;
            margin-top: 0.5rem;
            padding-top: 0.75rem;
            flex-wrap: wrap;
        ">
            <div style="
                width: 1.75rem;
                height: 1.75rem;
                background: {BASE_COLOR_PARKS}15;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                flex-shrink: 0;
            ">
                <i class="fas fa-map" style="color: {BASE_COLOR_PARKS}; font-size: 0.875rem;"></i>
            </div>
            <div style="flex: 1;">
                <a href="{open_street_view}" target="_blank" style="
                       color: {BASE_COLOR_PARKS};
                       text-decoration: underline;
                       font-weight: 600;
                       font-size: 0.875rem;
                       padding: 0.5rem 0.75rem;
                       background: {BASE_COLOR_PARKS}10;
                       border-radius: 1.5rem;
                       transition: all 0.3s ease;
                       display: inline-flex;
                       align-items: center;
                       gap: 0.5rem;
                   "
                   onmouseover="this.style.background='{BASE_COLOR_PARKS}20'; this.style.transform='translateY(-0.0625rem)'"
                   onmouseout="this.style.background='{BASE_COLOR_PARKS}10'; this.style.transform='translateY(0)'">
                    <i class="fas fa-external-link-alt" style="font-size: 0.75rem;"></i>
                    {texts['open_street_view']}
                </a>
            </div>
        </div>
        ''' if open_street_view else ''}
    </div>
</div>
    """


"""
def create_map() -> folium.Map:
    
    Crea el mapa base de Folium
    
    Returns:
        folium.Map: Mapa base configurado
    
    logger.info("Creando mapa base")
    return folium.Map(
        location=MALAGA_CENTER,
        zoom_start=ZOOM_LEVEL,
        tiles='OpenStreetMap', 
        attr='Datos: Ayuntamiento de Málaga - Datos Abiertos'  
    )

"""


def process_dog_parks(geo_json_data: dict, lang: str = "es") -> folium.FeatureGroup:
    """
    Procesa los datos de parques caninos y crea los marcadores en el idioma indicado.
    """
    texts = TEXTS[lang]
    logger.info(f"Procesando parques caninos en idioma: {lang}")

    fg_parques = folium.FeatureGroup(
        name=f'<i class="fas fa-dog" style="color: #0097b2;"></i> {texts["title_layer"]}'
    )
    dog_icon = folium.Icon(color="white", icon_color="#0097b2", icon="dog", prefix="fa")

    for i, feature in enumerate(geo_json_data["features"]):
        try:
            lat, lon = extract_coordinates(feature)
            properties = feature["properties"]
            nombre = properties.get("NOMBRE", texts["name_not_available"])
            direccion = properties.get("DIRECCION", texts["address_not_available"])
            acceso_pmr = properties.get("ACCESOPMR", texts["info_not_available"])
            extension, fuente = extract_extension_info(properties)
            street_view_url = f"https://www.google.com/maps?q&layer=c&cbll={lat},{lon}"

            popup_content = create_popup_content(
                nombre, direccion, acceso_pmr, extension, fuente, street_view_url, lang
            )

            iframe = IFrame(html=popup_content, width="380px", height="230px")
            marker = folium.Marker(
                location=[lat, lon],
                popup=folium.Popup(iframe, parse_html=True, max_width="100%"),
                icon=dog_icon,
                tooltip=f'<i class="fas fa-dog" style="color: #0097b2;"></i> {nombre}',
            )
            fg_parques.add_child(marker)
        except Exception as e:
            logger.error(f"Error procesando feature {i}: {e}")
            continue

    return fg_parques
