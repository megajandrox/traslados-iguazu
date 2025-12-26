# Bug Tracker Consolidado - Performance (Lighthouse, Page Speed, Resources)
**Sitio:** https://trasladosiguazutours.com
**Fuentes:**
- 06-reporte-lighthouse-trasladosiguazutours.md
- 08-reporte-page-speed-trasladosiguazutours.md (Score: 71/100)
- 09-reporte-resource-analyzer-trasladosiguazutours.md (Score: 68/100)
**Fecha:** 2025-12-23

---

## Resumen Ejecutivo

| Métrica | Valor |
|---------|-------|
| Total de bugs | 12 |
| 🔴 Críticos | 4 |
| 🟡 Importantes | 5 |
| 🟢 Mejoras | 3 |
| Tiempo estimado total | ~18-22 horas |

**Problemas principales detectados:**
- Peso de página: ~3.8 MB (objetivo: < 1.5 MB)
- 65 HTTP requests (objetivo: < 50)
- Imágenes sin lazy loading (3-5 MB carga inicial)
- CSS/JS sin minificar
- Recursos sin compresión Gzip/Brotli
- LCP > 4 segundos (objetivo: < 2.5s)
- CLS alto por imágenes sin dimensiones

---

## Bugs Críticos (🔴)

### PERF-001: Imágenes Sin Lazy Loading (Carga Inicial 3-5 MB)
**Categoría:** Performance - Images
**Prioridad:** 🔴 Crítica
**Subcategoría:** Lazy Loading
**Tiempo estimado:** 1.5 horas
**Dificultad:** Muy fácil
**Fuente:** Page Speed + Resource Analyzer

**Descripción:**
24 imágenes de galería (below the fold) cargan inmediatamente, agregando 3-5 MB innecesarios a la carga inicial.

**Impacto:**
- LCP (Largest Contentful Paint) > 4 segundos
- FCP (First Contentful Paint) retrasado
- Time to Interactive alto
- Desperdicio de datos móviles
- Experiencia pobre en conexiones lentas
- Penalización en Core Web Vitals

**Solución:**
Implementar `loading="lazy"` en todas las imágenes below the fold.

**Código requerido:**

```html
<!-- IMÁGENES BELOW THE FOLD (galería, testimonios) -->
<img src="iguazu-falls-rainbow.webp"
     alt="Arcoíris sobre las Cataratas del Iguazú"
     width="1200"
     height="800"
     loading="lazy">  <!-- ✅ AGREGAR ESTO -->

<!-- Repetir para todas las 24 imágenes de galería -->
```

**NO agregar lazy a:**
```html
<!-- Logo (above the fold) -->
<img src="logo.webp" alt="..." width="512" height="512">
<!-- SIN loading="lazy" ✅ -->

<!-- Hero image (above the fold) -->
<img src="hero.webp" alt="..." width="1920" height="1080">
<!-- SIN loading="lazy" ✅ -->
```

**Ahorro estimado:**
- Carga inicial: -3 a -5 MB (70-80% reducción)
- LCP: Mejora de 4s → 2-2.5s
- Lighthouse Performance: +20-25 puntos

**Dependencias:**
- Requiere width/height en imágenes (IMG-002)

**Testing:**
- [ ] 24 imágenes galería tienen loading="lazy"
- [ ] Logo y hero NO tienen lazy
- [ ] Network tab muestra imágenes cargan al scroll
- [ ] LCP < 2.5s en PageSpeed Insights
- [ ] Probar en conexión 3G

---

### PERF-002: CSS y JavaScript Sin Minificar
**Categoría:** Performance - Resources
**Prioridad:** 🔴 Crítica
**Subcategoría:** Minification
**Tiempo estimado:** 2 horas
**Dificultad:** Media
**Fuente:** Resource Analyzer

**Descripción:**
Archivos CSS (~120 KB) y JavaScript (~450 KB) no están minificados, desperdiciando ancho de banda.

