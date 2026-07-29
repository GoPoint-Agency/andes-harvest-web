# Andes Harvest | Web

Reconstrucción estática del sitio [andesharvest.com](https://www.andesharvest.com) (originalmente Wix), lista para servir como **Static Site en Render**.

## Estructura

```
build.py          Generador: produce todo el HTML dentro de public/
data/             Contenido extraído del sitio original (JSON)
public/           Sitio generado (esto es lo que sirve Render)
  assets/css/     Hoja de estilos única
  assets/fonts/   Mulish + Raleway autoalojadas (sustitutos libres de Avenir LT)
  assets/img/     Todas las imágenes originales en máxima resolución
render.yaml       Blueprint del servicio (static site, publica public/)
```

## URLs

Se conservan **exactamente las rutas originales de Wix** (incluidas las `copia-de-*`
y las rutas con acentos) para no romper enlaces ni SEO. Sitio bilingüe:

- Inglés: `/`, `/copia-de-compañia-1/`, `/copia-de-productos/`, `/copia-de-distribución-local/`, `/contact-us/` + 22 fichas de producto
- Español: `/copia-de-home-2-0/`, `/copia-de-company-2-0/`, `/copia-de-products-2-0/`, `/copia-de-distribution-2-0/`, `/copia-de-contact-us-2-0/` + 19 fichas de producto

## Editar contenido

1. Editar textos en `build.py` (páginas principales) o `data/products.json` (fichas de producto).
2. Regenerar: `python3 build.py`
3. Commit + push → Render despliega automáticamente.

## Notas

- El formulario de contacto es estático: abre el cliente de correo hacia
  `sales@andesharvest.com` (el Wix original enviaba por su backend).
- Las páginas en español del sitio original no tenían formulario; se replicó igual.
- Tipografía original (Avenir LT, licencia Wix) sustituida por Mulish; los títulos
  de tarjetas usan Helvetica/Arial como el original.
