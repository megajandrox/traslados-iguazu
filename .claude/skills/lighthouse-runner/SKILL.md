---
name: lighthouse-runner
description: Ejecuta auditorías Google Lighthouse para performance, accesibilidad, SEO, y mejores prácticas. Requiere Lighthouse CLI instalado. Usa este skill para auditorías automatizadas completas con métricas estándar de la industria.
allowed-tools: [Bash, Read, WebFetch]
---

# Lighthouse Runner

## Propósito

Este skill ejecuta Google Lighthouse, la herramienta oficial de Google para auditar calidad de sitios web, proporcionando scores y recomendaciones detalladas para performance, accesibilidad, mejores prácticas, SEO, y PWA.

## Instrucciones

### 1. Verificación de Prerequisitos

Antes de ejecutar Lighthouse, verificar que esté instalado:

**Comando de verificación:**
```bash
lighthouse --version
```

**Resultado esperado:**
```
10.x.x  (o versión actual)
```

**Si no está instalado:**
```bash
npm install -g lighthouse
```

**Nota para el usuario:** Si Lighthouse no está instalado, informar al usuario:
```
⚠️ Lighthouse CLI no está instalado.

Para instalarlo:
1. Instalar Node.js (https://nodejs.org)
2. Ejecutar: npm install -g lighthouse
3. Volver a intentar
```

### 2. Ejecutar Lighthouse

Ejecutar Lighthouse con configuración óptima:

**Comando básico:**
```bash
lighthouse <URL> --output=json --output-path=./lighthouse-report.json --quiet
```

**Comando completo (recomendado):**
```bash
lighthouse <URL> \
  --output=json \
  --output-path=./lighthouse-report.json \
  --chrome-flags="--headless" \
  --only-categories=performance,accessibility,best-practices,seo \
  --quiet
```

**Parámetros:**
- `--output=json` - Output en JSON para parsing
- `--output-path` - Ubicación del reporte
- `--chrome-flags="--headless"` - Ejecutar en modo headless
- `--only-categories` - Categorías a auditar
- `--quiet` - Reducir output verbose

**Categorías disponibles:**
- `performance` - Velocidad y métricas de carga
- `accessibility` - Accesibilidad WCAG
- `best-practices` - Mejores prácticas web
- `seo` - Optimización para motores de búsqueda
- `pwa` - Progressive Web App (opcional)

**Timeout:**
- Lighthouse puede tardar 30-120 segundos
- Establecer timeout apropiado

### 3. Parsing del Reporte JSON

Leer el archivo JSON generado:

```bash
cat ./lighthouse-report.json
```

**Estructura del JSON:**
```json
{
  "lighthouseVersion": "10.x.x",
  "finalUrl": "https://...",
  "fetchTime": "...",
  "categories": {
    "performance": { "score": 0.XX },
    "accessibility": { "score": 0.XX },
    "best-practices": { "score": 0.XX },
    "seo": { "score": 0.XX }
  },
  "audits": {
    "first-contentful-paint": { ... },
    "largest-contentful-paint": { ... },
    ...
  }
}
```

### 4. Extracción de Scores

Extraer scores de cada categoría (0-1 scale, convertir a 0-100):

**Categories:**
```json
{
  "performance": { "score": 0.85 },  // 85/100
  "accessibility": { "score": 0.92 }, // 92/100
  "best-practices": { "score": 0.88 }, // 88/100
  "seo": { "score": 0.95 }            // 95/100
}
```

**Interpretación de scores:**
- 90-100: ✅ Excelente (verde)
- 50-89: ⚠️ Necesita mejoras (naranja)
- 0-49: ❌ Pobre (rojo)

### 5. Extracción de Core Web Vitals

Core Web Vitals son las métricas más importantes:

**Métricas clave:**

**LCP (Largest Contentful Paint):**
```json
"largest-contentful-paint": {
  "numericValue": 2500,  // milisegundos
  "score": 0.85
}
```
- Good: < 2.5s
- Needs Improvement: 2.5s - 4.0s
- Poor: > 4.0s

**FID (First Input Delay) / TBT (Total Blocking Time):**
```json
"total-blocking-time": {
  "numericValue": 150,  // milisegundos
  "score": 0.90
}
```
- Good TBT: < 200ms
- Needs Improvement: 200-600ms
- Poor: > 600ms

**CLS (Cumulative Layout Shift):**
```json
"cumulative-layout-shift": {
  "numericValue": 0.05,  // score
  "score": 0.95
}
```
- Good: < 0.1
- Needs Improvement: 0.1 - 0.25
- Poor: > 0.25

**Otras métricas importantes:**

**FCP (First Contentful Paint):**
- Good: < 1.8s
- Needs Improvement: 1.8s - 3.0s
- Poor: > 3.0s

