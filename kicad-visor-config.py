# Configuración de kicad-visor (https://github.com/piruetasxyz/kicad-visor)
# para las placas de popucompus, que están como submódulos en placas/.
#
# kicad-visor busca todos los .kicad_pro bajo la raíz. Acá se excluyen los
# que no van en el sitio. Los patrones son relativos a la raíz, con "./"
# al principio, y "*" también calza con "/".

# Videos turntable: el mismo estilo que popusintes (girar como un disco,
# vista desde arriba en ángulo, cuadrado de 1080x1080, fondo rosado, 6 s).
#
# El tiempo de render depende de giros × formatos × segundos; los fondos
# casi no cuestan (solo se vuelve a codificar el video), así que agregar
# colores es barato y agregar giros o formatos es caro.
turntables = [("z", "ccw")]
aspects = {"square": (1080, 1080)}
backgrounds = {"pink": "#ff9ecf"}
turntable_seconds = 6

exclude = [
    # Los de siempre de kicad-visor.
    "**/*-backups/**",
    "**/.venv/**",
    "**/env/**",
    "**/node_modules/**",
    # Submódulos dentro de los submódulos, y plantillas.
    "**/terceros/**",
    "**/plantillas/**",
    # Revisiones antiguas: solamente se publica la más reciente de cada
    # placa. Al publicar una revisión nueva, agregar aquí la anterior,
    # por ejemplo "**/frambu-v-0-rev-a/**".
]
