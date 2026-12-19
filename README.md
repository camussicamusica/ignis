# Ignis

Una herramienta ciudadana frente a las quemas en las islas del Paraná. Avisa cuándo llega el humo, dice qué hacer, conecta a los vecinos y guarda lo que pasó, para poder reclamar.

**Ver el recorrido:** https://camussicamusica.github.io/ignis/

Ignis nació en 2022, en el NASA Space Apps Challenge de Rosario, como un bot de WhatsApp. El código original está en [HumedalesTeam/HumedalesBot](https://github.com/HumedalesTeam/HumedalesBot). Esta página muestra cómo funcionaría: es un prototipo, todavía no manda avisos.

## Qué es real y qué es un ejemplo

- **Real:** los focos de fuego, la foto satelital y el viento del 13 de septiembre de 2022; los focos de 2020, 2021 y 2022; y los mensajes del bot de 2022, resumidos.
- **Estimado:** el recorrido del humo.
- **Inventado:** las personas, los mensajes, los horarios del chat y la denuncia, que es un modelo y tiene que revisarla alguien de la abogacía.

## Créditos

- Mapa: [Sentinel-2 cloudless](https://s2maps.eu) by EOX IT Services GmbH (contains modified Copernicus Sentinel data 2016 & 2017), CC BY 4.0. Recortado.
- Focos: NASA FIRMS. Foto: NASA Worldview, MODIS Aqua.
- Viento: [Open-Meteo](https://open-meteo.com), CC BY 4.0.
- Robot: ilustración de un banco de imágenes, redibujada. No es una obra propia del proyecto.
- Voces: sintéticas, de Microsoft (Ava y Brian, en los dos idiomas). Cambian cuando cambia el tema.

## Editar

Cambiar `editar/fuente.html` y correr `python3 armar.py` dentro de `editar/`. Si cambian los textos narrados, actualizar `en.json` y correr antes `uv run --with edge-tts==7.3.1 voces.py`.
