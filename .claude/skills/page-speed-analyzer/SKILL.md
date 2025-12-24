---
name: page-speed-analyzer
description: Analiza el rendimiento de carga de páginas web incluyendo tamaños de recursos, cantidad de requests HTTP, recursos render-blocking, e indicadores de Core Web Vitals. Usa este skill cuando diagnostiques páginas lentas u optimices performance web.
allowed-tools: [WebFetch, Bash, Grep]
---

# Page Speed Analyzer

## Propósito

Este skill evalúa el rendimiento de carga de sitios web, identificando cuellos de botella y oportunidades de optimización que afectan la velocidad de carga y la experiencia del usuario, con especial énfasis en Core Web Vitals.

## Instrucciones

### 1. Análisis del HTML Inicial

Fetch la página y analiza el documento HTML base:

**Métricas a capturar:**
- Tamaño del HTML inicial (en KB)
- Compresión (si es detectable via headers)
- Cantidad de caracteres totales

**Cálculo:**
- HTML óptimo: < 50 KB
- HTML aceptable: 50-100 KB
- HTML grande: > 100 KB

### 2. Análisis de Recursos CSS

Extrae y analiza todos los recursos CSS:

**Buscar en HTML:**
- `<link rel="stylesheet" href="...">`
- `<style>` tags inline
- Atributos `style` inline

**Verificaciones:**
- Cantidad total de archivos CSS externos
- CSS en `<head>` que bloquea render
- Uso de `media` queries para CSS condicional
- CSS inline excesivo
- CSS crítico vs no crítico

**Indicadores de problemas:**
- Más de 5 archivos CSS externos
- Archivos CSS grandes sin minificar
- Todo el CSS en el `<head>` sin async

**Optimizaciones a sugerir:**
- Combinar archivos CSS
- Minificar CSS
- Inline CSS crítico
- Lazy load CSS no crítico
- Usar `media` attributes

### 3. Análisis de Recursos JavaScript

Extrae y analiza todos los scripts:

**Buscar:**
- `<script src="...">`
- `<script>` tags inline
- Ubicación (head vs body, before/after content)

**Atributos importantes:**
- `async` - carga asíncrona
- `defer` - ejecuta después del parse
- Sin atributos - bloquea parsing (MALO)

**Verificaciones:**
- Scripts en `<head>` sin async/defer (bloquean render)
- Scripts inline grandes
- Cantidad total de archivos JS
- Orden de carga

**Scoring:**
```
✅ <script src="..." defer></script>  (Óptimo)
⚠️ <script src="..." async></script>  (Bueno para scripts independientes)
❌ <script src="..."></script>        (Bloquea parsing)
```

### 4. Análisis de Imágenes

Extrae información sobre imágenes:

**Buscar:**
- `<img src="...">`
- Atributo `loading="lazy"`
- Atributo `srcset` (responsive images)
- Formato de imagen (jpg, png, webp, avif, svg)

**Métricas:**
- Cantidad total de imágenes
- Imágenes con lazy loading
- Imágenes responsive (srcset/picture)
- Formatos modernos (webp, avif)

**Estimación de tamaño:**
- Analizar extensiones y patterns en URLs
- Identificar imágenes potencialmente grandes

**Optimizaciones:**
- Lazy loading para imágenes below the fold
- Formatos modernos (WebP, AVIF)
- Responsive images con srcset
- SVG para iconos y logos

### 5. Análisis de Fonts

Detecta carga de fuentes:

**Buscar:**
- Links a Google Fonts, Adobe Fonts, etc.
- `@font-face` en CSS inline
- `<link rel="preconnect">` para font providers
- `font-display` property

**Verificaciones:**
- Cantidad de fuentes cargadas
- Cantidad de pesos/variantes por fuente
- Estrategia de carga (preconnect, font-display)
- Fonts locales vs remotas

**Buenas prácticas:**
```html
✅ <link rel="preconnect" href="https://fonts.googleapis.com">
✅ font-display: swap;  (en CSS)
❌ Cargar 8+ variantes de una fuente
```

### 6. Análisis de Third-Party Resources

Identifica recursos de terceros:

**Detectar:**
- Google Analytics, Tag Manager
- Facebook Pixel, ads
- CDNs (jsdelivr, cdnjs, unpkg)
- Widgets sociales
- Chat widgets
- Publicidad

**Impacto:**
- Cada third-party script es un punto de fallo
- Pueden bloquear carga
- Privacy concerns

### 7. Indicadores de Core Web Vitals

Busca factores que afectan Core Web Vitals:

**LCP (Largest Contentful Paint):**
- Imágenes grandes sin optimizar
- Render-blocking resources
- Server response times lentos

