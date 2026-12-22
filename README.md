# Punto Hispano · Web HTML, CSS y JavaScript

Primera versión de la web basada en el dossier de diseño facilitado. El proyecto contiene **15 páginas HTML**, estilos compartidos y JavaScript sin frameworks ni dependencias de ejecución. Las fotografías y los contenidos comerciales son ilustrativos y deben validarse antes del lanzamiento.

## Abrir la web

1. Descomprime la carpeta del proyecto.
2. Abre `dist/index.html` con tu navegador. Puedes recorrer las páginas directamente.
3. Para trabajar en Visual Studio Code, abre la carpeta del proyecto y usa **Live Server** sobre `dist/index.html` si ya tienes esa extensión instalada.

La web actual no necesita PHP, una base de datos ni un proceso de instalación. JavaScript debe estar habilitado para el buscador, los filtros de viviendas y los detalles.

## Organización

| Ruta | Contenido |
| --- | --- |
| `dist/index.html` | Inicio |
| `dist/particulares.html`, `dist/empresas.html` | Servicios por público |
| `dist/gestoria.html`, `dist/seguros.html` | Gestoría y seguros |
| `dist/idiomas.html`, `dist/movilidad.html`, `dist/digital.html` | Idiomas, alquiler/taller y soluciones digitales |
| `dist/viviendas.html`, `dist/vivienda.html` | Catálogo y detalle de vivienda |
| `dist/nosotros.html`, `dist/contacto.html` | Sobre nosotros (historia y reseñas de Google) y contacto |
| `dist/privacidad.html`, `dist/aviso-legal.html` | Información provisional de privacidad y aviso legal |
| `dist/css/styles.css` | Diseño, paleta, estados y adaptación a pantallas |
| `dist/js/config.js` | Configuración pública de contacto |
| `dist/js/data.js` | Datos de ejemplo del catálogo de viviendas y del buscador |
| `dist/js/app.js` | Interacciones compartidas |
| `dist/assets/img/` | Fotografías locales sustituibles |
| `tools/content.json` | Textos de las cinco áreas de servicios |
| `tools/build.py` | Generador de las páginas HTML |

## Cambiar colores, tipografía, imágenes y textos

La tipografía es **Inter** (la misma línea que el Instagram de Punto Hispano) (licencia OFL), alojada en `dist/assets/fonts/` para no depender de Google Fonts. Para cambiarla, sustituye el archivo `.woff2` y las variables `--font-body` y `--font-heading` al principio de `dist/css/styles.css`.

**Reseñas de Google y nuestra historia:** en `tools/build.py`, `GOOGLE_RATING`, `GOOGLE_REVIEWS_URL` y `REVIEWS` controlan el bloque de opiniones (inicio y Sobre nosotros), y `HISTORY` los tres bloques de «Nuestra historia». Los textos actuales son provisionales: sustitúyelos por reseñas reales de Google y por la historia que facilite Punto Hispano, y quita las notas de «ejemplo»/«provisional».

La paleta sigue el dossier: rojo `#AC0808`, hover `#920707`, rojo profundo `#820606`, rojo suave `#FCECEC`, blanco `#FFFFFF`, gris cálido `#F6F5F3`, carbón `#252525`, texto secundario `#666666` y bordes `#D9D9D9`. Edita las variables al principio de `dist/css/styles.css` para ajustar la identidad de forma centralizada.

Sustituye las imágenes dentro de `dist/assets/img/`, conservando el nombre si quieres mantener los enlaces existentes. Si cambias nombres o formatos, actualiza las referencias en HTML, JavaScript y, si vas a regenerar páginas, en `tools/build.py` o `tools/content.json`. Utiliza originales autorizados y comprimidos para web. Las fotografías de ejemplo no identifican al equipo real.

Puedes editar directamente los archivos HTML con VS Code. Como alternativa, cambia los textos de servicios en `tools/content.json` y la estructura o textos generales en `tools/build.py`, y ejecuta desde la raíz:

```bash
python3 tools/build.py
```

En Windows también puedes utilizar `py tools/build.py` si tu instalación de Python ofrece ese comando. El generador usa únicamente la biblioteca estándar de Python. **Al ejecutarlo se sobrescriben las páginas HTML de `dist/`**: incorpora primero al generador cualquier cambio manual que quieras conservar.

## Idiomas (ES · DE · FR · IT · PT · EN)

La web está en español en `dist/` y en alemán, francés, italiano, portugués e inglés en `dist/de/`, `dist/fr/`, `dist/it/`, `dist/pt/` y `dist/en/`. El selector es un desplegable con banderas arriba a la derecha en todas las páginas (en el móvil se ve solo la bandera). Las banderas y los idiomas del selector están en `tools/langswitch.py`. Al cambiar de idioma se mantiene la misma página.

- Las traducciones están en `tools/i18n/de.json`, `fr.json`, `it.json`, `pt.json` y `en.json` (texto en español → traducción). Para corregir un texto, edítalo ahí y ejecuta `python3 tools/build.py`: se regeneran las páginas en español y después las de los otros idiomas con `tools/i18n.py`.
- Si añades un texto nuevo en español sin traducirlo, el generador lo deja en español y lo muestra en la consola como «sin traducir».
- Los textos de JavaScript (buscador, viviendas, formularios) usan los mismos diccionarios a través de `dist/js/i18n.<idioma>.js`, que se genera automáticamente.
- Las traducciones conviene que las revise una persona nativa antes de publicar. El alemán usa «Sie» y la ortografía suiza (ss en lugar de ß); el francés, «vous»; el italiano y el portugués (de Portugal), «tu», como el español; el inglés es británico.

