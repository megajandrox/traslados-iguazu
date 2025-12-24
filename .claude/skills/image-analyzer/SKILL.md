---
name: image-analyzer
description: Analiza imágenes en páginas web incluyendo atributos alt text, dimensiones especificadas, formatos de archivo, lazy loading, y responsive images con srcset. Usa este skill cuando optimices imágenes o diagnostiques problemas relacionados con accesibilidad o performance de imágenes.
allowed-tools: [WebFetch, Grep]
---

# Image Analyzer

## Propósito

Este skill proporciona un análisis exhaustivo de todas las imágenes en una página web, evaluando aspectos de accesibilidad (texto alternativo), performance (lazy loading, formatos), y responsive design (srcset), identificando oportunidades de optimización.

## Instrucciones

### 1. Inventario Completo de Imágenes

Extraer todas las imágenes del HTML:

**Elementos a buscar:**
- `<img>` tags
- `<picture>` elements con `<source>`
- Imágenes en CSS inline (background-image)
- `<svg>` inline
- Iconos como `<link rel="icon">`

**Para cada `<img>` capturar:**
- `src` attribute (URL de la imagen)
- `alt` attribute (texto alternativo)
- `width` y `height` attributes
- `loading` attribute (lazy, eager, auto)
- `srcset` attribute (responsive images)
- `sizes` attribute
- Class y otros atributos relevantes

### 2. Análisis de Texto Alternativo (Alt Text)

El alt text es crítico para accesibilidad y SEO.

**Categorización:**

**✅ Alt text excelente:**
- Descriptivo del contenido/función de la imagen
- Conciso (< 125 caracteres ideal)
- Contextualmente relevante
- No redundante con texto circundante

**⚠️ Alt text problemático:**
- Muy genérico: "imagen", "foto", "picture", "img"
- Muy largo (> 125 caracteres)
- Nombre de archivo: "IMG_1234.jpg", "photo.png"
- Redundante con caption visible
- Keywords stuffing

**❌ Alt text ausente:**
- No tiene atributo alt
- Requiere corrección inmediata

**✅ Alt vacío apropiado:**
- `alt=""` para imágenes decorativas
- Correcto cuando la imagen no aporta información

**Casos especiales:**

**Imágenes funcionales (botones, links):**
```html
✅ <img src="search.svg" alt="Buscar">
❌ <img src="search.svg" alt="Icono de búsqueda">
```

**Imágenes informativas:**
```html
✅ <img src="chart.png" alt="Ventas incrementaron 25% en Q4 2024">
❌ <img src="chart.png" alt="Gráfico">
```

**Imágenes decorativas:**
```html
✅ <img src="decoration.svg" alt="">
❌ <img src="decoration.svg" alt="Decoración">
```

### 3. Análisis de Dimensiones

Verificar si las imágenes tienen width y height especificados:

**Por qué es importante:**
- Previene Cumulative Layout Shift (CLS)
- El navegador puede reservar espacio antes de cargar la imagen
- Mejora Core Web Vitals

**Verificar:**
```html
✅ <img src="..." width="800" height="600" alt="...">
✅ <img src="..." style="width: 100%; aspect-ratio: 16/9" alt="...">
⚠️ <img src="..." style="width: 100%" alt="...">  (sin height)
❌ <img src="..." alt="...">  (sin dimensiones)
```

**CSS alternativo (moderno):**
```css
img {
  aspect-ratio: 16/9;
  width: 100%;
  height: auto;
}
```

### 4. Análisis de Formatos de Imagen

Identificar formato basado en extensión del archivo:

**Formatos detectados:**

**JPEG/JPG:**
- Uso: Fotografías, imágenes con muchos colores
- Ventajas: Buena compresión, ampliamente soportado
- Desventajas: Sin transparencia, lossy

**PNG:**
- Uso: Imágenes con transparencia, gráficos simples
- Ventajas: Transparencia alpha, lossless
- Desventajas: Archivos más pesados que JPG

