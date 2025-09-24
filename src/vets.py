import folium
from branca.element import IFrame
import logging
import json
from pathlib import Path
from typing import Dict, Any, List, Tuple, Optional
from src.config.config import BASE_COLOR_VETS, BASE_COLOR_HOSPITALS, TEXTS_VET


# Configuración de logging para debugging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


# Configuración de colores por tipo de centro
CENTER_COLORS = {
    "clinic": BASE_COLOR_VETS,
    "hospital": BASE_COLOR_HOSPITALS,
}


def fetch_data_file(file_path: str) -> Optional[List[Dict[str, Any]]]:
    """
    Lee un archivo JSON local y devuelve la lista de centros veterinarios.

    Args:
        file_path (str): Ruta al archivo JSON en el proyecto.

    Returns:
        Optional[List[Dict[str, Any]]]: Lista de centros veterinarios o None si hay error.
    """
    try:
        path = Path(file_path)
        logger.info(f"Leyendo datos desde: {path.resolve()}")

        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
            # Extraer la lista de centros veterinarios
            return data.get("veterinaryCenters", [])

    except FileNotFoundError:
        logger.error(f"Archivo no encontrado: {file_path}")
        return None
    except json.JSONDecodeError as e:
        logger.error(f"Error al parsear JSON: {e}")
        return None
    except Exception as e:
        logger.error(f"Error inesperado al leer JSON: {e}")
        return None


def extract_coordinates(veterinary: Dict[str, Any]) -> Tuple[float, float]:
    """
    Extrae las coordenadas de los datos de una clínica/hospital veterinario

    Args:
        veterinary (Dict[str, Any]): Datos del centro veterinario

    Returns:
        Tuple[float, float]: Latitud y longitud
    """
    coords = veterinary["coordinates"]
    return coords["latitude"], coords["longitude"]