**SI (Speed Index):**
- Good: < 3.4s
- Needs Improvement: 3.4s - 5.8s
- Poor: > 5.8s

**TTI (Time to Interactive):**
- Good: < 3.8s
- Needs Improvement: 3.8s - 7.3s
- Poor: > 7.3s

### 6. Identificación de Oportunidades (Opportunities)

Lighthouse identifica oportunidades de optimización:

**Estructura en JSON:**
```json
"audits": {
  "unused-css-rules": {
    "score": 0.5,
    "details": {
      "overallSavingsMs": 450,
      "overallSavingsBytes": 45000
    }
  }
}
```

**Oportunidades comunes:**
- `render-blocking-resources` - Recursos que bloquean render
- `unused-css-rules` - CSS no usado
- `unused-javascript` - JavaScript no usado
- `modern-image-formats` - Usar formatos modernos (WebP, AVIF)
- `offscreen-images` - Lazy loading de imágenes
- `unminified-css` - CSS sin minificar
- `unminified-javascript` - JS sin minificar
- `efficient-animated-content` - GIFs pesados (usar video)
- `duplicated-javascript` - JavaScript duplicado

**Para cada oportunidad extraer:**
- Nombre del audit
- Score (0-1)
- Ahorro potencial en ms
- Ahorro potencial en bytes

**Priorizar por:**
1. Mayor ahorro en tiempo (ms)
2. Fácil de implementar

### 7. Identificación de Diagnósticos

Diagnósticos son observaciones que no tienen ahorro calculado:

**Diagnósticos comunes:**
- `uses-long-cache-ttl` - Cache headers
- `dom-size` - Tamaño del DOM
- `critical-request-chains` - Cadenas de requests críticos
- `bootup-time` - Tiempo de ejecución de JS
- `mainthread-work-breakdown` - Trabajo del main thread
- `font-display` - Font display strategy

### 8. Extracción de Issues de Accesibilidad

Del category accessibility:

**Audits críticos:**
- `image-alt` - Imágenes sin alt
- `label` - Form elements sin labels
- `link-name` - Links sin nombres descriptivos
- `color-contrast` - Problemas de contraste
- `html-has-lang` - HTML sin atributo lang
- `aria-*` - Problemas de ARIA
- `heading-order` - Orden de headings

**Para cada issue:**
- Nombre del audit
- Score
- Cantidad de elementos afectados
- Descripción del problema

### 9. Extracción de Issues SEO

Del category SEO:

**Audits importantes:**
- `meta-description` - Meta description
- `document-title` - Title tag
- `link-text` - Link text descriptivo
- `crawlable-anchors` - Links crawleables
- `robots-txt` - Robots.txt válido
- `hreflang` - Tags hreflang
- `canonical` - Link canónico

### 10. Generación de Reporte Consolidado

Consolidar toda la información en formato legible:

**Estructura del reporte:**
1. Resumen ejecutivo (scores)
2. Core Web Vitals detallado
3. Oportunidades de optimización (top 10)
4. Diagnósticos importantes
5. Issues de accesibilidad
6. Issues de SEO
7. Recomendaciones priorizadas

**Cleanup:**
```bash
rm ./lighthouse-report.json  # Limpiar archivo temporal
```

## Output Format