**FID (First Input Delay):**
- JavaScript pesado bloqueando main thread
- Falta de code splitting

**CLS (Cumulative Layout Shift):**
- Imágenes sin dimensiones (width/height)
- Ads o embeds sin espacio reservado
- Fonts que causan FOIT/FOUT

**Verificar:**
- Atributos `width` y `height` en imágenes
- `aspect-ratio` en CSS
- Espacios reservados para contenido dinámico

### 8. Resource Hints

Busca optimizaciones de resource hints:

**Preconnect:**
```html
<link rel="preconnect" href="https://fonts.googleapis.com">
```

**DNS-Prefetch:**
```html
<link rel="dns-prefetch" href="https://analytics.google.com">
```

**Preload:**
```html
<link rel="preload" as="font" href="/fonts/main.woff2">
```

**Prefetch:**
```html
<link rel="prefetch" href="/next-page.html">
```

### 9. Caching Headers Analysis

Si es posible detectar via comentarios o patterns:
- Indicadores de cache busting (versioned filenames)
- Hashes en nombres de archivos

### 10. HTTP/2 and Modern Protocols

Verificar protocolo (si es detectable):
- HTTP/2 o HTTP/3
- Server Push hints

## Output Format

```markdown
# Análisis de Velocidad de Página
**URL:** [URL]
**Fecha:** [Fecha]

## Score de Performance: [X/100]

---

## 1. Tamaño del Documento

| Métrica | Valor | Estado |
|---------|-------|--------|
| HTML inicial | [X] KB | ✅ / ⚠️ / ❌ |
| Total estimado | [X] MB | ✅ / ⚠️ / ❌ |

**Evaluación:**
- [Comentario sobre el tamaño]

---

## 2. Recursos CSS

**Estadísticas:**
- Archivos CSS externos: [N]
- CSS inline: [Tamaño estimado]
- Render-blocking CSS: [N]

**Archivos detectados:**
```
1. [URL del CSS] - [ubicación: head/body]
2. [URL del CSS] - [ubicación: head/body]
```

**Problemas:**
- [Lista de issues]

**Recomendaciones:**
- [Lista de optimizaciones]

**Score:** [X/20]

---

## 3. Recursos JavaScript

**Estadísticas:**
- Scripts externos: [N]
- Scripts inline: [N]
- Scripts con async: [N]
- Scripts con defer: [N]
- Scripts bloqueantes: [N] ❌

**Detalle de scripts:**
```
📍 HEAD (Bloquean render):
  ❌ script1.js (sin async/defer)
  ✅ script2.js (defer)

📍 BODY:
  ✅ script3.js (async)
```

**Problemas:**
- [Lista de scripts bloqueantes]

**Recomendaciones:**
- Agregar `defer` a scripts en head
- Mover scripts no críticos al final del body
- [Otras optimizaciones]

**Score:** [X/25]

---

## 4. Imágenes

**Estadísticas:**
- Total de imágenes: [N]
- Con lazy loading: [N] ([X]%)
- Con srcset (responsive): [N] ([X]%)
- Formatos modernos (webp/avif): [N]
- Sin dimensiones (CLS risk): [N] ❌

**Formatos detectados:**
- JPG: [N]
- PNG: [N]
- WebP: [N]
- SVG: [N]
- GIF: [N]

**Recomendaciones:**
- Implementar lazy loading: [N] imágenes
- Convertir a WebP: [N] imágenes
- Agregar dimensiones: [N] imágenes (prevenir CLS)
- Usar srcset para responsive: [N] imágenes

**Score:** [X/20]

---

## 5. Fuentes Web

**Fuentes detectadas:**
- [Google Fonts / Adobe Fonts / Custom]
- Familias: [Lista]
- Variantes cargadas: [N]

**Optimizaciones presentes:**
- Preconnect: ✅ / ❌
- font-display: ✅ / ❌ / Desconocido

**Recomendaciones:**
- [Lista de optimizaciones]

**Score:** [X/10]

---

## 6. Third-Party Resources

**Servicios detectados:**
```
📊 Analytics:
  - [Google Analytics / etc.]

📱 Social:
  - [Facebook SDK / etc.]

💬 Chat/Widgets:
  - [Intercom / etc.]

🎯 Advertising:
  - [Google Ads / etc.]