def create_popup_content(
    name: str,
    address: str,
    postal_code: str,
    phones: List[Dict[str, str]],
    website: str = "",
    email: str = "",
    schedule: str = "",
    days_open: str = "",
    google_maps_url: str = "",
    lang: str = "es",
    center_type: str = "",
) -> str:
    """
    Crea el contenido HTML para el popup del marcador de clínicas veterinarias

    Args:
        name (str): Nombre del centro veterinario
        address (str): Dirección del centro
        postal_code (str): Código postal
        phones (List[Dict]): Lista de teléfonos con formato [{'type': 'fijo', 'number': '123456789'}]
        website (str): Sitio web del centro
        email (str): Email del centro
        schedule (str): Horarios de apertura
        days_open (str): Días de apertura
        google_maps_url (str): URL de Google Maps
        lang (str): Idioma ('es', 'en', 'de', 'fr')
        center_type (str): Tipo de centro ('clinic' o 'hospital')

    Returns:
        str: HTML del popup
    """
    texts = TEXTS_VET[lang]

    # Obtener color
    center_color = CENTER_COLORS.get(center_type, BASE_COLOR_VETS)

    # Función para formatear teléfonos
    def format_phones_html():
        if not phones:
            return f'<span style="color: #7f8c8d; font-style: italic;">No disponible</span>'

        phones_html = ""
        for i, phone in enumerate(phones):
            phone_type = phone.get("type", "")
            phone_number = phone.get("number", "")

            # Traducir tipo de teléfono
            type_key = f"phone.type.{phone_type}"
            translated_type = texts.get(type_key, phone_type.capitalize())

            phones_html += f"""
            <div style="
                display: flex; 
                align-items: center; 
                gap: 0.5rem; 
                margin-bottom: {'0.5rem' if i < len(phones) - 1 else '0'};
            ">
                <span style="
                    background: {center_color}15;
                    color: {center_color};
                    padding: 0.125rem 0.5rem;
                    border-radius: 0.75rem;
                    font-size: 0.75rem;
                    font-weight: 600;
                ">{translated_type}</span>
                <a href="tel:{phone_number}" style="
                    color: {center_color};
                    text-decoration: none;
                    font-weight: 500;
                ">{phone_number}</a>
            </div>
            """
        return phones_html

    return f"""
<div style="
    max-width: 28rem; 
    width: 100%;
    background: linear-gradient(135deg, #ffffff 0%, #f8fcfd 100%);
    border: 0.125rem solid {center_color}; 
    border-radius: 0.75rem;
    padding: 1rem;
    box-shadow: 0 0.5rem 1.5rem rgba(46, 139, 87, 0.15), 0 0.25rem 0.625rem rgba(0, 0, 0, 0.1);
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    box-sizing: border-box;
">

    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    
    <div style="display: flex; flex-direction: column; gap: 0.75rem;">
        <h2 style="
            color: {center_color};
            margin: 0;
            font-size: 1.25rem;
            font-weight: 600;
            border-bottom: 0.125rem solid {center_color};
            padding-bottom: 0.75rem;
            display: flex;
            align-items: center;
            gap: 0.75rem;
            word-break: break-word;
            line-height: 1.3;
        ">
            <i class="fas fa-user-md" style="
                font-size: 1.5rem;
                flex-shrink: 0;
                margin-top: -0.0625rem; 
            "></i>
            <span style="
                display: inline-block;
                vertical-align: middle;
            ">{name}</span>
        </h2>
    </div>

    <div style="display: flex; flex-direction: column; gap: 0.75rem; margin-top: 1rem;">
    
        <!-- Dirección -->
        <div style="
            display: flex;
            align-items: flex-start;
            gap: 0.75rem;
            padding: 0.5rem 0;
            border-bottom: 0.0625rem solid {center_color}20;
            flex-wrap: wrap;
        ">
            <div style="
                width: 1.75rem;
                height: 1.75rem;
                background: {center_color}15;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                flex-shrink: 0;
            ">
                <i class="fas fa-map-marker-alt" style="color: {center_color}; font-size: 0.875rem;"></i>
            </div>
            <div style="flex: 1; min-width: 0;">
                <span style="
                    color: {center_color};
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
                ">{address}</span>
            </div>
        </div>

        <!-- Código Postal -->
        <div style="display: flex; align-items: center; gap: 0.75rem; padding: 0.5rem 0; flex-wrap: wrap;">
            <div style="
                width: 1.75rem;
                height: 1.75rem;
                background: {center_color}15;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                flex-shrink: 0;
            ">
                <i class="fas fa-mail-bulk" style="color: {center_color}; font-size: 0.875rem;"></i>
            </div>
            <div style="flex: 1;">
                <span style="color: {center_color}; font-weight: 600; font-size: 0.875rem;">{texts['postalCode']}:</span>
                <span style="color: #34495e; font-size: 0.875rem; margin-left: 0.5rem;">{postal_code if postal_code else 'No disponible'}</span>
            </div>
        </div>

        <!-- Teléfonos -->
        <div style="
            display: flex;
            align-items: flex-start;
            gap: 0.75rem;
            padding: 0.5rem 0;
            border-bottom: 0.0625rem solid {center_color}20;
            flex-wrap: wrap;
        ">
            <div style="
                width: 1.75rem;
                height: 1.75rem;
                background: {center_color}15;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                flex-shrink: 0;
            ">
                <i class="fas fa-phone" style="color: {center_color}; font-size: 0.875rem;"></i>
            </div>
            <div style="flex: 1; min-width: 0;">
                <span style="
                    color: {center_color};
                    font-weight: 600;
                    font-size: 0.875rem;
                    display: block;
                    margin-bottom: 0.5rem;
                ">{texts['phone']}</span>
                {format_phones_html()}
            </div>
        </div>

        <!-- Horarios -->
        {f'''
        <div style="display: flex; align-items: flex-start; gap: 0.75rem; padding: 0.5rem 0; flex-wrap: wrap;">
            <div style="
                width: 1.75rem;
                height: 1.75rem;
                background: {center_color}15;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                flex-shrink: 0;
            ">
                <i class="fas fa-clock" style="color: {center_color}; font-size: 0.875rem;"></i>
            </div>
            <div style="flex: 1;">
                <span style="color: {center_color}; font-weight: 600; font-size: 0.875rem;">{texts['schedule']}:</span>
                <span style="color: #34495e; font-size: 0.875rem; margin-left: 0.5rem; word-break: break-word;">{schedule}</span>
            </div>
        </div>
        ''' if schedule else ''}

        <!-- Días de apertura -->
        {f'''
        <div style="display: flex; align-items: flex-start; gap: 0.75rem; padding: 0.5rem 0; flex-wrap: wrap;">
            <div style="
                width: 1.75rem;
                height: 1.75rem;
                background: {center_color}15;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                flex-shrink: 0;
            ">
                <i class="fas fa-calendar-alt" style="color: {center_color}; font-size: 0.875rem;"></i>
            </div>
            <div style="flex: 1;">
                <span style="color: {center_color}; font-weight: 600; font-size: 0.875rem;">{texts['daysOpen']}:</span>
                <span style="color: #34495e; font-size: 0.875rem; margin-left: 0.5rem; word-break: break-word;">{days_open}</span>
            </div>
        </div>
        ''' if days_open else ''}

        <!-- Email -->
        {f'''
        <div style="display: flex; align-items: center; gap: 0.75rem; padding: 0.5rem 0; flex-wrap: wrap;">
            <div style="
                width: 1.75rem;
                height: 1.75rem;
                background: {center_color}15;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                flex-shrink: 0;
            ">
                <i class="fas fa-envelope" style="color: {center_color}; font-size: 0.875rem;"></i>
            </div>
            <div style="flex: 1; min-width: 0;">
                <span style="color: {center_color}; font-weight: 600; font-size: 0.875rem;">{texts['email']}:</span>
                <a href="mailto:{email}" style="
                    color: {center_color};
                    text-decoration: none;
                    font-size: 0.875rem;
                    margin-left: 0.5rem;
                    word-break: break-all;
                ">{email}</a>
            </div>
        </div>
        ''' if email else ''}

        <!-- Website -->
        {f'''
        <div style="display: flex; align-items: center; gap: 0.75rem; padding: 0.5rem 0; flex-wrap: wrap;">
            <div style="
                width: 1.75rem;
                height: 1.75rem;
                background: {center_color}15;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                flex-shrink: 0;
            ">
                <i class="fas fa-globe" style="color: {center_color}; font-size: 0.875rem;"></i>
            </div>
            <div style="flex: 1; min-width: 0;">
                <span style="color: {center_color}; font-weight: 600; font-size: 0.875rem;">{texts['website']}:</span>
                <a href="{website}" target="_blank" style="
                    color: {center_color};
                    text-decoration: none;
                    font-size: 0.875rem;
                    margin-left: 0.5rem;
                    word-break: break-all;
                ">{website}</a>
            </div>
        </div>
        ''' if website else ''}

        <!-- Google Maps -->
        {f'''
        <div style="
            display: flex;
            align-items: center;
            gap: 0.75rem;
            padding: 0.5rem 0;
            border-top: 0.0625rem solid {center_color}20;
            margin-top: 0.5rem;
            padding-top: 0.75rem;
            flex-wrap: wrap;
        ">
            <div style="
                width: 1.75rem;
                height: 1.75rem;
                background: {center_color}15;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                flex-shrink: 0;
            ">
                <i class="fas fa-map" style="color: {center_color}; font-size: 0.875rem;"></i>
            </div>
            <div style="flex: 1;">
                <a href="{google_maps_url}" target="_blank" style="
                       color: {center_color};
                       text-decoration: underline;
                       font-weight: 600;
                       font-size: 0.875rem;
                       padding: 0.5rem 0.75rem;
                       background: {center_color}10;
                       border-radius: 1.5rem;
                       transition: all 0.3s ease;
                       display: inline-flex;
                       align-items: center;
                       gap: 0.5rem;
                   "
                   onmouseover="this.style.background='{center_color}20'; this.style.transform='translateY(-0.0625rem)'"
                   onmouseout="this.style.background='{center_color}10'; this.style.transform='translateY(0)'">
                    <i class="fas fa-external-link-alt" style="font-size: 0.75rem;"></i>
                    {texts['googleMapsUrl']}
                </a>
            </div>
        </div>
        ''' if google_maps_url else ''}
    </div>
</div>
    """


