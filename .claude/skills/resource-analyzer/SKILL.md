---
name: resource-analyzer
description: Analiza en profundidad recursos del sitio web incluyendo CSS, JavaScript, imágenes, fuentes con enfoque en tamaños de archivo, oportunidades de optimización, código no usado, y estrategias de bundling. Usa este skill cuando optimices entrega de recursos o reduzcas peso de página.
allowed-tools: [WebFetch, Bash, Grep]
---

# Resource Analyzer

## Propósito

Este skill proporciona un análisis detallado de todos los recursos cargados por un sitio web, identificando oportunidades de optimización, código duplicado o innecesario, y estrategias para mejorar la eficiencia en la entrega de assets.

## Instrucciones

### 1. Inventario Completo de Recursos

Extrae todos los recursos referenciados en el HTML:

**Categorías:**
- CSS files (external y inline)
- JavaScript files (external y inline)
- Imágenes (todos los formatos)
- Fuentes web (woff, woff2, ttf, etc.)
- Videos (video tags, embeds)
- Otros assets (JSON, XML, etc.)

**Para cada recurso capturar:**
- URL completa
- Tipo/formato
- Ubicación en el documento
- Atributos relevantes (async, defer, loading, etc.)

### 2. Análisis Detallado de CSS

Extrae y analiza archivos CSS:

**Archivos externos:**
- Lista completa de `<link rel="stylesheet">`
- URLs de los archivos
- Orden de carga
- Media queries aplicadas

**CSS Inline:**
- `<style>` blocks
- Tamaño estimado de cada block
- Propósito (critical CSS, estilos específicos)

**Atributos inline:**
- Cantidad de elementos con `style="..."`
- Indicador de sobre-uso

**Verificaciones:**
- Minificación (buscar patrones de código no minificado)
- CSS duplicado entre archivos
- CSS frameworks detectados (Bootstrap, Tailwind, etc.)
- CSS no usado (indicadores como !important excesivo)

**Frameworks/Libraries detectados:**
```
✅ Tailwind CSS
✅ Bootstrap
✅ Material UI
✅ Custom CSS
```

**Optimizaciones:**
- Combinar múltiples archivos CSS
- Minificar archivos grandes
- Extraer critical CSS
- Eliminar CSS no usado
- Usar CSS moderno (custom properties, nesting)

### 3. Análisis Detallado de JavaScript

Extrae y analiza archivos JavaScript:

**Scripts externos:**
- Lista de `<script src="...">`
- Ubicación (head, body-top, body-end)
- Atributos (async, defer, type="module")
- Orden de dependencias

**Scripts inline:**
- `<script>` blocks
- Tamaño aproximado
- Propósito detectado (analytics, config, funcionalidad)

**Event handlers inline:**
- onclick, onload, etc. (anti-pattern)

**Verificaciones:**
- Minificación
- Bundling approach
- Tree shaking indicators
- Code splitting indicators
- Source maps presentes

**Libraries/Frameworks detectados:**
```
Detectar patterns de:
- React (react.development.js, react.production.min.js)
- Vue (vue.js, vue.min.js)
- Angular (@angular/core)
- jQuery (jquery.js)
- Lodash, Axios, etc.
```

**Versiones:**
- Identificar versiones de libraries
- Detectar versiones obsoletas o inseguras

**Duplicación:**
- Múltiples versiones de la misma library
- Libraries incluidas múltiples veces

**Optimizaciones:**
- Usar versiones minificadas en producción
- Implementar code splitting
- Lazy load componentes no críticos
- Tree shaking para eliminar código no usado
- Usar modern bundles (ES modules)
- Reducir polyfills innecesarios

### 4. Análisis Detallado de Imágenes

Inventario completo de imágenes:

**Formatos:**
```
Contar por formato:
- JPEG/JPG: [N]
- PNG: [N]
- WebP: [N]
- AVIF: [N]
- SVG: [N]
- GIF: [N]
- ICO (favicon): [N]
```

**Técnicas de optimización presentes:**
- Lazy loading (`loading="lazy"`)
- Responsive images (`srcset`, `<picture>`)
- Dimensiones especificadas (width/height)

**Análisis de URLs:**
- CDN usage
- Versioning/cache busting
- Naming conventions

**Estimación de tamaño:**
- Basado en naming patterns
- Identificar imágenes potencialmente grandes (hero, full-width, etc.)

**Optimizaciones:**
- Migrar JPG/PNG a WebP o AVIF
- Implementar lazy loading universal
- Usar responsive images para todos los breakpoints
- Optimizar SVG (SVGO)
- Considerar sprites para iconos
- Usar placeholders (blur-up, LQIP)

