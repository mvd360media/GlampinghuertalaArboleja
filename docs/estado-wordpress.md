# Estado del WordPress (sitio temporal) — 14/12/2026

Sitio: https://curated-palegoldenrod-panther-40.hostingersite.com (tema "Hostinger AI", editor Gutenberg).
Acceso de Claude: usuario `claude code` + contraseña de aplicación "Glamping" (guardada como secreto de red del entorno, nunca en el repo).

## Páginas (plantilla "Sin título", H1 propio en el contenido)
| ID | Slug | Notas |
|---|---|---|
| 31 | inicio (portada) | Hero, alojamiento, servicios, reseñas, CTA WhatsApp, schema Campground |
| 32 | alojamiento | Tienda estándar + pequeña, galerías |
| 33 | servicios | Instalaciones y extras |
| 34 | contacto | WhatsApp, teléfono, email, mapa (sin formulario) |
| 35 | gracias | noindex |
| 36 | blog | Página de entradas (vacía) |
| 37, 3, 39, 40 | legales | Aviso legal, privacidad, cookies, accesibilidad |
| 58–61 | site/…/home, home | Redirección 301 a `/` (SEOPress), noindex |

Cabecera y pie personalizados (template parts), menú "Menú principal" (id 4).
Plugins: SEOPress (titles/descriptions por página), plugins Hostinger. Contact Form 7, Rank Math y Redirection se probaron y se retiraron (no configurables por API en esta instalación).

## Pendiente
- Conectar el dominio cuando termine el traslado (Red.es) y revisar que las URLs del temporal se reemplacen por el dominio.
- Formulario de contacto (opcional; hoy las reservas van por WhatsApp).
- Descripciones de "Tienda pequeña" (precio, capacidad) y precios en general: pedir al cliente.
- Google Business Profile y Search Console tras el cambio de dominio.
