# Piñata de Navidad

Tarjeta navideña animada en HTML, CSS y JavaScript, sin dependencias ni compilación.
Tres golpes rompen la piñata, caen los dulces y aparece un sobre con la carta.

## Archivos

- `index.html`: estructura, dibujos en SVG y texto de la carta
- `styles.css`: colores, acomodo y animaciones
- `script.js`: golpes, cambio de pasos y ajuste a la pantalla

## Uso

Abre `index.html` en el navegador. Para publicarla, sube los archivos a cualquier
hosting estático (GitHub Pages, por ejemplo) con `index.html` en la raíz.

## Personalizar

- **Mensaje y firma:** en `index.html`, dentro de `<article class="carta">`.
- **Colores de la interfaz:** variables al inicio de `styles.css`. Los del dibujo están en el SVG.
- **Número de golpes:** depende de `TEXTOS_BOTON` en `script.js` y de las grietas
  `data-golpes` en `styles.css`.

Las tipografías (Chango y Nunito) se cargan de Google Fonts. Sin conexión se usan las del sistema.
Las animaciones se apagan si el sistema tiene activado "Reducir movimiento".

## Cartas personalizadas

`index.html` en la raíz es la carta genérica. Cada persona tiene su carpeta
(`/valeria/`, `/sara/`, …) con su nombre y su mensaje. Para agregar o cambiar
una carta, edita la lista `CARTAS` en `generar.py` y corre `python3 generar.py`.