### 5. Análisis de Fuentes Web

Detectar y analizar fuentes:

**Proveedores:**
- Google Fonts
- Adobe Fonts (Typekit)
- Custom fonts
- System fonts

**Para cada familia:**
- Nombre de la fuente
- Variantes cargadas (weights, styles)
- Formato (woff2, woff, ttf, otf)
- Método de carga

**Verificaciones:**
- Cantidad de variantes (ideal: ≤4 por familia)
- Uso de formatos modernos (woff2)
- Subsetting aplicado
- Preload para fuentes críticas
- font-display strategy

**Optimizaciones:**
- Reducir variantes de fuentes (solo las necesarias)
- Usar solo woff2 para navegadores modernos
- Subset fonts (solo caracteres usados)
- Implementar font-display: swap
- Preload fuentes críticas
- Considerar system fonts stack

### 6. Análisis de Recursos Third-Party

Clasificar y analizar recursos de terceros:

**Categorías:**
```
📊 Analytics & Tracking:
  - Google Analytics
  - Google Tag Manager
  - Hotjar, Mixpanel, etc.

📱 Social Media:
  - Facebook SDK
  - Twitter widgets
  - Instagram embeds

💬 Chat & Support:
  - Intercom
  - Zendesk
  - Drift

🎯 Advertising:
  - Google Ads
  - Facebook Pixel
  - Otros ad networks

📚 Content Delivery:
  - YouTube embeds
  - Google Maps
  - Vimeo

🔧 Utilities:
  - CDNs (jsdelivr, cdnjs, unpkg)
  - ReCAPTCHA
  - Payment gateways
```

**Por cada servicio:**
- Recursos cargados
- Dependencias
- Impact estimado en performance
- Privacy implications

**Optimizaciones:**
- Lazy load widgets sociales (facades)
- Combinar tracking scripts en Tag Manager
- Usar conexiones async para third-parties
- Implementar consent management
- Self-host recursos críticos

### 7. Análisis de Duplicación

Detectar recursos duplicados o redundantes:

**Verificar:**
- Misma library cargada múltiples veces
- Diferentes versiones de la misma library
- CSS con reglas duplicadas
- Imágenes idénticas con nombres diferentes

**Ejemplo de problema:**
```
❌ jquery-3.6.0.js
❌ jquery.min.js (3.5.1)
→ Conflicto de versiones, elegir una
```

### 8. Análisis de Bundle Strategy

Evaluar estrategia de bundling:

**Patrones a detectar:**
- Single bundle vs multiple bundles
- Vendor bundle separado
- Code splitting por ruta
- Lazy loading chunks

**Naming patterns:**
```
main.js, main.[hash].js          → Main bundle
vendor.js, vendor.[hash].js      → Libraries bundle
[route].[hash].js               → Code split by route
chunk.[id].[hash].js            → Dynamic chunks
```

**Evaluación:**
- ✅ Multiple bundles con code splitting
- ⚠️ Algunos bundles pero sin lazy loading
- ❌ Single large bundle

### 9. Análisis de Caching Strategy

Buscar indicadores de cache strategy:

**Verificar:**
- Cache busting (hashed filenames)
- Versioning en query strings
- Immutable resources

**Patrones:**
```
✅ main.a1b2c3d4.js              (hash en filename)
✅ styles.css?v=1.2.3            (query string versioning)
⚠️ script.js?t=1234567890       (timestamp, menos eficiente)
❌ script.js                      (sin cache busting)
```

### 10. Análisis de CDN Usage

Detectar uso de CDNs:

**CDNs comunes:**
- Cloudflare
- Amazon CloudFront
- Fastly
- Google Cloud CDN
- jsDelivr, cdnjs, unpkg (para libraries)

**Evaluación:**
- Recursos servidos desde CDN vs origin
- Multiple CDN domains (puede afectar performance)
- Geo-distribution indicators

## Output Format