```markdown
# Reporte Lighthouse
**URL:** [URL auditada]
**Fecha:** [Fecha]
**Lighthouse Version:** [X.X.X]

---

## Scores por Categoría

| Categoría | Score | Estado |
|-----------|-------|--------|
| 🚀 Performance | [X]/100 | ✅ / ⚠️ / ❌ |
| ♿ Accessibility | [X]/100 | ✅ / ⚠️ / ❌ |
| ✨ Best Practices | [X]/100 | ✅ / ⚠️ / ❌ |
| 🔍 SEO | [X]/100 | ✅ / ⚠️ / ❌ |

**Score Promedio:** [X]/100

---

## Core Web Vitals

### LCP (Largest Contentful Paint)
**Valor:** [X.X]s
**Estado:** ✅ Good (< 2.5s) / ⚠️ Needs Improvement (2.5-4s) / ❌ Poor (> 4s)
**Score:** [X]/100

### TBT (Total Blocking Time)
**Valor:** [X]ms
**Estado:** ✅ Good (< 200ms) / ⚠️ Needs Improvement (200-600ms) / ❌ Poor (> 600ms)
**Score:** [X]/100

### CLS (Cumulative Layout Shift)
**Valor:** [X.XX]
**Estado:** ✅ Good (< 0.1) / ⚠️ Needs Improvement (0.1-0.25) / ❌ Poor (> 0.25)
**Score:** [X]/100

---

## Otras Métricas de Performance

| Métrica | Valor | Target | Estado |
|---------|-------|--------|--------|
| FCP (First Contentful Paint) | [X.X]s | < 1.8s | ✅ / ⚠️ / ❌ |
| SI (Speed Index) | [X.X]s | < 3.4s | ✅ / ⚠️ / ❌ |
| TTI (Time to Interactive) | [X.X]s | < 3.8s | ✅ / ⚠️ / ❌ |

---

## Oportunidades de Optimización

**Ahorro potencial total:** ~[X.X]s

### Top 10 Oportunidades

| # | Oportunidad | Ahorro Tiempo | Ahorro Peso | Prioridad |
|---|-------------|---------------|-------------|-----------|
| 1 | [Nombre] | [X]ms | [X] KB | 🔴 Alta |
| 2 | [Nombre] | [X]ms | [X] KB | 🔴 Alta |
| 3 | [Nombre] | [X]ms | [X] KB | 🟡 Media |
| 4 | [Nombre] | [X]ms | [X] KB | 🟡 Media |
| 5 | [Nombre] | [X]ms | [X] KB | 🟢 Baja |

### Detalle de Oportunidades Críticas

#### 1. [Nombre de la oportunidad]
**Ahorro estimado:** [X]ms ([X] KB)
**Problema:** [Descripción del problema]
**Solución:**
```
[Pasos para resolver]
```
**Recursos afectados:**
- [Lista de archivos/URLs afectados]

#### 2. [Siguiente oportunidad]
[Similar format]

---

## Diagnósticos

### Performance Diagnostics

**DOM Size:**
- Total elementos: [N]
- Profundidad máxima: [N]
- Elementos hijos máximo: [N]
- Estado: ✅ / ⚠️ (recomendado < 1500 elementos)

**JavaScript Bootup Time:**
- Tiempo total: [X]ms
- Scripts principales:
  1. [script.js] - [X]ms
  2. [script2.js] - [X]ms

**Mainthread Work:**
- Tiempo total: [X]ms
- Tareas largas: [N]

**Critical Request Chains:**
- Profundidad máxima: [N] levels
- [Visualización de cadena si es compleja]

### Caching

**Cache TTL:**
- Recursos sin cache apropiado: [N]
- Ahorro potencial: [X] KB

---

## Issues de Accesibilidad

**Total issues:** [N]

### Por Severidad

| Severidad | Cantidad | Issues |
|-----------|----------|--------|
| 🔴 Critical | [N] | [Lista] |
| 🟡 Moderate | [N] | [Lista] |
| 🟢 Minor | [N] | [Lista] |

### Detalle de Issues Críticos

#### [Nombre del issue]
**Elementos afectados:** [N]
**Impacto:** [Descripción]
**Solución:**
```html
[Ejemplo de código corregido]
```

**Elementos específicos:**
```
[Lista de elementos afectados]
```

---

## Issues de SEO

**Total issues:** [N]

### Checklist SEO

- [✅ / ❌] Document has a valid `<title>`
- [✅ / ❌] Document has a meta description
- [✅ / ❌] Links have descriptive text
- [✅ / ❌] Page has successful HTTP status code
- [✅ / ❌] Document has a valid `lang` attribute
- [✅ / ❌] Links are crawlable
- [✅ / ❌] Page has canonical URL
- [✅ / ❌] robots.txt is valid

### Issues Detectados

[Si hay issues:]

#### [Nombre del issue]
**Problema:** [Descripción]
**Impacto SEO:** [Descripción del impacto]
**Solución:**
```html
[Código de ejemplo]
```

---

## Best Practices Issues

**Total issues:** [N]

### Checklist

- [✅ / ❌] Uses HTTPS
- [✅ / ❌] No browser errors logged to console
- [✅ / ❌] Images displayed with correct aspect ratio
- [✅ / ❌] Avoids front-end JavaScript libraries with known vulnerabilities
- [✅ / ❌] Avoids deprecated APIs
- [✅ / ❌] Includes CSP to prevent XSS attacks

---

## Resumen de Recomendaciones Priorizadas

### 🔴 Crítico (Implementar Inmediatamente)

1. **[Recomendación]**
   - Categoría: Performance / Accessibility / SEO / Best Practices
   - Impacto: [Ahorro en tiempo/mejora en score]
   - Esfuerzo: Bajo / Medio / Alto
   - Solución: [Pasos específicos]

2. **[Recomendación]**
   - [Detalles]

### 🟡 Importante (Implementar Pronto)

1. **[Recomendación]**
   - [Detalles]

### 🟢 Optimización (Mejora Incremental)

1. **[Recomendación]**
   - [Detalles]

---

## Comparación con Benchmarks

| Métrica | Actual | Target | Competencia* |
|---------|--------|--------|--------------|
| Performance Score | [X] | 90+ | [X] |
| LCP | [X.X]s | <2.5s | [X.X]s |
| TBT | [X]ms | <200ms | [X]ms |
| CLS | [X.XX] | <0.1 | [X.XX] |

*Benchmark de industria o competidores similares

---

## Próximos Pasos

### Fase 1: Quick Wins (1-2 días)
- [ ] [Tarea fácil de alto impacto]
- [ ] [Tarea fácil de alto impacto]

### Fase 2: Optimizaciones Mayores (1 semana)
- [ ] [Tarea de medio esfuerzo]
- [ ] [Tarea de medio esfuerzo]

### Fase 3: Mejoras Avanzadas (ongoing)
- [ ] [Optimización continua]

---

## Reporte HTML Completo

Para ver el reporte interactivo completo de Lighthouse:

```bash
lighthouse [URL] --view
```

O visitar: https://googlechrome.github.io/lighthouse/viewer/

Y cargar el archivo JSON del reporte.

---

## Notas Técnicas

**Condiciones del test:**
- Device: Desktop / Mobile
- Network: [Throttling aplicado]
- Cache: Cleared / Warm
- JavaScript: Enabled

**Variabilidad:**
- Lighthouse scores pueden variar ±5 puntos entre ejecuciones
- Ejecutar múltiples veces para promedio más preciso
- Condiciones de red afectan resultados

**Re-test recomendado:**
- Después de implementar cambios
- En diferentes horas del día
- Desde diferentes ubicaciones geográficas
- Mobile y Desktop separadamente
```