**Archivos detectados sin minificar:**
- style.css (~80 KB) → debería ser ~50 KB minificado
- custom.css (~40 KB) → debería ser ~25 KB
- scripts.js (~200 KB) → debería ser ~130 KB
- elementor.js (~150 KB) → debería ser ~100 KB
- otros JS (~100 KB) → debería ser ~65 KB

**Impacto:**
- ~170 KB adicionales innecesarios
- Tiempo de descarga más lento
- Parsing más lento
- Time to Interactive retrasado

**Solución:**
Minificar todos los archivos CSS y JS.

**Herramientas para minificar:**

**1. Plugins WordPress:**
```
- Autoptimize (gratis)
- WP Rocket (premium, recomendado)
- W3 Total Cache (gratis)
- Fast Velocity Minify (gratis)
```

**2. Configuración Autoptimize (recomendado):**
```
Settings → Autoptimize:
[✓] Optimize JavaScript Code
[✓] Aggregate JS-files
[✓] Optimize CSS Code
[✓] Aggregate CSS-files
[✓] Inline and Defer CSS
[✓] Remove Google Fonts
[ ] Optimize HTML Code (opcional)
```

**3. Manual (si no usan WordPress):**

```bash
# Instalar herramientas
npm install -g uglify-js csso-cli

# Minificar CSS
csso style.css -o style.min.css

# Minificar JS
uglifyjs script.js -o script.min.js -c -m
```

**4. Actualizar referencias:**
```html
ANTES:
<link rel="stylesheet" href="style.css">
<script src="script.js"></script>

DESPUÉS:
<link rel="stylesheet" href="style.min.css">
<script src="script.min.js"></script>
```

**Ahorro estimado:**
- CSS: ~120 KB → ~75 KB (-37.5%)
- JS: ~450 KB → ~295 KB (-34.4%)
- **Total: ~200 KB ahorro** (ancho de banda)

**Dependencias:**
- Acceso a configuración WordPress o archivos
- Backup antes de minificar

**Testing:**
- [ ] Archivos CSS minificados
- [ ] Archivos JS minificados
- [ ] Sitio funciona correctamente después de minificar
- [ ] PageSpeed Insights no muestra warning de minificación
- [ ] Tamaño de recursos reducido ~35%

---

### PERF-003: Recursos Sin Compresión Gzip/Brotli
**Categoría:** Performance - Compression
**Prioridad:** 🔴 Crítica
**Subcategoría:** Server Configuration
**Tiempo estimado:** 1 hora
**Dificultad:** Media
**Fuente:** Page Speed Analyzer

**Descripción:**
Archivos CSS, JS y HTML no están siendo comprimidos con Gzip o Brotli en el servidor.

**Impacto:**
- Transferencia de datos 60-70% mayor de lo necesario
- Tiempo de descarga significativamente más lento
- Especialmente crítico en móviles
- ~1-2 MB adicionales en transferencia

**Solución:**
Habilitar compresión Gzip/Brotli en servidor.

**Configuración Apache (.htaccess):**

```apache
# Habilitar compresión Gzip
<IfModule mod_deflate.c>
  # Comprimir HTML, CSS, JavaScript, Text, XML y fuentes
  AddOutputFilterByType DEFLATE application/javascript
  AddOutputFilterByType DEFLATE application/rss+xml
  AddOutputFilterByType DEFLATE application/vnd.ms-fontobject
  AddOutputFilterByType DEFLATE application/x-font
  AddOutputFilterByType DEFLATE application/x-font-opentype
  AddOutputFilterByType DEFLATE application/x-font-otf
  AddOutputFilterByType DEFLATE application/x-font-truetype
  AddOutputFilterByType DEFLATE application/x-font-ttf
  AddOutputFilterByType DEFLATE application/x-javascript
  AddOutputFilterByType DEFLATE application/xhtml+xml
  AddOutputFilterByType DEFLATE application/xml
  AddOutputFilterByType DEFLATE font/opentype
  AddOutputFilterByType DEFLATE font/otf
  AddOutputFilterByType DEFLATE font/ttf
  AddOutputFilterByType DEFLATE image/svg+xml
  AddOutputFilterByType DEFLATE image/x-icon
  AddOutputFilterByType DEFLATE text/css
  AddOutputFilterByType DEFLATE text/html
  AddOutputFilterByType DEFLATE text/javascript
  AddOutputFilterByType DEFLATE text/plain
  AddOutputFilterByType DEFLATE text/xml

  # Remover browser bugs (solo necesario para navegadores muy antiguos)
  BrowserMatch ^Mozilla/4 gzip-only-text/html
  BrowserMatch ^Mozilla/4\.0[678] no-gzip
  BrowserMatch \bMSIE !no-gzip !gzip-only-text/html
  Header append Vary User-Agent
</IfModule>
```

