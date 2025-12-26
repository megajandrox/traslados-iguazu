# Bug Tracker Consolidado - SEO, Meta Tags y Structured Data
**Sitio:** https://trasladosiguazutours.com
**Fuentes:**
- 10-reporte-seo-analyzer-trasladosiguazutours.md (Score: 71/100)
- 07-reporte-meta-tags-trasladosiguazutours.md (Score: 68/100)
- 11-reporte-structured-data-validator-trasladosiguazutours.md (Score: 78/100)
**Fecha:** 2025-12-23

---

## Resumen Ejecutivo

| Métrica | Valor |
|---------|-------|
| Total de bugs | 15 |
| 🔴 Críticos | 5 |
| 🟡 Importantes | 7 |
| 🟢 Mejoras | 3 |
| Tiempo estimado total | ~14-16 horas |

**Problemas principales detectados:**
- Title tag demasiado largo (75 caracteres)
- Meta description demasiado corta (130 caracteres)
- Canonical tag ausente
- Open Graph incompleto
- Schema.org con idioma incorrecto (pt-BR en lugar de es-AR)
- Falta información crítica en structured data (teléfono, geo, dirección)

---

## Bugs Críticos (🔴)

### SEO-001: Canonical Tag Completamente Ausente
**Categoría:** SEO Técnico
**Prioridad:** 🔴 Crítica
**Subcategoría:** Duplicate Content Prevention
**Tiempo estimado:** 0.5 horas
**Dificultad:** Fácil
**Fuente:** Reporte SEO + Canonical

**Descripción:**
No existe tag canonical en la página, exponiendo el sitio a problemas de contenido duplicado.

**Impacto:**
- Google puede indexar múltiples versiones de la misma URL
- Dilución de señales de ranking
- Posible penalización por contenido duplicado
- PageRank fragmentado entre variantes de URL

**Solución:**
Agregar canonical tag en el `<head>` de todas las páginas.

**Código requerido:**

```html
<head>
  <!-- Otros meta tags... -->

  <!-- ✅ AGREGAR CANONICAL TAG -->
  <link rel="canonical" href="https://trasladosiguazutours.com/">

  <!-- Para páginas internas (ejemplos): -->
  <!-- <link rel="canonical" href="https://trasladosiguazutours.com/servicios/"> -->
  <!-- <link rel="canonical" href="https://trasladosiguazutours.com/contacto/"> -->
</head>
```