```markdown
# Análisis de Recursos
**URL:** [URL]
**Fecha:** [Fecha]

## Resumen Ejecutivo

**Total de Recursos:** [N]
**Peso Estimado Total:** [X] MB
**Requests HTTP:** [N]

| Tipo | Cantidad | Peso Estimado |
|------|----------|---------------|
| CSS | [N] | [X] KB |
| JavaScript | [N] | [X] KB |
| Imágenes | [N] | [X] MB |
| Fuentes | [N] | [X] KB |
| Third-party | [N] | [X] KB |
| Otros | [N] | [X] KB |

---

## 1. CSS Resources

### Archivos Externos ([N] files)

| # | Archivo | Ubicación | Media | Optimizado |
|---|---------|-----------|-------|------------|
| 1 | [URL] | head | all | ✅ / ❌ |
| 2 | [URL] | head | screen | ✅ / ❌ |

**CSS Inline:** [N] blocks, ~[X] KB

**Frameworks detectados:**
- [Lista de frameworks/libraries]

**Problemas identificados:**
- [ ] CSS no minificado: [N] archivos
- [ ] CSS duplicado entre archivos
- [ ] Demasiados archivos externos ([N] > 5)
- [ ] CSS inline excesivo

**Recomendaciones:**
1. Combinar [N] archivos CSS en uno
2. Minificar archivos no optimizados
3. Extraer critical CSS e inline
4. [Otras recomendaciones]

**Score:** [X]/25

---

## 2. JavaScript Resources

### Archivos Externos ([N] files)

| # | Archivo | Ubicación | Atributos | Tamaño Est. |
|---|---------|-----------|-----------|-------------|
| 1 | [URL] | head | defer | ~[X] KB |
| 2 | [URL] | body | async | ~[X] KB |

**Scripts Inline:** [N] blocks

**Libraries/Frameworks detectados:**
```
📦 [React 18.2.0]
📦 [jQuery 3.6.0]
📦 [Lodash 4.17.21]
[etc.]
```

**Problemas identificados:**
- [ ] Scripts no minificados: [N]
- [ ] Múltiples versiones de [library]
- [ ] Scripts bloqueantes: [N]
- [ ] Libraries obsoletas: [lista]
- [ ] Código duplicado

**Bundle Strategy:** ✅ Code splitting / ⚠️ Parcial / ❌ Single bundle

**Recomendaciones:**
1. Actualizar libraries obsoletas
2. Remover [library] duplicada
3. Implementar code splitting
4. Tree shaking para reducir bundle size
5. [Otras recomendaciones]

**Score:** [X]/25

---

## 3. Image Resources

### Inventario por Formato

| Formato | Cantidad | Uso Recomendado |
|---------|----------|-----------------|
| JPEG | [N] | Fotos, imágenes complejas |
| PNG | [N] | Imágenes con transparencia |
| WebP | [N] | ✅ Formato moderno |
| AVIF | [N] | ✅ Formato más moderno |
| SVG | [N] | Iconos, logos, gráficos |
| GIF | [N] | ⚠️ Considerar video en su lugar |

**Optimizaciones presentes:**
- Lazy loading: [N]/[Total] ([X]%)
- Responsive (srcset): [N]/[Total] ([X]%)
- Dimensiones especificadas: [N]/[Total] ([X]%)

**Recomendaciones prioritarias:**
1. Convertir [N] imágenes JPG/PNG a WebP
2. Implementar lazy loading en [N] imágenes
3. Agregar srcset a [N] imágenes
4. Especificar dimensiones en [N] imágenes (prevenir CLS)

**Score:** [X]/20

---

## 4. Web Fonts

**Fuentes cargadas:**

### [Familia de fuente 1]
- Proveedor: [Google Fonts / Custom / etc.]
- Variantes: [N] (weights: 400, 700; styles: normal, italic)
- Formato: woff2 ✅ / woff ⚠️ / ttf ❌
- Estrategia: [preload / normal / etc.]

### [Familia de fuente 2]
- [Detalles]

**Total variantes:** [N]
**Peso total estimado:** [X] KB

**Optimizaciones presentes:**
- font-display: ✅ swap / ❌ falta
- Preconnect: ✅ / ❌
- Preload: ✅ / ❌
- Subsetting: ✅ / ❌ / Desconocido

**Recomendaciones:**
1. Reducir variantes a [N] (eliminar weights no usados)
2. Implementar font-display: swap
3. Preload fuentes críticas
4. Considerar system fonts para texto body

**Score:** [X]/10

---

## 5. Third-Party Resources

### Por Categoría

**📊 Analytics & Tracking ([N] services)**
```
- Google Analytics
  - ga.js (~45 KB)
  - Impact: Medium
  - Recomendación: Migrar a GA4, usar GTM
```

**📱 Social Media ([N] services)**
```
- Facebook SDK
  - Impact: Alto
  - Recomendación: Lazy load con facade