**Configuración Nginx:**

```nginx
# Gzip Settings
gzip on;
gzip_vary on;
gzip_proxied any;
gzip_comp_level 6;
gzip_types text/plain text/css text/xml text/javascript
           application/json application/javascript application/xml+rss
           application/rss+xml font/truetype font/opentype
           application/vnd.ms-fontobject image/svg+xml;
gzip_disable "msie6";

# Brotli (si está disponible)
brotli on;
brotli_comp_level 6;
brotli_types text/plain text/css text/xml text/javascript
             application/json application/javascript application/xml+rss;
```

**Verificación:**

```bash
# Verificar si está habilitado
curl -H "Accept-Encoding: gzip" -I https://trasladosiguazutours.com/

# Debe mostrar:
# Content-Encoding: gzip
```

**Ahorro estimado:**
- HTML: ~15 KB → ~5 KB (-67%)
- CSS: ~120 KB → ~25 KB (-79%)
- JS: ~450 KB → ~135 KB (-70%)
- **Total: ~1.2 MB → ~400 KB** (-66% transferencia)

**Dependencias:**
- Acceso a configuración del servidor
- mod_deflate habilitado en Apache
- gzip module en Nginx

**Testing:**
- [ ] Verificar con curl que Content-Encoding: gzip está presente
- [ ] Usar GTmetrix para verificar compresión
- [ ] PageSpeed Insights no muestra warning de compresión
- [ ] Network tab muestra tamaños comprimidos

---

### PERF-004: Imágenes JPG Sin Convertir a WebP (11 imágenes)
**Categoría:** Performance - Images
**Prioridad:** 🔴 Crítica
**Subcategoría:** Image Format
**Tiempo estimado:** 1.5 horas
**Dificultad:** Media
**Fuente:** Resource Analyzer

**Descripción:**
11 imágenes todavía en formato JPG que deberían estar en WebP (25-35% mejor compresión).

**Imágenes a convertir:**
1. cataratas-iguazu.jpg
2. catamaran-iguazu.jpg
3. ruinas-San-ignacio-1.jpg
4. san-ignacio-2.jpg
5. (7 imágenes más...)

**Impacto:**
- ~700-900 KB adicionales innecesarios
- Tiempo de carga más lento
- Peor performance en móviles

**Solución:**
Ver bug IMG-004 (ya documentado en bug tracker de imágenes).

**Ahorro estimado:**
- 11 imágenes JPG: ~2.5 MB → ~1.6 MB WebP
- **Ahorro: 900 KB (-36%)**

**Testing:**
- [ ] Todas las imágenes en WebP o SVG (logo)
- [ ] Calidad visual aceptable
- [ ] Lighthouse no muestra warning de formatos

---

## Bugs Importantes (🟡)

### PERF-005: Demasiados HTTP Requests (65 requests)
**Categoría:** Performance - Requests
**Prioridad:** 🟡 Importante
**Subcategoría:** Resource Consolidation
**Tiempo estimado:** 3 horas
**Dificultad:** Media
**Fuente:** Page Speed Analyzer