```

**Impacto estimado:** Alto / Medio / Bajo

**Recomendaciones:**
- Lazy load third-party scripts
- Usar facades para embeds pesados
- [Otras optimizaciones]

**Score:** [X/10]

---

## 7. Core Web Vitals - Factores de Riesgo

### LCP (Largest Contentful Paint)
**Factores que afectan LCP:**
- [ ] Render-blocking CSS/JS
- [ ] Imágenes hero sin optimizar
- [ ] Fonts sin optimizar

**Riesgo:** Alto / Medio / Bajo

### FID (First Input Delay)
**Factores que afectan FID:**
- [ ] JavaScript pesado en main thread
- [ ] Long tasks sin code splitting

**Riesgo:** Alto / Medio / Bajo

### CLS (Cumulative Layout Shift)
**Factores que afectan CLS:**
- [ ] Imágenes sin dimensiones: [N]
- [ ] Fonts sin font-display
- [ ] Ads/embeds sin espacio reservado

**Riesgo:** Alto / Medio / Bajo

---

## 8. Resource Hints

**Presentes:**
- Preconnect: [N]
- DNS-Prefetch: [N]
- Preload: [N]
- Prefetch: [N]

**Sugerencias:**
```html
<!-- Agregar para fonts -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>

<!-- Agregar para third-parties críticos -->
<link rel="dns-prefetch" href="https://www.google-analytics.com">
```

**Score:** [X/5]

---

## 9. Optimizaciones Modernas

- [ ] HTTP/2 o superior
- [ ] Brotli/Gzip compression
- [ ] Cache busting (hashed filenames)
- [ ] CDN usage
- [ ] Service Worker

---

## Resumen de Recomendaciones

### 🔴 Crítico (Alto Impacto)
1. **[Problema]**
   - Impacto: [Descripción del impacto en performance]
   - Solución: [Cómo resolver]
   - Ahorro estimado: [X segundos / X KB]

### 🟡 Importante (Medio Impacto)
1. **[Problema]**
   - Impacto: [Descripción]
   - Solución: [Cómo resolver]

### 🟢 Optimización (Bajo Impacto)
1. **[Mejora]**
   - Beneficio: [Descripción]

---

## Métricas Consolidadas

| Categoría | Score | Peso |
|-----------|-------|------|
| HTML Size | [X]/10 | 10% |
| CSS Optimization | [X]/20 | 20% |
| JavaScript Optimization | [X]/25 | 25% |
| Image Optimization | [X]/20 | 20% |
| Web Fonts | [X]/10 | 10% |
| Third-Party | [X]/10 | 10% |
| Resource Hints | [X]/5 | 5% |

**Score Total: [X]/100**

---

## Benchmark Estimates

Basado en el análisis:

| Métrica | Estimado | Target |
|---------|----------|--------|
| Tiempo de carga | ~[X]s | <3s |
| Requests HTTP | [N] | <50 |
| Page weight | [X] MB | <2MB |
| Render-blocking | [N] resources | 0 |

**Nota:** Para métricas exactas, usar herramientas como Lighthouse o WebPageTest.
```

## Ejemplos de Uso

### Ejemplo 1: Análisis General
```
Usuario: Analiza la velocidad de https://www.ejemplo.com
```

### Ejemplo 2: Diagnóstico de Problema
```
Usuario: Mi sitio carga muy lento, ¿qué puede estar causándolo?
```

### Ejemplo 3: Antes/Después
```
Usuario: Compara la performance de la versión anterior vs la nueva
```

## Consideraciones Importantes

### Scoring System

- **90-100:** Excelente performance
- **70-89:** Buena performance, mejoras menores
- **50-69:** Performance moderada, optimización necesaria
- **30-49:** Performance pobre, requiere trabajo urgente
- **0-29:** Performance crítica, refactoring necesario

### Core Web Vitals Targets

- **LCP:** < 2.5 segundos (Good)
- **FID:** < 100 milisegundos (Good)
- **CLS:** < 0.1 (Good)

### Priorización de Optimizaciones

1. **Máxima prioridad:** Eliminar render-blocking resources
2. **Alta prioridad:** Optimizar imágenes (largest impact)
3. **Media prioridad:** Optimizar fonts y third-parties
4. **Baja prioridad:** Resource hints y micro-optimizaciones

### Limitaciones

Este skill analiza el HTML estático. NO puede:
- Medir tiempos reales de carga
- Ejecutar JavaScript para ver renderizado final
- Medir Core Web Vitals exactos (requiere browser real)
- Detectar server response times
- Analizar network waterfalls

Para análisis completo, usar:
- Google Lighthouse (automated testing)
- WebPageTest (real-world testing)
- Chrome DevTools Performance tab

### Complementos

Combinar con otros skills:
- `resource-analyzer` - análisis profundo de recursos
- `image-analyzer` - optimización detallada de imágenes
- `lighthouse-runner` - métricas reales y scores