**WebP:**
- Uso: Reemplazo moderno de JPG/PNG
- Ventajas: Mejor compresión, transparencia, moderno
- Desventajas: No soportado en navegadores muy antiguos
- **✅ RECOMENDADO** para nuevas implementaciones

**AVIF:**
- Uso: Formato más moderno
- Ventajas: Mejor compresión que WebP
- Desventajas: Soporte más limitado
- **✅ RECOMENDADO** con fallback

**SVG:**
- Uso: Logos, iconos, gráficos vectoriales
- Ventajas: Escalable, pequeño para gráficos simples
- Desventajas: No apropiado para fotografías

**GIF:**
- Uso: Animaciones simples
- Ventajas: Soportado universalmente
- Desventajas: Compresión pobre, paleta limitada
- **⚠️ Considerar** usar video en su lugar para animaciones

**Recomendaciones por formato:**
```
❌ .jpg / .png → ✅ Convertir a WebP (ahorro ~30%)
❌ .gif animado → ✅ Convertir a video MP4 (ahorro ~80%)
✅ .svg para iconos/logos
✅ .webp con fallback a jpg/png
```

### 5. Análisis de Lazy Loading

Verificar implementación de lazy loading:

**Atributo loading:**
```html
✅ <img src="..." loading="lazy" alt="...">
⚠️ <img src="..." loading="eager" alt="...">
❌ <img src="..." alt="...">  (sin lazy loading)
```

**Valores:**
- `lazy` - Carga diferida (cuando imagen entra en viewport)
- `eager` - Carga inmediata (por defecto)
- `auto` - Browser decide

**Estrategia recomendada:**
- Above the fold (primeras ~2 imágenes): SIN lazy loading
- Below the fold: CON lazy loading="lazy"
- Background images: considerar Intersection Observer

**Conteo:**
- Total de imágenes con `loading="lazy"`
- Imágenes que deberían tener lazy loading
- Imágenes que NO deberían (above the fold)

### 6. Análisis de Responsive Images

Verificar uso de srcset y picture element:

**srcset attribute:**
```html
✅ <img src="image.jpg"
       srcset="image-400w.jpg 400w,
               image-800w.jpg 800w,
               image-1200w.jpg 1200w"
       sizes="(max-width: 600px) 100vw, 50vw"
       alt="...">
```

**Beneficios:**
- Sirve imágenes apropiadas por tamaño de pantalla
- Reduce peso en móvil
- Mejora performance

**Picture element (art direction):**
```html
✅ <picture>
     <source media="(min-width: 800px)" srcset="wide.jpg">
     <source media="(min-width: 400px)" srcset="medium.jpg">
     <img src="narrow.jpg" alt="...">
   </picture>
```

**Verificar:**
- Cuántas imágenes usan srcset
- Cuántas usan picture
- Oportunidades para implementar responsive images

### 7. Análisis de Imagen en Context

**Logos:**
- Formato preferido: SVG (escalable)
- Fallback: PNG con transparencia
- Alt text: Nombre de la empresa

**Iconos:**
- Formato preferido: SVG inline o icon font
- Alt: Describir función, no apariencia

**Hero images:**
- Deben tener dimensiones especificadas (prevenir CLS)
- Considerar multiple resolutions (srcset)
- Formato: WebP con fallback JPG

**Thumbnails:**
- Lazy loading recomendado
- srcset para diferentes densidades de pantalla

**Imágenes de productos (e-commerce):**
- Alt descriptivo (marca, modelo, características)
- Multiple images con picture/srcset
- Zoom de alta resolución

### 8. Detección de Problemas Comunes

**Problemas de accesibilidad:**
- Imágenes sin alt
- Alt genérico o no descriptivo
- Imágenes funcionales sin alt apropiado
- Imágenes decorativas con alt (debería estar vacío)

**Problemas de performance:**
- Sin lazy loading en imágenes below the fold
- Sin dimensiones (causa CLS)
- Formatos antiguos (jpg/png cuando podría ser webp)
- Imágenes no responsive (mismo tamaño para mobile/desktop)