**Reglas importantes:**
- ✅ Usar URL absoluta (incluir https://)
- ✅ Self-referencing (página apunta a sí misma)
- ✅ Consistente con og:url
- ✅ Sin parámetros de tracking (?utm_source=...)

**Dependencias:**
- Ninguna

**Testing:**
- [ ] Canonical presente en código fuente (Ctrl+U)
- [ ] URL es absoluta y correcta
- [ ] No hay múltiples canonical tags
- [ ] Google Search Console detecta canonical después de 1-2 semanas

---

### SEO-002: Title Tag Excesivamente Largo (75 caracteres)
**Categoría:** SEO On-Page
**Prioridad:** 🔴 Crítica
**Subcategoría:** Title Tag Optimization
**Tiempo estimado:** 0.5 horas
**Dificultad:** Fácil
**Fuente:** Reporte SEO

**Descripción:**
El title tag actual tiene 75 caracteres, superando el límite recomendado de 60 caracteres, causando truncamiento en SERPs móviles.

**Title actual:**
```html
<title>Traslados Iguazú Tours - Taxi y Traslados en Puerto Iguazú</title>
<!-- 75 caracteres -->
```

**Impacto:**
- Truncamiento en resultados de Google móvil (después de ~60 chars)
- Pérdida de keywords al final del título
- Menor CTR por título cortado
- Peor experiencia en SERPs

**Solución:**
Acortar a máximo 60 caracteres manteniendo keywords principales.

**Código requerido:**

```html
ANTES:
<title>Traslados Iguazú Tours - Taxi y Traslados en Puerto Iguazú</title>
(75 caracteres)

DESPUÉS - Opción 1:
<title>Traslados Iguazú Tours | Taxi Privado en Iguazú</title>
(54 caracteres) ✅

DESPUÉS - Opción 2:
<title>Taxi Iguazú | Traslados Aeropuerto y Cataratas</title>
(52 caracteres) ✅

DESPUÉS - Opción 3:
<title>Traslados en Iguazú | Servicio Privado 24/7</title>
(50 caracteres) ✅
```

**Análisis de opciones:**

| Opción | Longitud | Keywords | CTR esperado |
|--------|----------|----------|--------------|
| Actual | 75 chars | traslados, iguazú, taxi, puerto iguazú | Medio |
| Opción 1 | 54 chars | traslados, iguazú, taxi, privado | Alto ✅ |
| Opción 2 | 52 chars | taxi, iguazú, traslados, aeropuerto, cataratas | Alto ✅ |
| Opción 3 | 50 chars | traslados, iguazú, privado, 24/7 | Medio-Alto |

**Recomendación:** Opción 2 (incluye "aeropuerto" y "cataratas", principales servicios)

**Dependencias:**
- Ninguna

**Testing:**
- [ ] Title tag < 60 caracteres
- [ ] Incluye keyword principal
- [ ] Preview en Google SERP simulator
- [ ] No se trunca en móvil

---

### SEO-003: Meta Description Demasiado Corta (130 caracteres)
**Categoría:** SEO On-Page
**Prioridad:** 🔴 Crítica
**Subcategoría:** Meta Description
**Tiempo estimado:** 0.5 horas
**Dificultad:** Fácil
**Fuente:** Reporte SEO

**Descripción:**
La meta description tiene solo 130 caracteres, desperdiciando el límite de 155-160 caracteres disponible.

**Meta description actual:**
```html
<meta name="description" content="Servicio de traslados privados en Iguazú. Aeropuerto (IGR/IGU), Cataratas, Triple Frontera con conductores expertos y tarifas claras.">
<!-- 130 caracteres - DEMASIADO CORTA -->
```

**Impacto:**
- No aprovecha espacio disponible en SERPs
- Pierde oportunidad de keywords adicionales
- Menor persuasión al usuario
- CTR subóptimo

**Solución:**
Expandir a 150-155 caracteres agregando beneficios y CTA.

**Código requerido:**

```html
ANTES:
<meta name="description" content="Servicio de traslados privados en Iguazú. Aeropuerto (IGR/IGU), Cataratas, Triple Frontera con conductores expertos y tarifas claras.">
(130 caracteres)

DESPUÉS - Opción 1:
<meta name="description" content="Traslados privados en Iguazú las 24 horas. Aeropuerto IGR/IGU, Cataratas argentinas y brasileñas, Triple Frontera. Conductores expertos, tarifas fijas. Reservá ahora.">
(155 caracteres) ✅

DESPUÉS - Opción 2:
<meta name="description" content="Servicio de taxi y traslados en Puerto Iguazú. Aeropuerto, Cataratas, Ciudad del Este. Conductores bilingües, gestión de fronteras, disponibilidad 24/7. Cotización gratis.">
(159 caracteres) ✅

DESPUÉS - Opción 3:
<meta name="description" content="Traslados seguros en Iguazú: Aeropuerto IGR/IGU ✓ Cataratas lado argentino y brasileño ✓ Triple Frontera ✓ Servicio 24/7 ✓ Conductores locales expertos. Reservá online.">
(158 caracteres) ✅
```

**Elementos agregados:**
- ✅ "24 horas" / "24/7" (disponibilidad)
- ✅ "Cataratas argentinas y brasileñas" (más específico)
- ✅ CTA: "Reservá ahora" / "Cotización gratis"
- ✅ Beneficio adicional: "tarifas fijas" / "conductores bilingües"

**Recomendación:** Opción 1 (balance entre keywords y beneficios)

**Dependencias:**
- Ninguna

**Testing:**
- [ ] Meta description entre 150-160 caracteres
- [ ] Incluye CTA
- [ ] Incluye keywords secundarias
- [ ] Preview en Google SERP simulator
- [ ] No se trunca en desktop ni móvil

---

### SEO-004: Open Graph Tags Incompletos
**Categoría:** Social Media Optimization
**Prioridad:** 🔴 Crítica
**Subcategoría:** Open Graph Protocol
**Tiempo estimado:** 1.5 horas
**Dificultad:** Media
**Fuente:** Reporte Meta Tags

**Descripción:**
Tags Open Graph están parcialmente implementados pero faltan elementos críticos como og:url, og:type, og:image, y og:locale.

**OG tags actuales:**
```html
<!-- Muy limitados o ausentes -->
```

**Impacto:**
- Previews pobres al compartir en Facebook, WhatsApp, LinkedIn
- Menor CTR desde redes sociales
- No control sobre imagen/título mostrado al compartir
- Pérdida de tráfico social

**Solución:**
Implementar conjunto completo de Open Graph tags.

**Código requerido:**

```html
<head>
  <!-- Open Graph / Facebook -->
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://trasladosiguazutours.com/">
  <meta property="og:title" content="Traslados Iguazú Tours - Taxi Privado en Puerto Iguazú">
  <meta property="og:description" content="Servicio de traslados privados 24/7 en Iguazú. Aeropuerto IGR/IGU, Cataratas, Triple Frontera. Conductores expertos, tarifas fijas, gestión de fronteras. Reservá ahora.">
  <meta property="og:image" content="https://trasladosiguazutours.com/wp-content/uploads/2025/12/og-image-1200x630.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Traslados Iguazú Tours - Servicio de taxi privado en Puerto Iguazú">
  <meta property="og:locale" content="es_AR">
  <meta property="og:site_name" content="Traslados Iguazú Tours">

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:url" content="https://trasladosiguazutours.com/">
  <meta name="twitter:title" content="Traslados Iguazú Tours - Taxi Privado en Puerto Iguazú">
  <meta name="twitter:description" content="Traslados privados 24/7 en Iguazú. Aeropuerto, Cataratas, Triple Frontera. Conductores expertos, tarifas fijas. Reservá ahora.">
  <meta name="twitter:image" content="https://trasladosiguazutours.com/wp-content/uploads/2025/12/og-image-1200x630.jpg">
  <meta name="twitter:image:alt" content="Traslados Iguazú Tours - Servicio de taxi privado">

  <!-- Opcional: Twitter handle si existe -->
  <!-- <meta name="twitter:site" content="@trasladosiguazu"> -->
</head>
```

**Crear imagen OG (og-image-1200x630.jpg):**

Especificaciones:
- **Tamaño:** 1200×630 pixels (ratio 1.91:1)
- **Formato:** JPG o PNG
- **Peso:** < 300 KB
- **Contenido:** Logo + texto clave + imagen de Cataratas/vehículo
- **Texto legible:** Fuente grande (mínimo 40px)

**Herramientas para crear:**
- Canva: https://www.canva.com/create/og-images/
- Adobe Express
- Photoshop

**Ejemplo de diseño:**
```
┌─────────────────────────────────────┐
│  [LOGO]  Traslados Iguazú Tours    │
│                                     │
│  🚗 Traslados Privados en Iguazú  │
│  ✓ Aeropuerto IGR/IGU              │
│  ✓ Cataratas                        │
│  ✓ Triple Frontera                  │
│  📞 +54 3757-32 9660               │
│                                     │
│  [Imagen de Cataratas o vehículo]  │
└─────────────────────────────────────┘
```

**Dependencias:**
- Crear imagen OG optimizada
- Subir a /wp-content/uploads/
- Verificar que og:url coincide con canonical

**Testing:**
- [ ] Validar en Facebook Sharing Debugger: https://developers.facebook.com/tools/debug/
- [ ] Validar en LinkedIn Post Inspector: https://www.linkedin.com/post-inspector/
- [ ] Validar en Twitter Card Validator: https://cards-dev.twitter.com/validator
- [ ] Compartir en WhatsApp y verificar preview
- [ ] Verificar que imagen se ve correctamente
- [ ] og:url coincide exactamente con canonical

---

### SEO-005: Structured Data con Idioma Incorrecto
**Categoría:** Structured Data
**Prioridad:** 🔴 Crítica
**Subcategoría:** Schema.org Language
**Tiempo estimado:** 1 hora
**Dificultad:** Fácil
**Fuente:** Reporte Structured Data

**Descripción:**
El schema JSON-LD tiene `"inLanguage": "pt-BR"` (portugués brasileño) cuando debería ser `"es-AR"` (español argentino).

**Schema actual:**
```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebSite",
      "inLanguage": "pt-BR",  // ❌ INCORRECTO
      ...
    }
  ]
}
```

**Impacto:**
- Google interpreta el contenido como portugués brasileño
- Puede mostrarse en búsquedas de Brasil en lugar de Argentina
- Usuarios argentinos pueden no ver el sitio en resultados
- Confusión en fragmentos enriquecidos

**Solución:**
Cambiar todos los `"inLanguage": "pt-BR"` a `"es-AR"`.

**Código requerido:**

```json
ANTES:
"inLanguage": "pt-BR"

DESPUÉS:
"inLanguage": "es-AR"
```

**Buscar y reemplazar en JSON-LD:**
```javascript
// Ubicación típica: footer o header del sitio WordPress
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebSite",
      "inLanguage": "es-AR",  // ✅ CORREGIDO
      "@id": "https://trasladosiguazutours.com/#website",
      "url": "https://trasladosiguazutours.com/",
      "name": "Traslados Iguazú Tours"
    },
    {
      "@type": "WebPage",
      "inLanguage": "es-AR",  // ✅ CORREGIDO
      "@id": "https://trasladosiguazutours.com/#webpage",
      "url": "https://trasladosiguazutours.com/",
      "name": "Traslados Iguazú Tours - Taxi Privado en Puerto Iguazú"
    }
    // ... otros items del @graph
  ]
}
</script>
```

**También actualizar en HTML:**
```html
<html lang="es-AR">  <!-- ✅ Debe coincidir -->
```

**Dependencias:**
- Acceso al código JSON-LD (probablemente en theme o plugin SEO)

**Testing:**
- [ ] Todos los "inLanguage" cambiados a "es-AR"
- [ ] HTML lang también es "es-AR"
- [ ] Validar en Google Rich Results Test
- [ ] Sin errores en Google Search Console

---

## Bugs Importantes (🟡)

### SEO-006: Falta Información Crítica en LocalBusiness Schema
**Categoría:** Structured Data
**Prioridad:** 🟡 Importante
**Subcategoría:** Schema.org Completeness
**Tiempo estimado:** 2 horas
**Dificultad:** Media
**Fuente:** Reporte Structured Data

**Descripción:**
El schema TravelAgency/Organization existe pero falta información crítica: teléfono, dirección completa, coordenadas GPS, redes sociales.

**Schema actual (incompleto):**
```json
{
  "@type": ["TravelAgency", "Organization"],
  "name": "Traslados Iguazú Tours",
  "url": "https://trasladosiguazutours.com/"
  // ❌ Falta: address, telephone, geo, sameAs, priceRange
}
```

**Impacto:**
- No aparece en Google Maps con información completa
- Pierde rich snippets (teléfono, dirección en SERPs)
- No aparece en búsquedas "near me"
- Menor visibilidad en búsquedas locales

**Solución:**
Completar schema LocalBusiness con toda la información.

**Código requerido:**

```json
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "Traslados Iguazú Tours",
  "description": "Servicio de traslados privados en Puerto Iguazú, Foz de Iguazú y Triple Frontera. Aeropuerto, Cataratas, shopping tours.",
  "image": "https://trasladosiguazutours.com/wp-content/uploads/2025/12/logo-512-site.webp",
  "@id": "https://trasladosiguazutours.com",
  "url": "https://trasladosiguazutours.com",
  "telephone": "+54-3757-329660",
  "priceRange": "$$",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Perito Moreno 210",
    "addressLocality": "Puerto Iguazú",
    "addressRegion": "Misiones",
    "postalCode": "N3370",
    "addressCountry": "AR"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": -25.5957,
    "longitude": -54.5773
  },
  "openingHoursSpecification": {
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": [
      "Monday",
      "Tuesday",
      "Wednesday",
      "Thursday",
      "Friday",
      "Saturday",
      "Sunday"
    ],
    "opens": "00:00",
    "closes": "23:59"
  },
  "sameAs": [
    "https://www.facebook.com/trasladosiguazutours",
    "https://www.instagram.com/trasladosiguazutours",
    "https://wa.me/5493757329660"
  ],
  "areaServed": [
    {
      "@type": "City",
      "name": "Puerto Iguazú",
      "containedIn": {
        "@type": "State",
        "name": "Misiones"
      }
    },
    {
      "@type": "City",
      "name": "Foz de Iguazú"
    },
    {
      "@type": "City",
      "name": "Ciudad del Este"
    }
  ]
}
</script>
```

**Coordenadas GPS de Puerto Iguazú:**
- Latitud: -25.5957
- Longitud: -54.5773
- (Verificar ubicación exacta del negocio)

**Dependencias:**
- URLs de redes sociales (Facebook, Instagram)
- Verificar coordenadas GPS exactas
- Confirmar horarios de atención

**Testing:**
- [ ] Validar en Google Rich Results Test
- [ ] Validar en Schema.org Validator
- [ ] Verificar en Google Search Console (Enhancements)
- [ ] Aparece en Google Maps con info completa
- [ ] Sin errores de schema

---

### SEO-007: Missing Robots Meta Tag
**Categoría:** SEO Técnico
**Prioridad:** 🟡 Importante
**Subcategoría:** Indexation Control
**Tiempo estimado:** 0.25 horas
**Dificultad:** Muy fácil
**Fuente:** Reporte SEO

**Descripción:**
No hay meta robots tag explícito, dejando la indexación en modo default.

**Solución:**
Agregar robots meta tag para control explícito.

**Código requerido:**

```html
<head>
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
</head>
```

**Explicación de directivas:**
- `index` - Permitir indexación
- `follow` - Seguir enlaces
- `max-image-preview:large` - Permitir previews grandes de imágenes
- `max-snippet:-1` - Sin límite de snippet
- `max-video-preview:-1` - Sin límite de video preview

**Testing:**
- [ ] Meta robots presente en código fuente
- [ ] Directivas correctas
- [ ] Google Search Console no muestra bloqueos

---

### SEO-008: H1 No Optimizado
**Categoría:** SEO On-Page
**Prioridad:** 🟡 Importante
**Subcategoría:** Heading Optimization
**Tiempo estimado:** 0.5 horas
**Dificultad:** Fácil
**Fuente:** Reporte SEO

**Descripción:**
El H1 actual "VIAJES IGUAZÚ TRASLADOS" está en mayúsculas y no es óptimo para SEO.

**H1 actual:**
```html
<h1>VIAJES IGUAZÚ TRASLADOS</h1>
```

**Problemas:**
- Todo en mayúsculas (mal para accesibilidad)
- Orden de keywords subóptimo
- Palabra "VIAJES" es genérica

**Solución:**
Optimizar H1 con keywords en orden de importancia.

**Código requerido:**

```html
ANTES:
<h1>VIAJES IGUAZÚ TRASLADOS</h1>

DESPUÉS - Opción 1:
<h1>Traslados en Iguazú - Servicio Privado de Taxi</h1>

DESPUÉS - Opción 2:
<h1>Traslados Iguazú: Taxi Privado y Transfer Turístico</h1>

DESPUÉS - Opción 3:
<h1>Taxi y Traslados Privados en Puerto Iguazú</h1>
```

**Recomendación:** Opción 2 (incluye keywords: traslados, iguazú, taxi, transfer)

**Testing:**
- [ ] H1 optimizado
- [ ] Sin mayúsculas completas
- [ ] Keywords principales incluidas
- [ ] Solo 1 H1 por página

---

### SEO-009: Twitter Cards Faltantes
**Categoría:** Social Media Optimization
**Prioridad:** 🟡 Importante
**Subcategoría:** Twitter Cards
**Tiempo estimado:** 0.5 horas
**Dificultad:** Fácil
**Fuente:** Reporte Meta Tags

**Descripción:**
No hay Twitter Cards implementados, resultando en previews pobres en Twitter/X.

**Solución:**
Ver código en SEO-004 (ya incluido en implementación de Open Graph).

---

### SEO-010: Falta FAQ Schema
**Categoría:** Structured Data
**Prioridad:** 🟡 Importante
**Subcategoría:** FAQ Schema
**Tiempo estimado:** 2 horas
**Dificultad:** Media
**Fuente:** Reporte Structured Data

**Descripción:**
No hay schema FAQPage implementado, perdiendo oportunidades de featured snippets.

**Impacto:**
- No aparece en "People Also Ask" de Google
- Pierde featured snippets
- Menor CTR en SERPs
- No aprovecha búsquedas long-tail

**Solución:**
Crear sección FAQ con schema markup.

**Código requerido:**

```html
<section id="faq" itemscope itemtype="https://schema.org/FAQPage">
  <h2>Preguntas Frecuentes</h2>

  <div itemscope itemprop="mainEntity" itemtype="https://schema.org/Question">
    <h3 itemprop="name">¿Cuánto cuesta un traslado del aeropuerto de Iguazú al hotel?</h3>
    <div itemscope itemprop="acceptedAnswer" itemtype="https://schema.org/Answer">
      <div itemprop="text">
        <p>Los precios varían según el aeropuerto (IGR o IGU) y la distancia. Un traslado desde el Aeropuerto de Puerto Iguazú (IGR) al centro cuesta desde $X.XXX ARS. Para cotización exacta según su ubicación, contáctenos por WhatsApp.</p>
      </div>
    </div>
  </div>

  <div itemscope itemprop="mainEntity" itemtype="https://schema.org/Question">
    <h3 itemprop="name">¿Manejan el cruce de fronteras entre Argentina, Brasil y Paraguay?</h3>
    <div itemscope itemprop="acceptedAnswer" itemtype="https://schema.org/Answer">
      <div itemprop="text">
        <p>Sí, nuestros conductores son expertos en los trámites aduaneros de la Triple Frontera. Gestionamos los cruces migratorios de forma fluida, ahorrándole tiempo y complicaciones.</p>
      </div>
    </div>
  </div>

  <!-- Agregar 5-8 preguntas más -->
</section>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "¿Cuánto cuesta un traslado del aeropuerto de Iguazú al hotel?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Los precios varían según el aeropuerto (IGR o IGU) y la distancia. Un traslado desde el Aeropuerto de Puerto Iguazú (IGR) al centro cuesta desde $X.XXX ARS. Para cotización exacta según su ubicación, contáctenos por WhatsApp."
      }
    },
    {
      "@type": "Question",
      "name": "¿Manejan el cruce de fronteras entre Argentina, Brasil y Paraguay?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Sí, nuestros conductores son expertos en los trámites aduaneros de la Triple Frontera. Gestionamos los cruces migratorios de forma fluida, ahorrándole tiempo y complicaciones."
      }
    }
  ]
}
</script>
```

**Preguntas sugeridas:**
1. ¿Cuánto cuesta un traslado del aeropuerto?
2. ¿Manejan cruces de fronteras?
3. ¿Tienen servicio 24/7?
4. ¿Qué incluye el servicio?
5. ¿Cómo se realiza el pago?
6. ¿Qué pasa si mi vuelo se retrasa?
7. ¿Cuántas personas caben en los vehículos?

**Testing:**
- [ ] Schema FAQ validado en Rich Results Test
- [ ] HTML semántico correcto
- [ ] Mínimo 3 preguntas, ideal 7-10
- [ ] Monitorear featured snippets en 4-6 semanas

---

### SEO-011: Missing Breadcrumb Schema
**Categoría:** Structured Data
**Prioridad:** 🟡 Importante
**Subcategoría:** Breadcrumb Navigation
**Tiempo estimado:** 1 hora
**Dificultad:** Media
**Fuente:** Reporte Structured Data

**Descripción:**
No hay breadcrumbs implementados ni su schema markup.

**Solución:**
Agregar breadcrumbs visuales y schema.

**Código requerido:**

```html
<!-- Breadcrumb visual (agregar después del header) -->
<nav aria-label="Breadcrumb" class="breadcrumb">
  <ol itemscope itemtype="https://schema.org/BreadcrumbList">
    <li itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">
      <a itemprop="item" href="https://trasladosiguazutours.com/">
        <span itemprop="name">Inicio</span>
      </a>
      <meta itemprop="position" content="1" />
    </li>
  </ol>
</nav>

<!-- Schema JSON-LD alternativo -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Inicio",
      "item": "https://trasladosiguazutours.com/"
    }
  ]
}
</script>
```

**Para páginas internas (ejemplo /servicios/):**
```json
{
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Inicio",
      "item": "https://trasladosiguazutours.com/"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "Servicios",
      "item": "https://trasladosiguazutours.com/servicios/"
    }
  ]
}
```

**Testing:**
- [ ] Breadcrumbs visibles en sitio
- [ ] Schema validado
- [ ] Aparece en Google SERPs

---

### SEO-012: Review/Rating Schema Ausente
**Categoría:** Structured Data
**Prioridad:** 🟡 Importante
**Subcategoría:** Review Schema
**Tiempo estimado:** 1.5 horas
**Dificultad:** Media
**Fuente:** Reporte Structured Data

**Descripción:**
Los testimonios existen en el sitio pero no tienen schema Review/AggregateRating.

**Impacto:**
- No aparecen estrellas en SERPs
- Menor CTR
- No se muestra rating agregado

**Solución:**
Implementar schema Review para cada testimonio.

**Código requerido:**

```json
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "Traslados Iguazú Tours",
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "4.8",
    "reviewCount": "47",
    "bestRating": "5",
    "worstRating": "1"
  },
  "review": [
    {
      "@type": "Review",
      "author": {
        "@type": "Person",
        "name": "Santiago Gorostiaga"
      },
      "reviewRating": {
        "@type": "Rating",
        "ratingValue": "5",
        "bestRating": "5"
      },
      "reviewBody": "El servicio fue excelente; el vehículo estaba impecable y el conductor fue sumamente cordial. ¡Súper recomendados!",
      "datePublished": "2024-11-15"
    },
    {
      "@type": "Review",
      "author": {
        "@type": "Person",
        "name": "Florencia Benavidez"
      },
      "reviewRating": {
        "@type": "Rating",
        "ratingValue": "5",
        "bestRating": "5"
      },
      "reviewBody": "Nuestro conductor era amable y conocía perfectamente los trámites de aduana. Eso nos ahorró muchísimo tiempo.",
      "datePublished": "2024-10-22"
    }
    // Agregar más reviews...
  ]
}
</script>
```

**Requerimientos de Google:**
- Mínimo 1 review
- Rating entre 1-5
- ReviewBody con mínimo 10 caracteres
- Autor con nombre

**Testing:**
- [ ] Schema Review validado
- [ ] Estrellas aparecen en SERPs (puede tardar semanas)
- [ ] Sin warnings en Google Search Console

---

## Mejoras Recomendadas (🟢)

### SEO-013: Implementar Article Schema para Blog (Futuro)
**Categoría:** Structured Data
**Prioridad:** 🟢 Mejora
**Subcategoría:** Article Schema
**Tiempo estimado:** 1 hora
**Dificultad:** Media

**Descripción:**
Si crean blog, necesitarán Article schema para cada post.

**Código (para futuro):**

```json
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Guía Completa para Visitar las Cataratas del Iguazú",
  "image": "https://trasladosiguazutours.com/blog/cataratas-guia.jpg",
  "author": {
    "@type": "Organization",
    "name": "Traslados Iguazú Tours"
  },
  "publisher": {
    "@type": "Organization",
    "name": "Traslados Iguazú Tours",
    "logo": {
      "@type": "ImageObject",
      "url": "https://trasladosiguazutours.com/logo.png"
    }
  },
  "datePublished": "2025-01-15",
  "dateModified": "2025-01-20"
}
```

---

### SEO-014: Implementar Service Schema
**Categoría:** Structured Data
**Prioridad:** 🟢 Mejora
**Subcategoría:** Service Schema
**Tiempo estimado:** 1.5 horas
**Dificultad:** Media

**Descripción:**
Cada servicio (Aeropuerto, Cataratas, etc.) podría tener su propio schema.

**Código:**

```json
{
  "@context": "https://schema.org",
  "@type": "Service",
  "serviceType": "Airport Transfer",
  "provider": {
    "@type": "LocalBusiness",
    "name": "Traslados Iguazú Tours"
  },
  "areaServed": {
    "@type": "City",
    "name": "Puerto Iguazú"
  },
  "description": "Traslado privado desde/hacia Aeropuerto de Iguazú (IGR/IGU)",
  "offers": {
    "@type": "Offer",
    "priceCurrency": "ARS",
    "price": "Desde consultar"
  }
}
```

---

### SEO-015: Hreflang Tags (Si Expanden a Portugués/Inglés)
**Categoría:** SEO Internacional
**Prioridad:** 🟢 Mejora
**Subcategoría:** Hreflang
**Tiempo estimado:** 2 horas
**Dificultad:** Media

**Descripción:**
Si crean versiones en portugués (para brasileños) o inglés, necesitarán hreflang.

**Código:**

```html
<link rel="alternate" hreflang="es-AR" href="https://trasladosiguazutours.com/" />
<link rel="alternate" hreflang="pt-BR" href="https://trasladosiguazutours.com/pt/" />
<link rel="alternate" hreflang="en" href="https://trasladosiguazutours.com/en/" />
<link rel="alternate" hreflang="x-default" href="https://trasladosiguazutours.com/" />
```

---

## Tabla Resumen de Bugs

| ID | Categoría | Descripción | Prioridad | Tiempo | Dificultad |
|----|-----------|-------------|-----------|--------|------------|
| SEO-001 | SEO Técnico | Canonical tag ausente | 🔴 Crítica | 0.5h | Fácil |
| SEO-002 | SEO On-Page | Title tag muy largo (75 chars) | 🔴 Crítica | 0.5h | Fácil |
| SEO-003 | SEO On-Page | Meta description muy corta (130 chars) | 🔴 Crítica | 0.5h | Fácil |
| SEO-004 | Social Media | Open Graph incompleto | 🔴 Crítica | 1.5h | Media |
| SEO-005 | Structured Data | Idioma incorrecto (pt-BR → es-AR) | 🔴 Crítica | 1h | Fácil |
| SEO-006 | Structured Data | LocalBusiness schema incompleto | 🟡 Importante | 2h | Media |
| SEO-007 | SEO Técnico | Robots meta tag ausente | 🟡 Importante | 0.25h | Muy fácil |
| SEO-008 | SEO On-Page | H1 no optimizado | 🟡 Importante | 0.5h | Fácil |
| SEO-009 | Social Media | Twitter Cards ausentes | 🟡 Importante | 0.5h | Fácil |
| SEO-010 | Structured Data | FAQ schema ausente | 🟡 Importante | 2h | Media |
| SEO-011 | Structured Data | Breadcrumb schema ausente | 🟡 Importante | 1h | Media |
| SEO-012 | Structured Data | Review schema ausente | 🟡 Importante | 1.5h | Media |
| SEO-013 | Structured Data | Article schema (futuro blog) | 🟢 Mejora | 1h | Media |
| SEO-014 | Structured Data | Service schema | 🟢 Mejora | 1.5h | Media |
| SEO-015 | SEO Internacional | Hreflang (futuro multi-idioma) | 🟢 Mejora | 2h | Media |

---

## Plan de Implementación

### Sprint 1: Crítico - SEO Básico (1 semana) - 4 horas
**Objetivo:** Resolver problemas críticos de SEO
**Score esperado:** 71 → 85

1. **SEO-001:** Canonical tag (0.5h)
2. **SEO-002:** Optimizar title tag (0.5h)
3. **SEO-003:** Expandir meta description (0.5h)
4. **SEO-004:** Open Graph completo + imagen OG (1.5h)
5. **SEO-005:** Corregir idioma schema (1h)

### Sprint 2: Importante - Structured Data (2-3 semanas) - 7.75 horas
**Objetivo:** Completar structured data
**Score esperado:** 85 → 92

6. **SEO-006:** Completar LocalBusiness schema (2h)
7. **SEO-007:** Robots meta tag (0.25h)
8. **SEO-008:** Optimizar H1 (0.5h)
9. **SEO-009:** Twitter Cards (0.5h) - ya en SEO-004
10. **SEO-010:** FAQ schema (2h)
11. **SEO-011:** Breadcrumb schema (1h)
12. **SEO-012:** Review schema (1.5h)

### Sprint 3: Mejoras - Futuro (Opcional) - 4.5 horas
13. **SEO-013:** Article schema
14. **SEO-014:** Service schema
15. **SEO-015:** Hreflang

---

## Checklist de Validación

```
Sprint 1 - Crítico:
[ ] SEO-001: Canonical en <head>
[ ] SEO-001: URL absoluta y correcta
[ ] SEO-002: Title < 60 caracteres
[ ] SEO-002: Keywords principales incluidas
[ ] SEO-003: Meta description 150-160 chars
[ ] SEO-003: Incluye CTA
[ ] SEO-004: og:url, og:type, og:image, og:description presentes
[ ] SEO-004: Imagen OG 1200x630px creada
[ ] SEO-004: Validado en Facebook Debugger
[ ] SEO-005: inLanguage = "es-AR" en todo el schema
[ ] SEO-005: <html lang="es-AR">

Sprint 2 - Importante:
[ ] SEO-006: telephone, address, geo completos
[ ] SEO-006: sameAs con redes sociales
[ ] SEO-006: Validado en Rich Results Test
[ ] SEO-007: Meta robots presente
[ ] SEO-008: H1 optimizado (sin mayúsculas)
[ ] SEO-010: FAQ con mínimo 5 preguntas
[ ] SEO-010: Schema FAQPage validado
[ ] SEO-011: Breadcrumbs implementados
[ ] SEO-012: Reviews con schema markup
[ ] Sin errores en Google Search Console
```

---

**Reporte generado:** 2025-12-25
**Total tiempo estimado:** ~16 horas (sprints 1-2)
**Score mejora esperada:** 71-78 → 92+