**Descripción:**
La página hace 65 HTTP requests, cuando el ideal es < 50 requests.

**Breakdown de requests:**
- HTML: 1
- CSS: 15+ archivos
- JavaScript: 12+ archivos
- Imágenes: 27
- Fuentes: 4-6
- Otros: 4-6

**Impacto:**
- Overhead de conexiones HTTP
- Tiempo de carga más lento
- Especialmente malo en HTTP/1.1
- Congestión en móviles

**Solución:**
Consolidar recursos y eliminar innecesarios.

**Acciones:**

**1. Consolidar CSS (15 archivos → 2-3):**
```
Usar plugin WordPress (Autoptimize, WP Rocket)
o combinar manualmente archivos relacionados
```

**2. Consolidar JS (12 archivos → 3-4):**
```
Combinar scripts no críticos
Defer scripts no esenciales
```

**3. Eliminar recursos no utilizados:**
```bash
# Usar Coverage tool en Chrome DevTools
1. F12 → Coverage tab
2. Refrescar página
3. Identificar CSS/JS con < 50% uso
4. Remover o hacer load condicional
```

**4. Implementar HTTP/2 (si no está activo):**
```
HTTP/2 maneja múltiples requests mejor que HTTP/1.1
Verificar con: https://tools.keycdn.com/http2-test
```

**Objetivo:**
- CSS: 15 → 3 archivos (-80%)
- JS: 12 → 4 archivos (-67%)
- **Total requests: 65 → 45** (-30%)

**Testing:**
- [ ] Network tab muestra < 50 requests
- [ ] CSS consolidado en 2-3 archivos
- [ ] JS consolidado en 3-4 archivos
- [ ] HTTP/2 habilitado
- [ ] Lighthouse Performance mejora

---

### PERF-006: Recursos Render-Blocking (CSS/JS crítico)
**Categoría:** Performance - Rendering
**Prioridad:** 🟡 Importante
**Subcategoría:** Critical Rendering Path
**Tiempo estimado:** 2 horas
**Dificultad:** Media-Alta
**Fuente:** Lighthouse

**Descripción:**
CSS y JavaScript bloquean el renderizado inicial de la página.

**Archivos render-blocking detectados:**
- style.css (80 KB) - bloquea render
- elementor.css (60 KB) - bloquea render
- jquery.js (90 KB) - bloquea render
- otros scripts (150 KB) - bloquean render

**Impacto:**
- FCP (First Contentful Paint) retrasado
- LCP (Largest Contentful Paint) retrasado
- Pantalla en blanco más tiempo
- Penalización en Lighthouse

**Solución:**
Inline critical CSS, defer non-critical CSS y JS.

**Implementación:**

**1. Inline Critical CSS:**

```html
<head>
  <!-- Critical CSS inline (above-the-fold styles) -->
  <style>
    /* Solo estilos para contenido visible sin scroll */
    body { margin: 0; font-family: Arial; }
    header { background: #fff; padding: 20px; }
    .hero { height: 100vh; background: url(...); }
    /* ... máximo 14 KB de CSS crítico */
  </style>

  <!-- Non-critical CSS con media print trick -->
  <link rel="stylesheet" href="style.css" media="print" onload="this.media='all'">
  <noscript><link rel="stylesheet" href="style.css"></noscript>
</head>
```

**2. Defer JavaScript:**

```html
<!-- Scripts no críticos con defer -->
<script src="jquery.js" defer></script>
<script src="scripts.js" defer></script>

<!-- Scripts críticos con async (si son independientes) -->
<script src="analytics.js" async></script>
```

**3. Usar herramientas:**

- **Critical CSS Generator:** https://jonassebastianohlsson.com/criticalpathcssgenerator/
- **Plugin WordPress:** Autoptimize (Critical CSS option)

**Ahorro estimado:**
- FCP: Mejora de 3s → 1.5s
- LCP: Mejora de 4s → 2.5s
- Lighthouse: +10-15 puntos