```

**💬 Chat & Support ([N] services)**
```
- [Details]
```

**🎯 Advertising ([N] services)**
```
- [Details]
```

**Peso total third-party:** ~[X] MB ([X]% del total)

**Recomendaciones:**
1. Lazy load widgets no críticos
2. Implementar facades para embeds pesados
3. Consolidar tracking en Tag Manager
4. Self-host scripts críticos

**Score:** [X]/10

---

## 6. Duplicación y Redundancia

**Recursos duplicados encontrados:**

```
❌ Problema: jQuery cargado 2 veces
   - /js/jquery-3.6.0.js
   - https://code.jquery.com/jquery-3.5.1.min.js
   → Solución: Usar solo una versión

❌ Problema: CSS framework duplicado
   - [Detalles]
```

**Impacto:** ~[X] KB desperdiciados

---

## 7. Bundle & Code Splitting Analysis

**Estrategia detectada:** [Descripción]

**Bundles identificados:**
```
main.[hash].js        ~[X] KB
vendor.[hash].js      ~[X] KB
[route].[hash].js     ~[X] KB
```

**Evaluación:**
- Code splitting: ✅ / ❌
- Lazy loading: ✅ / ❌
- Vendor separation: ✅ / ❌

**Recomendaciones:**
- [Lista de mejoras en bundling strategy]

---

## 8. Caching Strategy

**Implementación:**
- Cache busting (hashed filenames): ✅ [N] recursos / ❌
- Query string versioning: [N] recursos
- Sin versioning: ❌ [N] recursos

**Evaluación:** ✅ Excelente / ⚠️ Parcial / ❌ Pobre

---

## 9. CDN Usage

**CDNs detectados:**
- [Lista de CDNs y recursos servidos]

**Cobertura:**
- Recursos en CDN: [N]/[Total] ([X]%)
- Recursos en origin: [N]/[Total] ([X]%)

**Recomendación:** [Sugerencias sobre CDN usage]

---

## Resumen de Optimizaciones

### 🔴 Alta Prioridad (Máximo Impacto)

1. **Optimizar JavaScript**
   - Problema: [X] KB de JS no optimizado
   - Solución: Minificar, tree shake, code split
   - Ahorro: ~[X] KB

2. **Convertir imágenes a WebP**
   - Problema: [N] imágenes en JPG/PNG
   - Solución: Convertir a WebP
   - Ahorro: ~[X] KB ([X]% de reducción)

3. **[Otra optimización]**

### 🟡 Media Prioridad

1. **Reducir fuentes web**
   - [Detalles]

2. **Optimizar third-parties**
   - [Detalles]

### 🟢 Baja Prioridad

1. **[Optimización menor]**

---

## Benchmarks & Comparación

| Métrica | Actual | Óptimo | Después de optimizar |
|---------|--------|--------|----------------------|
| Total requests | [N] | <50 | ~[N] |
| Total weight | [X] MB | <2 MB | ~[X] MB |
| CSS weight | [X] KB | <100 KB | ~[X] KB |
| JS weight | [X] KB | <500 KB | ~[X] KB |
| Images weight | [X] MB | <1 MB | ~[X] MB |

**Mejora potencial:** ~[X]% reducción en peso total

---

## Score Final: [X]/100

| Categoría | Score | Peso |
|-----------|-------|------|
| CSS Optimization | [X]/25 | 25% |
| JS Optimization | [X]/25 | 25% |
| Image Optimization | [X]/20 | 20% |
| Fonts Optimization | [X]/10 | 10% |
| Third-Party Management | [X]/10 | 10% |
| Caching & CDN | [X]/10 | 10% |
```

## Ejemplos de Uso

### Ejemplo 1: Auditoría Completa
```
Usuario: Analiza todos los recursos de https://www.ejemplo.com
```

### Ejemplo 2: Enfoque Específico
```
Usuario: Revisa las imágenes y JavaScript de mi sitio para optimización
```

### Ejemplo 3: Identificar Peso
```
Usuario: ¿Por qué mi sitio pesa tanto? Identifica los recursos más pesados
```

## Consideraciones Importantes

### Priorización

1. **JavaScript** - Mayor impacto en interactividad
2. **Imágenes** - Mayor impacto en peso total
3. **CSS** - Impacto en render blocking
4. **Fuentes** - Impacto en FOUT/FOIT
5. **Third-parties** - Impacto variable, riesgo de privacidad

### Limitaciones

Este skill analiza HTML estático. NO puede:
- Descargar archivos para medir tamaño exacto
- Ejecutar JavaScript para ver recursos cargados dinámicamente
- Analizar contenido de archivos (detectar código no usado)
- Medir impacto real en performance

### Complementos

Combinar con:
- `page-speed-analyzer` - contexto de performance general
- `image-analyzer` - análisis específico de imágenes
- `lighthouse-runner` - métricas reales de impacto