**Problemas de implementación:**
- URLs relativas que pueden no resolver
- Links rotos (detectable parcialmente)
- Múltiples versiones sin srcset

### 9. Estimación de Tamaño y Peso

Basado en patrones de URL, intentar estimar:

**Indicadores de tamaño en nombre:**
```
image-1200x800.jpg  → 1200x800px
thumb-sm.jpg        → thumbnail pequeño
hero-full.jpg       → imagen grande
@2x.jpg            → retina (doble resolución)
```

**Estimación de peso:**
- Thumbnail (~20-50 KB)
- Imagen mediana (~100-300 KB)
- Hero/full (~300-800 KB)
- No optimizada (> 1 MB) ⚠️

### 10. Recomendaciones de Optimización

Para cada imagen o categoría, sugerir:

**Inmediatas:**
- Agregar alt text faltante
- Agregar dimensiones (width/height)
- Implementar lazy loading

**Performance:**
- Convertir a WebP
- Implementar srcset
- Comprimir imágenes grandes

**Avanzadas:**
- Usar picture para art direction
- Implementar AVIF con fallback
- Usar CDN con optimización automática
- Considerar blur-up placeholder

## Output Format

```markdown
# Análisis de Imágenes
**URL:** [URL]
**Fecha:** [Fecha]

## Resumen Ejecutivo

**Total de imágenes:** [N]
**Score General:** [X]/100

| Categoría | ✅ | ⚠️ | ❌ |
|-----------|-----|-----|-----|
| Alt text | [N] | [N] | [N] |
| Dimensiones | [N] | [N] | [N] |
| Lazy loading | [N] | [N] | [N] |
| Formato | [N] | [N] | [N] |
| Responsive | [N] | [N] | [N] |

---

## 1. Inventario de Imágenes

### Por Formato

| Formato | Cantidad | % | Recomendación |
|---------|----------|---|---------------|
| JPG | [N] | [X]% | Convertir a WebP |
| PNG | [N] | [X]% | Convertir a WebP |
| WebP | [N] | [X]% | ✅ Óptimo |
| AVIF | [N] | [X]% | ✅ Óptimo |
| SVG | [N] | [X]% | ✅ Para vectores |
| GIF | [N] | [X]% | ⚠️ Considerar video |

---

## 2. Análisis de Accesibilidad (Alt Text)

**Estadísticas:**
- Con alt descriptivo: [N] ([X]%) ✅
- Con alt problemático: [N] ([X]%) ⚠️
- Sin alt: [N] ([X]%) ❌
- Alt vacío (decorativas): [N] ✅

### Imágenes sin Alt Text ❌

| # | Imagen | URL |
|---|--------|-----|
| 1 | [descripción] | [src] |
| 2 | [descripción] | [src] |

**Acción requerida:** Agregar alt text descriptivo

### Imágenes con Alt Problemático ⚠️

| # | Imagen | Alt Actual | Problema |
|---|--------|------------|----------|
| 1 | [src] | "imagen" | Demasiado genérico |
| 2 | [src] | "IMG_1234.jpg" | Nombre de archivo |
| 3 | [src] | "..." (150 chars) | Demasiado largo |

**Recomendaciones:**
- [Lista de alt texts sugeridos]

**Score Alt Text:** [X]/30

---

## 3. Dimensiones y Layout Shift

**Estadísticas:**
- Con width y height: [N] ([X]%) ✅
- Solo width o height: [N] ([X]%) ⚠️
- Sin dimensiones: [N] ([X]%) ❌

### Imágenes sin Dimensiones (Riesgo CLS)

| # | Imagen | Acción |
|---|--------|--------|
| 1 | [src] | Agregar width="X" height="Y" |
| 2 | [src] | Agregar aspect-ratio CSS |

**Impacto:**
- Riesgo de Cumulative Layout Shift: Alto / Medio / Bajo
- Core Web Vitals afectados: ⚠️ CLS

**Score Dimensiones:** [X]/20

---

## 4. Lazy Loading

**Estadísticas:**
- Con loading="lazy": [N] ([X]%)
- Sin lazy loading: [N] ([X]%)
- Above the fold (OK sin lazy): [N]

**Análisis:**
- Imágenes below the fold sin lazy: [N] ❌
- Oportunidad de ahorro: ~[X] KB en carga inicial

### Implementar Lazy Loading

```html
<!-- Agregar a estas imágenes: -->
<img src="image1.jpg" loading="lazy" alt="...">
<img src="image2.jpg" loading="lazy" alt="...">
...
```

**Impacto estimado:**
- Reducción de carga inicial: [X]%
- Mejora en LCP: ✅

**Score Lazy Loading:** [X]/20

---

## 5. Formatos de Imagen

### Oportunidades de Optimización

**JPG → WebP ([N] imágenes)**
- Ahorro estimado: ~30% ([X] KB)
- Implementación:
  ```html
  <picture>
    <source srcset="image.webp" type="image/webp">
    <img src="image.jpg" alt="...">
  </picture>
  ```

**PNG → WebP ([N] imágenes)**
- Ahorro estimado: ~30-50% ([X] KB)

**GIF → Video ([N] imágenes)**
- Ahorro estimado: ~80% ([X] KB)
- Implementación:
  ```html
  <video autoplay loop muted playsinline>
    <source src="animation.mp4" type="video/mp4">
  </video>
  ```

**Uso de SVG:**
- Logos/iconos en SVG: [N] ✅
- Logos/iconos que deberían ser SVG: [N] ⚠️

**Score Formatos:** [X]/15

---

## 6. Responsive Images

**Estadísticas:**
- Con srcset: [N] ([X]%)
- Con picture element: [N] ([X]%)
- Sin responsive strategy: [N] ([X]%)

### Implementar Responsive Images

**Para imágenes hero/destacadas:**
```html
<img src="hero.jpg"
     srcset="hero-400w.jpg 400w,
             hero-800w.jpg 800w,
             hero-1200w.jpg 1200w"
     sizes="100vw"
     alt="...">