**Testing:**
- [ ] Critical CSS inline < 14 KB
- [ ] Non-critical CSS con defer
- [ ] JS con defer/async apropiado
- [ ] FCP < 1.8s
- [ ] PageSpeed no muestra render-blocking warning

---

### PERF-007: Sin Browser Caching Configurado
**Categoría:** Performance - Caching
**Prioridad:** 🟡 Importante
**Subcategoría:** HTTP Headers
**Tiempo estimado:** 1 hora
**Dificultad:** Fácil
**Fuente:** Page Speed Analyzer

**Descripción:**
Headers de caché no están configurados apropiadamente, forzando re-descarga de recursos estáticos.

**Impacto:**
- Usuarios descargan recursos cada visita
- Mayor uso de ancho de banda
- Tiempo de carga más lento en visitas repetidas
- Mayor carga en servidor

**Solución:**
Configurar headers Cache-Control y Expires.

**Configuración Apache (.htaccess):**

```apache
## BROWSER CACHING ##
<IfModule mod_expires.c>
  ExpiresActive On

  # Imágenes
  ExpiresByType image/jpeg "access plus 1 year"
  ExpiresByType image/gif "access plus 1 year"
  ExpiresByType image/png "access plus 1 year"
  ExpiresByType image/webp "access plus 1 year"
  ExpiresByType image/svg+xml "access plus 1 year"
  ExpiresByType image/x-icon "access plus 1 year"

  # Video
  ExpiresByType video/mp4 "access plus 1 year"
  ExpiresByType video/mpeg "access plus 1 year"

  # CSS y JavaScript
  ExpiresByType text/css "access plus 1 month"
  ExpiresByType text/javascript "access plus 1 month"
  ExpiresByType application/javascript "access plus 1 month"

  # Fuentes
  ExpiresByType font/ttf "access plus 1 year"
  ExpiresByType font/otf "access plus 1 year"
  ExpiresByType font/woff "access plus 1 year"
  ExpiresByType font/woff2 "access plus 1 year"
  ExpiresByType application/font-woff "access plus 1 year"

  # HTML
  ExpiresByType text/html "access plus 0 seconds"

  # Default
  ExpiresDefault "access plus 2 days"
</IfModule>

## CACHE CONTROL HEADERS ##
<IfModule mod_headers.c>
  # Imágenes, fuentes, etc. - 1 año
  <FilesMatch "\.(ico|pdf|flv|jpg|jpeg|png|gif|webp|svg|swf|eot|ttf|otf|woff|woff2)$">
    Header set Cache-Control "max-age=31536000, public"
  </FilesMatch>

  # CSS y JavaScript - 1 mes
  <FilesMatch "\.(css|js)$">
    Header set Cache-Control "max-age=2628000, public"
  </FilesMatch>

  # HTML - sin caché
  <FilesMatch "\.(html|htm)$">
    Header set Cache-Control "max-age=0, no-cache, no-store, must-revalidate"
    Header set Pragma "no-cache"
    Header set Expires "Wed, 11 Jan 1984 05:00:00 GMT"
  </FilesMatch>
</IfModule>
```

**Configuración Nginx:**

```nginx
location ~* \.(jpg|jpeg|png|gif|ico|css|js|webp|svg|woff|woff2|ttf)$ {
    expires 1y;
    add_header Cache-Control "public, immutable";
}
```

**Tiempos recomendados:**
- **Imágenes/fuentes:** 1 año (inmutables)
- **CSS/JS:** 1 mes (pueden cambiar)
- **HTML:** Sin caché (contenido dinámico)

**Testing:**
- [ ] Verificar headers con curl:
  ```bash
  curl -I https://trasladosiguazutours.com/style.css
  # Debe mostrar: Cache-Control: max-age=...
  ```
- [ ] GTmetrix muestra "Leverage browser caching" en verde
- [ ] PageSpeed no muestra warning de caching
- [ ] Segunda carga de página es significativamente más rápida

---