## Ejemplos de Uso

### Ejemplo 1: Auditoría Completa
```
Usuario: Ejecuta Lighthouse en https://www.ejemplo.com
```

### Ejemplo 2: Solo Performance
```
Usuario: Ejecuta un análisis de performance con Lighthouse
```

### Ejemplo 3: Mobile vs Desktop
```
Usuario: Compara performance mobile vs desktop con Lighthouse
```

## Consideraciones Importantes

### Prerequisitos

**Software necesario:**
- Node.js (v14+)
- Lighthouse CLI (npm install -g lighthouse)
- Chrome/Chromium

**Verificación:**
```bash
node --version
npm --version
lighthouse --version
```

### Configuración Avanzada

**Mobile simulation:**
```bash
lighthouse <URL> --preset=mobile
```

**Desktop:**
```bash
lighthouse <URL> --preset=desktop
```

**Custom config:**
```bash
lighthouse <URL> --config-path=./custom-config.json
```

**Multiple outputs:**
```bash
lighthouse <URL> --output=html,json --output-path=./report
```

### Performance de Lighthouse

**Tiempo de ejecución:**
- Típico: 30-60 segundos
- Sitios pesados: 60-120 segundos
- Timeout: 90 segundos por defecto

**Recursos:**
- Lighthouse consume CPU y memoria
- Mejor ejecutar en servidor con buenos recursos
- No ejecutar en producción bajo carga

### Interpretación de Resultados

**Variabilidad:**
- Scores pueden variar entre ejecuciones
- Factores: carga del servidor, red, recursos locales
- Promedio de 3-5 ejecuciones para datos confiables

**Contexto:**
- Comparar mobile vs desktop
- Comparar con competencia
- Monitorear tendencias a lo largo del tiempo

**No obsesionarse con 100/100:**
- 90+ es excelente
- Mejoras marginales de 95→100 tienen poco ROI
- Enfocarse en Core Web Vitals reales

### Limitaciones

Lighthouse puede:
- Auditar sitios públicos y privados (con auth)
- Simular condiciones mobile/desktop
- Proveer scores reproducibles

Lighthouse NO puede:
- Capturar problemas solo visibles en producción bajo carga
- Testear interacciones de usuario complejas
- Reemplazar testing con usuarios reales
- Detectar todos los issues de accesibilidad (solo ~35% de WCAG)

### Monitoreo Continuo

**Herramientas para CI/CD:**
- Lighthouse CI (https://github.com/GoogleChrome/lighthouse-ci)
- PageSpeed Insights API
- WebPageTest

**Integración:**
```bash
# En CI/CD pipeline
lighthouse <URL> --quiet --chrome-flags="--headless" | grep "Performance score"
```

### Recursos Adicionales

- Lighthouse documentation: https://developers.google.com/web/tools/lighthouse
- Core Web Vitals: https://web.dev/vitals/
- PageSpeed Insights: https://pagespeed.web.dev/

### Errores Comunes

**"Chrome not found":**
```bash
# Especificar path a Chrome
lighthouse <URL> --chrome-path="/path/to/chrome"
```

**Timeout errors:**
```bash
# Aumentar timeout
lighthouse <URL> --max-wait-for-load=60000
```

**Auth required:**
```bash
# Agregar headers
lighthouse <URL> --extra-headers='{"Cookie":"session=..."}'
```