def process_veterinary_centers(
    veterinary_data: List[Dict[str, Any]], lang: str = "es"
) -> folium.FeatureGroup:
    """
    Procesa los datos de clínicas y hospitales veterinarios y crea los marcadores en el idioma indicado.

    Args:
        veterinary_data (List[Dict[str, Any]]): Lista de datos de centros veterinarios
        lang (str): Idioma para los textos ('es', 'en', 'de', 'fr')

    Returns:
        folium.FeatureGroup: Grupo de marcadores de centros veterinarios
    """
    texts = TEXTS_VET[lang]
    logger = logging.getLogger(__name__)
    logger.info(f"Procesando centros veterinarios en idioma: {lang}")

    # Crear FeatureGroup con icono y título
    fg_veterinary = folium.FeatureGroup(
        name=f'<i class="fas fa-user-md" style="color: {BASE_COLOR_VETS};"></i> Centros Veterinarios'
    )

    # Función para obtener el icono según el tipo de centro
    def get_veterinary_icon(vet_type: str) -> folium.Icon:
        if vet_type.lower() == "hospital":
            return folium.Icon(
                color="white",
                icon_color=BASE_COLOR_HOSPITALS,
                icon="hospital",
                prefix="fa",
            )
        else:
            return folium.Icon(
                color="white",
                icon_color=BASE_COLOR_VETS,
                icon="stethoscope",
                prefix="fa",
            )


    for i, veterinary in enumerate(veterinary_data):
        try:
            # Extraer coordenadas
            lat, lon = extract_coordinates(veterinary)

            # Extraer tipo y obtener icono correspondiente
            vet_type = veterinary.get("type", "clinic").lower()
            vet_icon = get_veterinary_icon(vet_type)

            # Color según tipo de centro
            center_color = CENTER_COLORS.get(vet_type, BASE_COLOR_VETS)

            # Extraer datos básicos
            name = veterinary.get(
                "name", texts.get("name_not_available", "Nombre no disponible")
            )
            address = veterinary.get(
                "address", texts.get("address_not_available", "Dirección no disponible")
            )
            postal_code = veterinary.get("postalCode", "")

            # Procesar teléfonos - filtrar números nulos
            phones_raw = veterinary.get("phone", [])
            phones = [
                {"type": phone["type"], "number": phone["number"]}
                for phone in phones_raw
                if phone.get("number") is not None
            ]

            # Extraer datos opcionales
            website = veterinary.get("website", "")
            email = veterinary.get("email", "")
            schedule = veterinary.get("schedule", "")
            days_open = veterinary.get("daysOpen", "")
            google_maps_url = veterinary.get("googleMapsUrl", "")

            # Crear contenido del popup
            popup_content = create_popup_content(
                name=name,
                address=address,
                postal_code=postal_code,
                phones=phones,
                website=website,
                email=email,
                schedule=schedule,
                days_open=days_open,
                google_maps_url=google_maps_url,
                lang=lang,
                center_type=vet_type,
            )

            # Crear iframe y marcador
            iframe = IFrame(html=popup_content, width="450px", height="400px")

            # Tooltip con icono según tipo y color correcto
            icon_tooltip = "hospital" if vet_type == "hospital" else "stethoscope"
            tooltip_content = f'<i class="fas fa-{icon_tooltip}" style="color: {center_color};"></i> {name}'

            marker = folium.Marker(
                location=[lat, lon],
                popup=folium.Popup(iframe, parse_html=True, max_width="100%"),
                icon=vet_icon,
                tooltip=tooltip_content,
            )

            fg_veterinary.add_child(marker)

        except Exception as e:
            logger.error(
                f"Error procesando centro veterinario {i} - {veterinary.get('name', 'Sin nombre')}: {e}"
            )
            continue

    logger.info(
        f"Procesados {len(fg_veterinary._children)} centros veterinarios correctamente"
    )
    return fg_veterinary