### PERF-008: Sin CDN para Recursos Estáticos
**Categoría:** Performance - Distribution
**Prioridad:** 🟡 Importante
**Subcategoría:** Content Delivery Network
**Tiempo estimado:** 3 horas
**Dificultad:** Media
**Fuente:** Resource Analyzer

**Descripción:**
Todos los recursos se sirven desde el servidor origen, sin CDN.

**Impacto:**
- Latencia mayor para usuarios lejanos
- Mayor carga en servidor origen
- Peor performance internacional
- No aprovecha edge caching

**Solución:**
Implementar CDN (Cloudflare, recomendado por ser gratis).

**Opciones de CDN:**

**1. Cloudflare (Recomendado - GRATIS):**
```
Pros:
✅ Plan gratuito generoso
✅ Protección DDoS
✅ SSL gratuito
✅ Minificación automática
✅ Brotli compression
✅ HTTP/2 y HTTP/3

Pasos:
1. Registrarse en cloudflare.com
2. Agregar sitio
3. Cambiar nameservers en registrar de dominio
4. Habilitar optimizaciones
```

**2. Otras opciones:**
- BunnyCDN (económico, $1/mes)
- KeyCDN (pago por uso)
- StackPath

**Configuración Cloudflare:**

```
Dashboard → Speed:
[✓] Auto Minify (JS, CSS, HTML)
[✓] Brotli
[✓] Early Hints
[✓] HTTP/2
[✓] HTTP/3

Dashboard → Caching:
[✓] Caching Level: Standard
[✓] Browser Cache TTL: 1 year
```

**Ahorro estimado:**
- Latencia: -50% para usuarios distantes
- TTFB: Mejora de 600ms → 200ms
- Lighthouse: +5-10 puntos

**Dependencias:**
- Cuenta de Cloudflare (gratis)
- Acceso a DNS del dominio

**Testing:**
- [ ] DNS apunta a Cloudflare
- [ ] SSL activo vía Cloudflare
- [ ] Headers muestran "cf-ray" (Cloudflare activo)
- [ ] TTFB mejorado
- [ ] Verificar en diferentes ubicaciones geográficas

---

### PERF-009: CLS Alto (Cumulative Layout Shift)
**Categoría:** Performance - Core Web Vitals
**Prioridad:** 🟡 Importante
**Subcategoría:** Layout Stability
**Tiempo estimado:** 2 horas
**Dificultad:** Fácil
**Fuente:** Lighthouse

**Descripción:**
CLS > 0.25 debido a imágenes sin dimensiones y contenido que "salta" al cargar.

**Impacto:**
- Penalización en Core Web Vitals
- Mala experiencia de usuario
- Usuarios pueden hacer clic en elementos incorrectos
- Penalización en Page Experience ranking

**Solución:**
Ver bug IMG-002 (agregar width/height a imágenes).

Adicionalmente:

**Reservar espacio para ads/embeds:**
```css
.ad-container {
  min-height: 250px; /* Reservar espacio antes de cargar */
}
```

**Precargar fuentes críticas:**
```html
<link rel="preload" href="font.woff2" as="font" type="font/woff2" crossorigin>
```

**Objetivo:**
- CLS < 0.1 (verde en Lighthouse)

**Testing:**
- [ ] CLS < 0.1 en PageSpeed Insights
- [ ] Todas las imágenes tienen width/height
- [ ] No hay "saltos" visuales al cargar
- [ ] Lighthouse CLS score verde

---

## Mejoras Recomendadas (🟢)

### PERF-010: Implementar Prefetch/Preconnect para Recursos Externos
**Categoría:** Performance - Resource Hints
**Prioridad:** 🟢 Mejora
**Subcategoría:** Preconnect
**Tiempo estimado:** 0.5 horas
**Dificultad:** Fácil

**Descripción:**
No hay hints de preconnect para recursos de terceros (Google Analytics, fonts, etc.).

**Solución:**