```

**Para imágenes de contenido:**
```html
<img src="content.jpg"
     srcset="content-400w.jpg 400w,
             content-800w.jpg 800w"
     sizes="(max-width: 600px) 100vw, 50vw"
     alt="...">
```

**Beneficio:**
- Ahorro en mobile: ~[X]% del peso de imágenes

**Score Responsive:** [X]/15

---

## 7. Detalles de Imágenes Críticas

### Hero Image

**URL:** `[src]`
- Alt text: ✅ / ⚠️ / ❌
- Dimensiones: ✅ / ❌
- Lazy loading: ❌ (correcto, above the fold)
- Formato: [formato actual] → ⚠️ Recomendar WebP
- Responsive: ✅ srcset / ❌ fixed size

### Logo

**URL:** `[src]`
- Formato: [formato] → ✅ SVG recomendado
- Alt text: ✅ "[nombre empresa]" / ❌

### Product Images (si aplica)

[Lista de imágenes de productos con análisis individual]

---

## 8. Problemas Detectados

### 🔴 Críticos (Accesibilidad)

1. **[N] imágenes sin alt text**
   - Impacto: Inaccesible para usuarios de lectores de pantalla
   - Prioridad: MÁXIMA
   - Solución: Agregar alt descriptivo a cada imagen

### 🟡 Importantes (Performance)

1. **[N] imágenes sin lazy loading**
   - Impacto: Carga inicial pesada ([X] KB innecesarios)
   - Solución: Agregar loading="lazy" a imágenes below the fold

2. **[N] imágenes sin dimensiones**
   - Impacto: Cumulative Layout Shift (CLS)
   - Solución: Agregar width y height attributes

3. **[N] imágenes en formatos antiguos**
   - Impacto: Peso excesivo (+[X] KB)
   - Solución: Convertir a WebP con fallback

### 🟢 Optimizaciones (Mejoras)

1. **Implementar responsive images**
   - Beneficio: Ahorro en mobile
   - Solución: Usar srcset

---

## 9. Checklist de Optimización

### Accesibilidad
- [ ] Todas las imágenes tienen alt text
- [ ] Alt text es descriptivo (no genérico)
- [ ] Imágenes decorativas tienen alt=""
- [ ] Imágenes funcionales describen la acción

### Performance
- [ ] Imágenes below the fold tienen loading="lazy"
- [ ] Todas las imágenes tienen width/height
- [ ] Formatos modernos (WebP/AVIF) implementados
- [ ] Lazy loading implementado

### Responsive
- [ ] Imágenes grandes usan srcset
- [ ] Picture element para art direction
- [ ] Sizes attribute apropiado

### Formatos
- [ ] SVG para logos e iconos
- [ ] WebP para fotografías
- [ ] No hay GIFs animados grandes

**Completado:** [X]/[Total] ítems

---

## 10. Recomendaciones Prioritarias

### Fase 1: Accesibilidad (Urgente)
1. Agregar alt text a [N] imágenes
2. Mejorar [N] alt texts problemáticos

### Fase 2: Core Web Vitals (Alta Prioridad)
1. Agregar dimensiones a [N] imágenes (prevenir CLS)
2. Implementar lazy loading en [N] imágenes

### Fase 3: Optimización (Media Prioridad)
1. Convertir [N] imágenes a WebP
2. Implementar srcset en [N] imágenes principales
3. Optimizar/comprimir imágenes grandes

### Fase 4: Avanzado (Opcional)
1. Implementar AVIF con fallback
2. Blur-up placeholders
3. CDN con optimización automática

---

## Impacto Estimado de Optimizaciones

| Optimización | Ahorro Estimado | Mejora |
|--------------|-----------------|--------|
| WebP conversion | ~[X] KB | Performance ⬆ |
| Lazy loading | ~[X] KB (initial) | LCP ⬆ |
| Dimensiones | N/A | CLS ⬆ |
| Responsive images | ~[X] KB (mobile) | Mobile perf ⬆ |

**Total ahorro potencial:** ~[X] KB ([X]%)

**Métricas que mejorarán:**
- ✅ LCP (Largest Contentful Paint)
- ✅ CLS (Cumulative Layout Shift)
- ✅ Accesibilidad (WCAG compliance)
- ✅ Mobile performance

---

## Score Final: [X]/100

| Categoría | Score | Peso |
|-----------|-------|------|
| Alt Text (Accesibilidad) | [X]/30 | 30% |
| Dimensiones (CLS) | [X]/20 | 20% |
| Lazy Loading | [X]/20 | 20% |
| Formatos Modernos | [X]/15 | 15% |
| Responsive Images | [X]/15 | 15% |
```

## Ejemplos de Uso

### Ejemplo 1: Auditoría Completa
```
Usuario: Analiza todas las imágenes de https://www.ejemplo.com
```

### Ejemplo 2: Enfoque Accesibilidad
```
Usuario: Verifica si las imágenes de mi sitio son accesibles
```

### Ejemplo 3: Optimización Performance
```
Usuario: ¿Cómo puedo optimizar las imágenes para mejorar la velocidad?
```

## Consideraciones Importantes

### Priorización

1. **Accesibilidad primero:** Alt text es requisito legal y ético
2. **Core Web Vitals:** Dimensiones y lazy loading
3. **Performance:** Formatos modernos y compresión
4. **Responsive:** Optimización por dispositivo

### Limitaciones

Este skill puede:
- Analizar HTML de imágenes
- Verificar atributos presentes
- Sugerir optimizaciones basadas en patterns

Este skill NO puede:
- Descargar imágenes para verificar dimensiones reales
- Medir peso exacto de archivos
- Verificar calidad de compresión
- Analizar contenido visual de la imagen

Para análisis completo, combinar con:
- Herramientas de optimización (ImageOptim, Squoosh)
- Lighthouse (métricas reales)
- Manual testing para alt text quality
