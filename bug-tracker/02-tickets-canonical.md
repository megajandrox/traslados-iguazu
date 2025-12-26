# Bug Tracker - Canonical URLs
**Sitio:** https://trasladosiguazutours.com
**Fuente:** 02-reporte-canonical-trasladosiguazutours.md
**Fecha:** 2025-12-23
**Score:** 20/100

---

## Resumen Ejecutivo

| Métrica | Valor |
|---------|-------|
| Total de bugs | 7 |
| 🔴 Críticos | 3 |
| 🟡 Importantes | 2 |
| 🟢 Mejoras | 2 |
| Tiempo estimado total | ~7.5 horas |

---

## Bugs Críticos (🔴)

### C-001: Canonical Tag Completamente Ausente
**Categoría:** SEO Técnico
**Prioridad:** 🔴 Crítica
**Subcategoría:** Canonical Missing
**Tiempo estimado:** 2 horas
**Dificultad:** Media

**Descripción:**
No existe `<link rel="canonical">` en ninguna página del sitio. Esto representa un riesgo crítico de contenido duplicado y dilución de PageRank.

**Impacto:**
- Google puede indexar múltiples variantes de la misma URL (con/sin www, con/sin slash, con parámetros UTM)
- Dilución de señales de ranking entre variantes
- Posible penalización por contenido duplicado
- Pérdida de control sobre qué URL mostrar en SERPs
- PageRank fragmentado entre variantes
- Competencia del sitio consigo mismo en resultados de búsqueda

**Solución:**
Implementar canonical tags en todas las páginas, comenzando por homepage.

**Código requerido:**

```html
<!-- Homepage -->
<link rel="canonical" href="https://trasladosiguazutours.com/">

<!-- Ejemplo para páginas internas -->
<link rel="canonical" href="https://trasladosiguazutours.com/traslados-aeropuerto/">
<link rel="canonical" href="https://trasladosiguazutours.com/traslados-cataratas/">
<link rel="canonical" href="https://trasladosiguazutours.com/contacto/">
```

**Si usa WordPress, implementar en header.php:**

```php
<?php
// Generar canonical URL automáticamente
$canonical_url = '';

if ( is_home() || is_front_page() ) {
    $canonical_url = home_url('/');
} elseif ( is_singular() ) {
    $canonical_url = get_permalink();
} elseif ( is_category() ) {
    $canonical_url = get_category_link( get_query_var('cat') );
} elseif ( is_tag() ) {
    $canonical_url = get_tag_link( get_query_var('tag_id') );
}

// Limpiar parámetros de tracking
$canonical_url = strtok($canonical_url, '?');

if ( !empty($canonical_url) ) : ?>
<link rel="canonical" href="<?php echo esc_url($canonical_url); ?>">
<?php endif; ?>
```

**Alternativa:** Instalar plugin SEO (Yoast SEO o Rank Math) que maneja canonicals automáticamente.

**Dependencias:**
- Ninguna (puede implementarse de inmediato)