```html
<head>
  <!-- Preconnect a Google Analytics -->
  <link rel="preconnect" href="https://www.google-analytics.com">

  <!-- Preconnect a Google Fonts (si se usan) -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>

  <!-- DNS Prefetch (fallback para navegadores antiguos) -->
  <link rel="dns-prefetch" href="https://www.google-analytics.com">
</head>
```

**Ahorro:** Reduce latencia de conexión ~100-200ms

---

### PERF-011: Service Worker para Caching Offline
**Categoría:** Performance - PWA
**Prioridad:** 🟢 Mejora
**Subcategoría:** Service Worker
**Tiempo estimado:** 4 horas
**Dificultad:** Alta

**Descripción:**
Implementar Service Worker para caching agresivo y funcionamiento offline básico.

**Código básico:**

```javascript
// service-worker.js
self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open('v1').then((cache) => {
      return cache.addAll([
        '/',
        '/style.css',
        '/script.js',
        '/logo.webp'
      ]);
    })
  );
});

self.addEventListener('fetch', (event) => {
  event.respondWith(
    caches.match(event.request).then((response) => {
      return response || fetch(event.request);
    })
  );
});
```

**Beneficios:**
- Carga instantánea en visitas repetidas
- Funcionamiento básico offline
- PWA capabilities

---

### PERF-012: Implementar HTTP/3 (QUIC)
**Categoría:** Performance - Protocol
**Prioridad:** 🟢 Mejora
**Subcategoría:** HTTP/3
**Tiempo estimado:** 1 hora
**Dificultad:** Fácil (con Cloudflare)

**Descripción:**
HTTP/3 ofrece mejor performance que HTTP/2, especialmente en conexiones inestables.

**Solución:**
Habilitar en Cloudflare (si se usa).

```
Cloudflare Dashboard → Network:
[✓] HTTP/3 (with QUIC)
```

**Beneficios:**
- Conexiones más rápidas
- Mejor performance en móviles
- Menor latencia

---

## Tabla Resumen de Bugs

| ID | Categoría | Descripción | Prioridad | Tiempo | Dificultad |
|----|-----------|-------------|-----------|--------|------------|
| PERF-001 | Images | Lazy loading ausente (24 imgs) | 🔴 Crítica | 1.5h | Muy fácil |
| PERF-002 | Resources | CSS/JS sin minificar | 🔴 Crítica | 2h | Media |
| PERF-003 | Compression | Sin Gzip/Brotli | 🔴 Crítica | 1h | Media |
| PERF-004 | Images | JPG → WebP (11 imgs) | 🔴 Crítica | 1.5h | Media |
| PERF-005 | Requests | 65 HTTP requests (reducir a < 50) | 🟡 Importante | 3h | Media |
| PERF-006 | Rendering | Recursos render-blocking | 🟡 Importante | 2h | Media-Alta |
| PERF-007 | Caching | Browser caching no configurado | 🟡 Importante | 1h | Fácil |
| PERF-008 | Distribution | Sin CDN | 🟡 Importante | 3h | Media |
| PERF-009 | Core Web Vitals | CLS alto (> 0.25) | 🟡 Importante | 2h | Fácil |
| PERF-010 | Resource Hints | Sin preconnect | 🟢 Mejora | 0.5h | Fácil |
| PERF-011 | PWA | Service Worker ausente | 🟢 Mejora | 4h | Alta |
| PERF-012 | Protocol | HTTP/3 no habilitado | 🟢 Mejora | 1h | Fácil |

---

## Plan de Implementación

### Sprint 1: Crítico - Quick Wins (1 semana) - 6 horas
**Objetivo:** Resolver problemas críticos de performance
**Mejora esperada:** 68-71 → 82

1. **PERF-001:** Lazy loading imágenes (1.5h)
2. **PERF-002:** Minificar CSS/JS (2h)
3. **PERF-003:** Habilitar Gzip/Brotli (1h)
4. **PERF-004:** Convertir JPG → WebP (1.5h)

