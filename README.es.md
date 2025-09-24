# Dog parks

📘 README disponible en [English](./README.md)

¡Bienvenid@ a **Dog Parks**! Este proyecto es una herramienta desarrollada con Python y Folium que genera mapas interactivos de los parques caninos, hospitales y clínicas veterinarias de la ciudad de Málaga (España), donde podrás localizar los mejores espacios para pasear y disfrutar con tu mascota, así como encontrar atención veterinaria cuando la necesites.

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)

[![Folium](https://img.shields.io/badge/Folium-77B829?style=for-the-badge&logo=leaflet&logoColor=white)](https://python-visualization.github.io/folium/)

[![Open Data](https://img.shields.io/badge/Data-Open_Government-2B8CC4?style=for-the-badge)](https://datosabiertos.malaga.eu/)

---

## 🚀 Características principales

- 🐕 **Mapa interactivo** de parques caninos en Málaga _(Localización, fotos y características de cada parque)_
- 🏥 **Mapa de hospitales veterinarios** con información detallada de cada centro
- 🩺 **Mapa de clínicas veterinarias** para atención de mascotas
- 📊 **Datos actualizados** del portal abierto del Ayuntamiento de Málaga

## 🛠️ Tecnologías utilizadas

- **Lenguaje:** [Python](https://python.org/) 3.8+

- **Maps:** [Folium](https://python-visualization.github.io/folium/) (Python + Leaflet.js)

- **Data Sources:**
  - Portal de Datos Abiertos del Ayuntamiento de Málaga
  - Colegio Oficial de Veterinarios de Málaga

## 🗺️ Visualización de Mapas con Folium

Para la generación de mapas en este proyecto, se ha utilizado la librería **[Folium](https://python-visualization.github.io/folium/)**, una herramienta de Python basada en **Leaflet.js** que permite crear visualizaciones geográficas dinámicas.

## 🚀 Demo

Los mapas generados por este proyecto han sido integrados en una aplicación web completa desarrollada con Next.js y desplegada en Vercel. Esta aplicación utiliza los mapas HTML generados de este repositorio para mostrar los parques caninos y centros veterinarios en diferentes idiomas con una interfaz moderna y responsive.

Visita la web [malagadogparks.vercel.app](https://malaga-dog-parks.vercel.app/) para ver el proyecto en vivo.

Los mapas generados también se pueden visualizar directamente abriendo los archivos HTML en cualquier navegador web:

- `output/maps_es.html` - Versión en Español

- `output/maps_es_en.html` - Versión en Inglés

- `output/maps_es_de.html` - Versión en Alemán

- `output/maps_eso_fr.html` - Versión en Francés

## 📦 Instalación y uso

### Prerrequisitos

- Python 3.8+

- pip (gestor de paquetes de Python)

### Instalación

1.  **Clona el repositorio:**

```bash

git clone https://github.com/nuriadevs/dog-parks.git

cd dog-parks

```

2.  **Crea un entorno virtual (recomendado):**

````bash

python -m venv venv

source venv/bin/activate

3.  **Instala las dependencias:**



```bash

pip install -r requirements.txt

````

4.  **Ejecuta el generador de mapas:**

```bash

python3 main.py

```

## 📁 Estructura del proyecto

```bash

📁  dog-parks/

├──  📁  output/  # Mapas HTML generados

│  ├──  maps_de.html  # Mapa en Alemán

│  ├──  maps_en.html  # Mapa en Inglés

│  ├──  maps_es.html  # Mapa en Español

│  └──  maps_fr.html  # Mapa en Francés

├──  📁  src/

│ ├── 📁 data/

│  │  └──  centrosVet.json  # Archivo Json con datos de centros

│  ├──  📁  config/

│  │  └──  config.py  # Configuraciones generales

│  ├── vets.py # # Lógica principal de generación de mapas veterinarios

│  └── parqueCanino.py  # Lógica principal de generación de mapas caninos

├──  .gitignore

├──  main.py  # Script principal de ejecución

├──  README.md

└──  requirements.txt

```

## 📊 Fuente de Datos

Los datos utilizados en este proyecto han sido recopilados del **Portal de Datos Abiertos del Ayuntamiento de Málaga**, bajo su política de datos abiertos y reutilización de información pública.

### 🔗 Enlace oficial al dataset

#### Parques Caninos

👉 [Parques Caninos - Ayuntamiento de Málaga](https://datosabiertos.malaga.eu/dataset/parques-caninos)

#### Centros Veterinarios

👉 [Colegio Oficial de Veterinarios de Málaga](https://colegioveterinariosmalaga.es/)

## 🤝 Contribuir

¡Las contribuciones son bienvenidas! Si quieres contribuir al proyecto:

1. Haz un **fork** del proyecto

2. Crea una rama para tu nueva funcionalidad (`git checkout -b feature/nueva-funcionalidad`)

3. Realiza tus cambios y haz commit (`git commit -m 'Añadir nueva funcionalidad'`)

4. Haz push a tu rama (`git push origin feature/nueva-funcionalidad`)

5. Abre un **Pull Request** para revisión

## 📬 Contacto

Si tienes preguntas, sugerencias o simplemente quieres charlar sobre el proyecto, enviáme un mensaje.

[![Email](https://img.shields.io/badge/Email-D14836?logo=gmail&logoColor=white)](mailto:nuriadevs@gmail.com)

## 💝 Sobre el proyecto

**Hecho con ❤️ para nuestras mascotas**

[![Adopta](https://img.shields.io/badge/%F0%9F%90%B6-Adopta_no_compres-FF5722?style=flat-square)](https://www.protectoramalaga.com/)

---

### ⭐ ¿Te gusta el proyecto?

¡Dale estrella en GitHub y compártelo con otros dueños de perros!

[![GitHub Stars](https://img.shields.io/github/stars/nuriadevs/malaga-dog-parks?style=social)](https://github.com/nuriadevs/malaga-dog-parks) [![GitHub Forks](https://img.shields.io/github/forks/nuriadevs/malaga-dog-parks?style=social)](https://github.com/nuriadevs/malaga-dog-parks)