**Testing:**
- [ ] Verificar que canonical aparece en código fuente (Ctrl+U)
- [ ] URL es absoluta (incluye https://)
- [ ] URL usa HTTPS, no HTTP
- [ ] No hay múltiples canonical tags
- [ ] Validar en Google Search Console después de 1 semana

---

### C-002: Open Graph URL Ausente
**Categoría:** Metadatos Sociales
**Prioridad:** 🔴 Crítica
**Subcategoría:** og:url Missing
**Tiempo estimado:** 1.5 horas
**Dificultad:** Fácil

**Descripción:**
No existe `<meta property="og:url">` en el sitio. Esto causa URLs inconsistentes al compartir en redes sociales.

**Impacto:**
- URLs inconsistentes al compartir en Facebook, LinkedIn, WhatsApp
- Métricas de compartición fragmentadas entre diferentes URLs
- Experiencia inconsistente para usuarios que comparten
- Facebook/LinkedIn pueden usar URLs con parámetros de tracking
- Menor control sobre cómo aparece el sitio en redes sociales

**Solución:**
Implementar og:url y asegurar que coincide exactamente con canonical.

**Código requerido:**

```html
<!-- DEBEN ser idénticos -->
<link rel="canonical" href="https://trasladosiguazutours.com/">
<meta property="og:url" content="https://trasladosiguazutours.com/">

<!-- Implementación completa recomendada -->
<meta property="og:type" content="website">
<meta property="og:url" content="https://trasladosiguazutours.com/">
<meta property="og:title" content="Traslados Iguazú Tours - Taxi Confiable en Puerto Iguazú">
<meta property="og:description" content="Servicio de traslados privados en Iguazú. Aeropuerto (IGR/IGU), Cataratas, Triple Frontera. Conductores expertos, tarifas claras, servicio 24/7.">
<meta property="og:image" content="https://trasladosiguazutours.com/wp-content/uploads/2025/12/og-image.jpg">
<meta property="og:locale" content="es_AR">
<meta property="og:site_name" content="Traslados Iguazú Tours">
```

**Dependencias:**
- Requiere C-001 (canonical tag) implementado primero
- Requiere crear imagen og:image (1200x630px recomendado)

**Testing:**
- [ ] og:url coincide exactamente con canonical
- [ ] Validar en Facebook Sharing Debugger: https://developers.facebook.com/tools/debug/
- [ ] Validar en LinkedIn Post Inspector: https://www.linkedin.com/post-inspector/
- [ ] Compartir en WhatsApp y verificar preview
- [ ] Verificar que URL en preview no incluye parámetros UTM

---

### C-003: Redirecciones 301 No Configuradas
**Categoría:** Configuración Servidor
**Prioridad:** 🔴 Crítica
**Subcategoría:** Redirects Missing
**Tiempo estimado:** 1 hora
**Dificultad:** Media

**Descripción:**
El sitio puede ser accesible a través de múltiples variantes de dominio/protocolo sin redirecciones apropiadas.

**Variantes posibles:**
- `http://trasladosiguazutours.com/`
- `http://www.trasladosiguazutours.com/`
- `https://www.trasladosiguazutours.com/`
- `https://trasladosiguazutours.com` (sin trailing slash)

**Impacto:**
- Contenido duplicado indexado por Google
- Dilución de PageRank entre múltiples versiones
- Fragmentación de métricas en Analytics
- Backlinks distribuidos entre variantes en lugar de consolidados
- Confusión en branding (versión con/sin www)

**Solución:**
Configurar redirecciones 301 para consolidar todas las variantes en la versión canónica preferida.

**Código requerido (.htaccess para Apache):**

```apache
# Force HTTPS
RewriteEngine On
RewriteCond %{HTTPS} off
RewriteRule ^(.*)$ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]

# Force non-www (versión recomendada según sitio actual)
RewriteCond %{HTTP_HOST} ^www\.trasladosiguazutours\.com [NC]
RewriteRule ^(.*)$ https://trasladosiguazutours.com/$1 [L,R=301]

# Force trailing slash on homepage
RewriteCond %{REQUEST_URI} ^/$
RewriteCond %{REQUEST_URI} !(.*)/$
RewriteRule ^(.*)$ https://trasladosiguazutours.com/ [L,R=301]
```

**Para Nginx:**

```nginx
# Force HTTPS
server {
    listen 80;
    server_name trasladosiguazutours.com www.trasladosiguazutours.com;
    return 301 https://trasladosiguazutours.com$request_uri;
}

# Force non-www
server {
    listen 443 ssl;
    server_name www.trasladosiguazutours.com;
    return 301 https://trasladosiguazutours.com$request_uri;
}
```

**Dependencias:**
- Acceso a configuración del servidor o .htaccess
- Certificado SSL válido instalado

**Testing:**
- [ ] Verificar http:// redirige a https://
- [ ] Verificar www redirige a non-www (o viceversa según preferencia)
- [ ] Verificar código de respuesta es 301 (no 302)
- [ ] Usar herramienta: https://httpstatus.io
- [ ] Verificar en Google Search Console después de 2 semanas

---

## Bugs Importantes (🟡)

### C-004: Configuración Google Search Console Faltante
**Categoría:** Herramientas SEO
**Prioridad:** 🟡 Importante
**Subcategoría:** GSC Configuration
**Tiempo estimado:** 1.5 horas
**Dificultad:** Fácil

**Descripción:**
Google Search Console no está configurado o no tiene parámetros de URL ignorados, lo que puede resultar en indexación de URLs con parámetros de tracking.

**Impacto:**
- URLs con parámetros UTM pueden indexarse por separado
- Fragmentación de métricas de rendimiento
- Dificultad para monitorear canonicals correctamente
- No se pueden detectar problemas de indexación tempranamente
- Falta de datos sobre cómo Google ve el sitio

**Solución:**
Configurar Google Search Console y establecer parámetros de URL a ignorar.

**Pasos de implementación:**

1. **Verificar propiedad del sitio:**
   - Ir a https://search.google.com/search-console
   - Agregar propiedad: `https://trasladosiguazutours.com`
   - Método recomendado: HTML tag o DNS verification

2. **Enviar sitemap.xml:**
   - Crear sitemap: `https://trasladosiguazutours.com/sitemap.xml`
   - GSC → Sitemaps → Add new sitemap

3. **Configurar parámetros de URL (legacy interface):**
   - Parámetros a ignorar:
     - `utm_source` (tracking)
     - `utm_medium` (tracking)
     - `utm_campaign` (tracking)
     - `utm_content` (tracking)
     - `utm_term` (tracking)
     - `ref` (referral)
     - `fbclid` (Facebook click ID)
     - `gclid` (Google Ads click ID)

**Dependencias:**
- Cuenta de Google
- Acceso al código HTML del sitio o DNS

**Testing:**
- [ ] Sitio verificado en GSC
- [ ] Sitemap enviado y aceptado
- [ ] Coverage report muestra páginas indexadas
- [ ] URL Inspection tool funciona correctamente
- [ ] Revisar mensajes y errores semanalmente

---

### C-005: Query String Handling Sin Implementar
**Categoría:** SEO Técnico
**Prioridad:** 🟡 Importante
**Subcategoría:** URL Parameters
**Tiempo estimado:** 0.5 horas
**Dificultad:** Fácil

**Descripción:**
Las URLs con parámetros de tracking no están siendo manejadas correctamente por canonical tags, lo que puede llevar a indexación de múltiples versiones.

**URLs problemáticas potenciales:**
```
https://trasladosiguazutours.com/?utm_source=facebook
https://trasladosiguazutours.com/?utm_campaign=verano
https://trasladosiguazutours.com/?ref=instagram
https://trasladosiguazutours.com/?fbclid=ABC123
```

**Impacto:**
- Cada URL con parámetros podría indexarse como página separada
- Fragmentación de métricas de Analytics
- Dilución de señales de ranking
- Dificulta tracking de performance real de la página

**Solución:**
Asegurar que canonical siempre apunta a URL limpia sin parámetros.

**Código requerido (WordPress):**

```php
<?php
// En header.php
$canonical_url = get_permalink();
// Remover todos los query parameters
$canonical_url = strtok($canonical_url, '?');
?>
<link rel="canonical" href="<?php echo esc_url($canonical_url); ?>">
```

**Código requerido (HTML estático):**

```html
<!-- Siempre usar URL limpia, sin parámetros -->
<link rel="canonical" href="https://trasladosiguazutours.com/">

<!-- NO hacer esto -->
<!-- <link rel="canonical" href="https://trasladosiguazutours.com/?utm_source=facebook"> -->
```

**Dependencias:**
- Requiere C-001 (canonical tag) implementado
- Requiere C-004 (GSC configurado) para parámetros ignorados

**Testing:**
- [ ] Visitar URL con parámetros: `https://trasladosiguazutours.com/?utm_source=test`
- [ ] Verificar que canonical en código fuente NO incluye parámetros
- [ ] Canonical debe ser: `https://trasladosiguazutours.com/`
- [ ] Repetir con diferentes parámetros (fbclid, gclid, ref)
- [ ] Monitorear en GSC que URLs con parámetros no se indexan

---

## Mejoras Recomendadas (🟢)

### C-006: Twitter Cards Implementation
**Categoría:** Metadatos Sociales
**Prioridad:** 🟢 Mejora
**Subcategoría:** Twitter Cards
**Tiempo estimado:** 0.5 horas
**Dificultad:** Fácil

**Descripción:**
Twitter Cards no están implementados, lo que resulta en previews pobres al compartir en Twitter/X.

**Impacto:**
- Menor engagement en Twitter/X
- Previews genéricas sin control
- Pérdida de oportunidad de branding
- Menor CTR desde redes sociales

**Solución:**
Implementar Twitter Cards con URL consistente con canonical y og:url.

**Código requerido:**

```html
<!-- Twitter Card -->
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:url" content="https://trasladosiguazutours.com/">
<meta name="twitter:title" content="Traslados Iguazú Tours - Taxi Confiable en Puerto Iguazú">
<meta name="twitter:description" content="Servicio de traslados privados en Iguazú. Aeropuerto, Cataratas, Triple Frontera. 24/7.">
<meta name="twitter:image" content="https://trasladosiguazutours.com/wp-content/uploads/2025/12/og-image.jpg">

<!-- Opcional: Twitter handle del negocio -->
<meta name="twitter:site" content="@trasladosiguazu">
```

**Dependencias:**
- Requiere C-001 (canonical) y C-002 (og:url) implementados
- Misma imagen que og:image (1200x630px)

**Testing:**
- [ ] Validar en Twitter Card Validator: https://cards-dev.twitter.com/validator
- [ ] twitter:url coincide con canonical y og:url
- [ ] Compartir en Twitter/X y verificar preview
- [ ] Verificar imagen se muestra correctamente

---

### C-007: Hreflang para Multi-idioma (Futuro)
**Categoría:** SEO Internacional
**Prioridad:** 🟢 Mejora
**Subcategoría:** Hreflang
**Tiempo estimado:** 1 hora
**Dificultad:** Media

**Descripción:**
Si el sitio planea tener versiones en otros idiomas (portugués para turistas brasileños, inglés para internacionales), se necesitarán tags hreflang.

**Impacto:**
- Sin hreflang, Google puede no mostrar versión de idioma correcta
- Turistas brasileños pueden ver versión en español
- Turistas internacionales no ven versión en inglés
- Pérdida de conversiones por barrera de idioma

**Solución (para implementación futura):**

```html
<!-- Versión española (actual) -->
<link rel="canonical" href="https://trasladosiguazutours.com/">
<link rel="alternate" hreflang="es-AR" href="https://trasladosiguazutours.com/">
<link rel="alternate" hreflang="pt-BR" href="https://trasladosiguazutours.com/pt/">
<link rel="alternate" hreflang="en" href="https://trasladosiguazutours.com/en/">
<link rel="alternate" hreflang="x-default" href="https://trasladosiguazutours.com/">

<!-- Versión portuguesa (futura) -->
<link rel="canonical" href="https://trasladosiguazutours.com/pt/">
<link rel="alternate" hreflang="es-AR" href="https://trasladosiguazutours.com/">
<link rel="alternate" hreflang="pt-BR" href="https://trasladosiguazutours.com/pt/">
<link rel="alternate" hreflang="en" href="https://trasladosiguazutours.com/en/">
<link rel="alternate" hreflang="x-default" href="https://trasladosiguazutours.com/">
```

**Notas importantes:**
- x-default debe apuntar a la versión para usuarios internacionales (generalmente español o inglés)
- Cada versión de idioma debe tener canonical propio
- Todas las versiones deben auto-referenciarse en hreflang

**Dependencias:**
- Contenido traducido a otros idiomas
- Estructura de URLs definida (/pt/, /en/, o subdominios)
- Canonical implementado en todas las versiones

**Testing:**
- [ ] Usar Google Search Console → International Targeting
- [ ] Verificar que no hay errores de hreflang
- [ ] Probar búsquedas desde Google Brasil (google.com.br)
- [ ] Verificar que versión correcta aparece según idioma/ubicación

---

## Tabla Resumen de Bugs

| ID | Categoría | Descripción | Prioridad | Tiempo | Dificultad |
|----|-----------|-------------|-----------|--------|------------|
| C-001 | SEO Técnico | Canonical tag ausente | 🔴 Crítica | 2h | Media |
| C-002 | Metadatos Sociales | og:url ausente | 🔴 Crítica | 1.5h | Fácil |
| C-003 | Configuración Servidor | Redirecciones 301 faltantes | 🔴 Crítica | 1h | Media |
| C-004 | Herramientas SEO | Google Search Console sin configurar | 🟡 Importante | 1.5h | Fácil |
| C-005 | SEO Técnico | Query string handling | 🟡 Importante | 0.5h | Fácil |
| C-006 | Metadatos Sociales | Twitter Cards faltantes | 🟢 Mejora | 0.5h | Fácil |
| C-007 | SEO Internacional | Hreflang para multi-idioma (futuro) | 🟢 Mejora | 1h | Media |

---

## Plan de Implementación

### Sprint 1: Urgente (Esta semana) - 4.5 horas
**Objetivo:** Resolver problemas críticos de canonical y redirecciones
**Score esperado:** 20 → 75

1. **C-001:** Implementar canonical tags (2h)
   - Homepage y top 5 páginas más importantes
   - Configurar en theme o plugin

2. **C-002:** Implementar og:url (1.5h)
   - Coincidir con canonical
   - Crear imagen OG si no existe

3. **C-003:** Configurar redirecciones 301 (1h)
   - HTTP → HTTPS
   - www → non-www (o viceversa)
   - Testing con httpstatus.io

**Entregables:**
- ✅ Canonical tag en todas las páginas
- ✅ og:url implementado
- ✅ Redirecciones 301 funcionando
- ✅ Documentación de cambios

### Sprint 2: Importante (Este mes) - 2 horas
**Objetivo:** Configurar herramientas de monitoreo y optimización
**Score esperado:** 75 → 85

4. **C-004:** Configurar Google Search Console (1.5h)
   - Verificar propiedad
   - Enviar sitemap
   - Configurar parámetros a ignorar

5. **C-005:** Implementar query string handling (0.5h)
   - Verificar canonical limpia parámetros
   - Testing con URLs de tracking

**Entregables:**
- ✅ GSC verificado y configurado
- ✅ Sitemap enviado
- ✅ Parámetros UTM manejados correctamente

### Sprint 3: Mejoras (Próximos 2-3 meses) - 1.5 horas
**Objetivo:** Optimizar presencia en redes sociales
**Score esperado:** 85 → 95

6. **C-006:** Implementar Twitter Cards (0.5h)
7. **C-007:** Evaluar necesidad de hreflang (1h)
   - Analizar audiencia internacional
   - Decidir idiomas a soportar
   - Planificar estructura de URLs

**Entregables:**
- ✅ Twitter Cards implementados
- ✅ Estrategia multi-idioma definida (si aplica)
- ✅ Roadmap de internacionalización

---

## Impacto Estimado Post-Implementación

### Semana 1-2 (Post Sprint 1):
- ✅ Google detecta canonical tags
- ✅ Search Console muestra canonical especificado
- ✅ Redirecciones consolidando tráfico

### Mes 1 (Post Sprint 2):
- ✅ Consolidación de señales de ranking
- ✅ Indexación consistente de versión preferida
- ⚠️ Posible fluctuación temporal de rankings (normal durante consolidación)
- ✅ Métricas unificadas en Analytics

### Mes 2-3 (Post Sprint 3):
- ✅ Estabilización de rankings
- ✅ Mejora de autoridad de página consolidada
- ✅ Mejor engagement en redes sociales
- ✅ CTR mejorado en comparticiones

### Mejoras cuantificables esperadas:
- **Rankings:** +5-15 posiciones en keywords principales
- **Tráfico consolidado:** +20-30% (tráfico unificado vs fragmentado)
- **CTR en SERPs:** +10-15% (URL consistente y limpia)
- **Comparticiones sociales:** +25% engagement con OG tags
- **Bounce rate:** -5-10% (mejor experiencia de URLs limpias)

---

## Herramientas de Validación

### Durante implementación:
- **View Source:** Ctrl+U → Buscar "canonical"
- **DevTools:** F12 → Elements → `<head>` → Verificar tags
- **httpstatus.io:** Verificar redirecciones 301

### Post implementación:
- **Google Search Console:** Coverage, URL Inspection
- **Facebook Sharing Debugger:** https://developers.facebook.com/tools/debug/
- **LinkedIn Post Inspector:** https://www.linkedin.com/post-inspector/
- **Twitter Card Validator:** https://cards-dev.twitter.com/validator
- **Screaming Frog:** Crawl completo para verificar canonicals en escala

### Monitoreo continuo:
- **GSC semanal:** Verificar errores de indexación
- **Analytics mensual:** Verificar consolidación de métricas
- **SERP tracking:** Monitorear posiciones de keywords principales

---

## Checklist de Validación Final

```
Sprint 1 - Urgente:
[ ] C-001: Canonical tag presente en <head> de todas las páginas
[ ] C-001: URL canónica es absoluta (incluye https://)
[ ] C-001: No hay múltiples canonical tags
[ ] C-002: og:url coincide exactamente con canonical
[ ] C-002: Imagen OG creada y optimizada (1200x630px)
[ ] C-003: Redirección HTTP → HTTPS funciona (código 301)
[ ] C-003: Redirección www → non-www funciona (código 301)
[ ] C-003: Trailing slash en homepage consistente

Sprint 2 - Importante:
[ ] C-004: Propiedad verificada en Google Search Console
[ ] C-004: Sitemap.xml enviado y aceptado
[ ] C-004: Parámetros UTM configurados para ignorar
[ ] C-004: Coverage report muestra indexación correcta
[ ] C-005: Canonical limpia parámetros de tracking (testing con ?utm_source=test)
[ ] C-005: URLs con parámetros no se indexan (verificar en GSC después de 2 semanas)

Sprint 3 - Mejoras:
[ ] C-006: Twitter Cards validados en Card Validator
[ ] C-006: Preview en Twitter/X muestra contenido correcto
[ ] C-007: Evaluación de necesidad multi-idioma completada
[ ] C-007: Si aplica: estructura hreflang planificada

Validación final:
[ ] Todas las variantes de URL redirigen correctamente
[ ] Sitemap.xml solo incluye URLs canónicas
[ ] Google Search Console no muestra errores de canonical
[ ] Métricas en Analytics están consolidadas (no fragmentadas)
[ ] Compartir en redes sociales muestra previews consistentes
```

---

## Template GitHub Issue

```markdown
### [C-001] Canonical Tag Completamente Ausente

**Prioridad:** 🔴 Crítica
**Categoría:** SEO Técnico
**Tiempo estimado:** 2 horas

**Descripción:**
No existe `<link rel="canonical">` en ninguna página del sitio.

**Impacto:**
- Google puede indexar múltiples variantes de la misma URL
- Dilución de señales de ranking entre variantes
- Riesgo de penalización por contenido duplicado

**Tareas:**
- [ ] Implementar canonical en homepage: `https://trasladosiguazutours.com/`
- [ ] Implementar canonical en top 5 páginas internas
- [ ] Si WordPress: agregar código en header.php o usar plugin SEO
- [ ] Verificar en código fuente (Ctrl+U)
- [ ] Validar en Google Search Console (después de 1 semana)

**Solución:**
```html
<link rel="canonical" href="https://trasladosiguazutours.com/">
```

**Referencias:**
- Google Canonical URLs: https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
- Reporte completo: bug-tracker/02-tickets-canonical.md

**Labels:** `seo`, `critical`, `canonical`, `sprint-1`
```

---

**Reporte generado:** 2025-12-25
**Basado en:** 02-reporte-canonical-trasladosiguazutours.md
**Total tiempo estimado:** ~7.5 horas
**Score mejora esperada:** 20 → 95 (después de 3 sprints)