**Entregables:**
- ✅ Lazy loading en 24 imágenes
- ✅ CSS/JS minificados (~200 KB ahorro)
- ✅ Gzip habilitado (~1.2 MB ahorro)
- ✅ Imágenes en WebP (~900 KB ahorro)
- **Ahorro total: ~2.3 MB (-60%)**

### Sprint 2: Importante - Optimizaciones Avanzadas (2-3 semanas) - 11 horas
**Objetivo:** Optimizar rendering y caching
**Mejora esperada:** 82 → 90

5. **PERF-005:** Reducir HTTP requests (3h)
6. **PERF-006:** Eliminar render-blocking (2h)
7. **PERF-007:** Configurar browser caching (1h)
8. **PERF-008:** Implementar CDN Cloudflare (3h)
9. **PERF-009:** Resolver CLS (2h)

**Entregables:**
- ✅ Requests: 65 → 45
- ✅ Critical CSS inline
- ✅ Browser caching configurado
- ✅ CDN activo
- ✅ CLS < 0.1

### Sprint 3: Mejoras - Optimizaciones Avanzadas (Opcional) - 5.5 horas
**Objetivo:** PWA y optimizaciones avanzadas
**Mejora esperada:** 90 → 95+

10. **PERF-010:** Preconnect (0.5h)
11. **PERF-011:** Service Worker (4h)
12. **PERF-012:** HTTP/3 (1h)

---

## Impacto Estimado

### Después de Sprint 1 (1 semana):
- **Peso página:** 3.8 MB → 1.5 MB (-60%)
- **LCP:** 4s → 2.5s
- **Lighthouse:** 68 → 82
- **Ahorro ancho de banda:** ~2.3 MB por visita

### Después de Sprint 2 (1 mes):
- **Requests:** 65 → 45 (-30%)
- **FCP:** 3s → 1.5s
- **CLS:** 0.35 → 0.08
- **Lighthouse:** 82 → 90
- **CDN:** Latencia -50% para usuarios internacionales

### Después de Sprint 3:
- **PWA:** Carga instantánea en visitas repetidas
- **HTTP/3:** Mejor performance en móviles
- **Lighthouse:** 90 → 95+

---

## Checklist de Validación

```
Sprint 1 - Crítico:
[ ] PERF-001: 24 imágenes tienen loading="lazy"
[ ] PERF-001: Logo/hero NO tienen lazy
[ ] PERF-001: LCP mejorado a < 2.5s
[ ] PERF-002: CSS minificado (~75 KB)
[ ] PERF-002: JS minificado (~295 KB)
[ ] PERF-003: Content-Encoding: gzip en responses
[ ] PERF-003: Ahorro ~1.2 MB verificado
[ ] PERF-004: 11 imágenes convertidas a WebP
[ ] PageSpeed score > 80

Sprint 2 - Importante:
[ ] PERF-005: Network muestra < 50 requests
[ ] PERF-005: CSS consolidado (15 → 3 archivos)
[ ] PERF-006: Critical CSS inline < 14 KB
[ ] PERF-006: FCP < 1.8s
[ ] PERF-007: Cache-Control headers presentes
[ ] PERF-007: Segunda carga 70% más rápida
[ ] PERF-008: DNS apunta a Cloudflare
[ ] PERF-008: cf-ray header presente
[ ] PERF-009: CLS < 0.1
[ ] Lighthouse score > 90

Sprint 3 - Mejoras:
[ ] PERF-010: Preconnect a recursos externos
[ ] PERF-011: Service Worker registrado
[ ] PERF-011: Cache API funciona
[ ] PERF-012: HTTP/3 habilitado
[ ] Lighthouse score > 95
```

---

**Reporte generado:** 2025-12-25
**Total tiempo estimado:** ~22 horas (todos los sprints)
**Mejora esperada:** 68-71 → 95+
**Ahorro ancho de banda:** ~2.3-3 MB por visita (-60-70%)