## Google, redes y cambio de dominio

`tools/seo.py` añade a cada página su dirección canónica, sus idiomas, la imagen al compartir y los datos del negocio, y genera `dist/sitemap.xml` y `dist/robots.txt`. **Al pasar a puntohispano.ch, cambia `SITE_URL` en ese archivo** y ejecuta `python3 tools/build.py`. Las preguntas frecuentes están en `tools/faq.py`: revisa importes y plazos cada año. La imagen al compartir se genera con `node tools/compartir.js`.

## Textos legales y datos de la empresa

`tools/legal.py` contiene los datos de la empresa (dirección, teléfono, email, entidades del grupo con su UID) y los textos de **Aviso legal**, **Privacidad y protección de datos** y **Política de cookies**. Los datos se usan también en el pie y en la página de contacto: cámbialos solo ahí y ejecuta `python3 tools/build.py`. Los textos legales se publican en español en todos los idiomas, con un aviso traducido al principio.

## Configuración de contacto

`dist/js/config.js` contiene `email`, `whatsapp`, `demo` y `currency`.

- El correo `info@puntohispano.ch` procede del dossier y está pendiente de confirmación.
- `whatsapp` es `41772317288` (+41 77 231 72 88). El botón flotante verde abre WhatsApp con un mensaje inicial en el idioma de la página. Si se vacía, el botón vuelve a ser «Hablemos» y lleva a contacto. El número también aparece en el pie (`tools/build.py`).
- `demo: true` y `currency: 'CHF'` describen la configuración inicial. Cambiar la bandera de demostración no sustituye la revisión del contenido ni activa pagos o envío de formularios.
- Revisa también las direcciones visibles y los enlaces `mailto:` de los HTML o del generador cuando cambies el correo: no todos los textos de contacto se generan desde `config.js`.

Nunca añadas contraseñas, claves privadas, tokens de Zoho ni credenciales SMTP a los archivos JavaScript: cualquier visitante puede leerlos.

## Formularios y viviendas

El formulario completo está solo en Contacto. Las demás páginas terminan con una franja corta (`cta()` en `tools/build.py`; títulos en `CTA_AREAS` y en `contact_title` de `tools/servicios.json`) con WhatsApp y «Escríbenos», que abre Contacto con el departamento y el servicio ya elegidos (`contacto.html?area=…&tema=…#consulta`).

Los formularios preparan una consulta para revisar y abrir en una aplicación de correo mediante `mailto:`. También permiten conservar el texto preparado. **No envían mensajes automáticamente**, no registran solicitudes en una base de datos y no confirman que Punto Hispano haya recibido nada. Para enviar el mensaje, la persona debe hacerlo desde su correo; abrir `mailto:` requiere una aplicación o servicio de correo configurado.

El catálogo de viviendas sirve para probar filtros, ordenación, paginación y detalles. Los anuncios, características y precios son ejemplos, sin disponibilidad real confirmada.

La tienda, los packs y el carrito se retiraron porque los packs ya no existen.

## Subir a Hostinger

1. Confirma qué carpeta corresponde al dominio o subdominio de prueba.
2. Haz una copia de cualquier web existente antes de reemplazarla.
3. Sube **el contenido de `dist/`** a `public_html` o a la carpeta asignada a ese dominio. `index.html` debe quedar directamente en esa carpeta, junto con los demás HTML y las carpetas `assets`, `css` y `js`.
4. Conserva la estructura de carpetas y los nombres de archivo. No es necesario subir `tools/`, este README ni archivos internos del proyecto.
5. Revisa la navegación desde el dominio, las imágenes, la vista móvil y el acceso al correo.

## Lo que falta para una web comercial definitiva

- Confirmar razón social, dirección, horarios, correo, teléfono, servicios, precios, condiciones y fotografías originales autorizadas.
- Sustituir anuncios de prueba por viviendas reales y definir cómo se actualizará su disponibilidad.
- Completar y validar los textos de privacidad, aviso legal y contratación según el funcionamiento y los proveedores finalmente utilizados.
- Para **enviar formularios automáticamente**, incorporar un servicio de servidor: por ejemplo, PHP con SMTP en el alojamiento o un endpoint que reciba la consulta y conecte con Zoho. Debe incluir validación en servidor, protección frente a abuso y gestión adecuada de datos y secretos. No basta con cambiar el botón o añadir una clave al JavaScript.
- Para **cobrar online**, integrar posteriormente un proveedor de pagos con creación de operaciones desde servidor y verificación de resultados mediante webhook. Los precios definitivos y el estado del pago deben comprobarse en servidor.
- Preparar el dominio, HTTPS, metadatos y la configuración de producción una vez aprobado el contenido.

Todas las páginas incluyen `noindex, nofollow` para esta demostración. Retíralo del generador y de los HTML **solo cuando el contenido esté validado y se decida permitir su indexación**. Esta etiqueta orienta a buscadores; no protege el acceso a una web ni sustituye una vista previa privada.
