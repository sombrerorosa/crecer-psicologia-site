# Tarjeta digital · Crecer Psicología · guía para desarrollo

Dos tarjetas de una sola pantalla, pensadas para mandarse y reenviarse por WhatsApp.
**Ya implementadas** en `../site/public/tarjeta/` (sirven en `/tarjeta/` al deployar el sitio Astro).

| Tarjeta | URL final | WhatsApp |
| --- | --- | --- |
| Instituto (genérica) | `https://crecerpsicologia.com.ar/tarjeta/` | 5491132950452 (el del sitio) |
| Lic. Patricia Ramírez | `https://crecerpsicologia.com.ar/tarjeta/patricia-ramirez/` | 5491131796972 |

## Qué hay en esta carpeta

Esto es la herramienta de mantenimiento, no lo que se sirve. Lo que se sirve vive en
`../site/public/tarjeta/` (Astro copia `public/` tal cual al build, sin procesarlo).

```
tarjeta-digital/
  build.py                   genera las 2 tarjetas + vCards + fuentes de las imágenes
  render_imagenes.sh         convierte esas fuentes a PNG (necesita Chrome, correr en Mac)
  _fuentes/                  HTML intermedio para renderizar og-*.png y las de compartir
  imagenes-para-compartir/   tarjeta-<slug>-1080x1350.png, para estados de WhatsApp/Instagram
  README-desarrollo.md       este archivo
```

## Ya resuelto en la implementación

- **GTM:** el snippet de GTM-KNQ37RW (el mismo que usa el resto del sitio) ya está pegado en el `<head>` y el `<noscript>` de las dos páginas — lo agrega `build.py` (constantes `GTM_HEAD`/`GTM_BODY`), no hace falta tocarlo a mano.
- **vCard:** `site/public/_headers` tiene la regla de Cloudflare Pages que sirve `/tarjeta/contactos/*.vcf` con `Content-Type: text/vcard; charset=utf-8`.
- **Tipografías y colores:** las tarjetas ya usan Cormorant Garamond + DM Sans y la paleta exacta de `site/src/styles/tokens.css` (marca v2) — `assets/tarjeta.css` tiene el mapeo de cada variable en un comentario arriba. Las imágenes `og-*.png` y `tarjeta-*-1080x1350.png` ya están re-renderizadas con esa paleta/tipografía.

## Pendiente (para subir después, no bloquea el deploy)

- **Foto de la Lic. Ramírez:** falta `assets/patricia-ramirez.jpg` (cuadrada, 600×600 px o más, menos de 150 KB). Mientras no exista, la tarjeta muestra sus iniciales (PR) — el `onerror` ya está resuelto en el HTML.
- **Vista previa en WhatsApp:** después de publicar, probar el link pegado en un chat. Si WhatsApp muestra una vista vieja es caché de WhatsApp: se renueva solo, o se prueba con `?v=2` al final del link.

## Medición

- El link que se manda por WhatsApp va sin parámetros. Para distinguirlos se puede usar `?utm_source=whatsapp&utm_medium=tarjeta&utm_campaign=<slug>`.
- `assets/tarjeta.js` suma al `dataLayer` el evento `tarjeta_click` con `tarjeta` (instituto / patricia-ramirez) y `accion` (`whatsapp`, `whatsapp_dato`, `guardar_contacto`, `compartir`, `sitio`, `instagram`). Si se quiere verlos en GA4, crear un activador en GTM para ese evento.
- El botón "Compartir" comparte el link limpio, sin parámetros de seguimiento.

## Cambiar un dato (nombre, rol, teléfono, mensaje de WhatsApp, etc.)

Editar `TARJETAS` en `build.py` y correr, en este orden, **desde esta carpeta**:

```
python3 build.py        # reescribe ../site/public/tarjeta/ y _fuentes/
./render_imagenes.sh    # necesita Chrome instalado; regenera los PNG a partir de _fuentes/
```

`build.py` escribe directo en `../site/public/tarjeta/` — no hace falta copiar nada a mano.

## Pendientes de contenido (a confirmar con Crecer)

- Matrícula profesional de la Lic. Ramírez (MP/MN): no está en la tarjeta porque no la tenemos. Conviene sumarla en el pie.
- Confirmar los textos de la licenciada: "Licenciada en Psicología", "Psicología online para adultos y parejas".
- Foto profesional de la Lic. Ramírez.
