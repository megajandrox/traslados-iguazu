# Bug Tracker - Imágenes y Optimización Visual
**Sitio:** https://trasladosiguazutours.com
**Fuente:** 04-reporte-imagenes-trasladosiguazutours.md
**Fecha:** 2025-12-23
**Score:** 28/100

---

## Resumen Ejecutivo

| Métrica | Valor |
|---------|-------|
| Total de imágenes | 27 |
| Total de bugs | 6 |
| 🔴 Críticos | 4 |
| 🟡 Importantes | 1 |
| 🟢 Mejoras | 1 |
| Tiempo estimado total | ~8-10 horas |

**Distribución de problemas:**
- Alt text ausente: 24 imágenes (89%)
- Sin dimensiones: 19 imágenes (70%)
- Sin lazy loading: 24 imágenes (89% de las que deberían tenerlo)
- Formato JPG a convertir: 11 imágenes (41%)

---

## Bugs Críticos (🔴)

### IMG-001: Alt Text Ausente en 89% de Imágenes
**Categoría:** Accesibilidad
**Prioridad:** 🔴 Crítica
**Subcategoría:** WCAG 2.1 Nivel A - Criterio 1.1.1
**Tiempo estimado:** 2.5 horas
**Dificultad:** Fácil

**Descripción:**
24 de 27 imágenes (89%) no tienen atributo alt, violando gravemente WCAG 2.1 Nivel A.

**Impacto:**
- Violación crítica de accesibilidad web
- Usuarios con lectores de pantalla no pueden acceder al contenido visual
- Penalización en rankings de Google (accesibilidad es factor de ranking)
- Pérdida total de oportunidades SEO en Google Images
- Riesgo legal en jurisdicciones con leyes de accesibilidad

**Solución:**
Agregar atributo alt descriptivo a todas las imágenes.

**Código requerido por categoría:**

```html
<!-- LOGO (2 instancias: header + footer) -->
<img src="logo-512-site.webp" alt="Traslados Iguazú Tours">

<!-- GALERÍA CATARATAS (6 imágenes) -->
<img src="iguazu-falls-awe-inspiring.webp" alt="Vista panorámica de las Cataratas del Iguazú desde el lado argentino">
<img src="cataratas-iguazu.jpg" alt="Las imponentes Cataratas del Iguazú rodeadas de selva subtropical">
<img src="catamaran-iguazu.jpg" alt="Catamarán acercándose a las Cataratas del Iguazú en excursión Gran Aventura">
<img src="iguazu-falls-7th-wonder.webp" alt="Cataratas del Iguazú, una de las 7 Maravillas Naturales del Mundo">
<img src="iguazu-falls-rainbow.webp" alt="Arcoíris sobre las Cataratas del Iguazú en día soleado">
<img src="iguazu-tiered-falls.webp" alt="Cataratas del Iguazú mostrando sus múltiples niveles y saltos de agua">

<!-- GALERÍA RUINAS SAN IGNACIO (6 imágenes) -->
<img src="Iguazu-san-ignacio-ruinas-1.webp" alt="Ruinas de San Ignacio Miní, misiones jesuíticas guaraníes en Misiones, Argentina">
<img src="ruinas-San-ignacio-1.jpg" alt="Arcos de piedra de las antiguas misiones jesuíticas de San Ignacio Miní">
<img src="san-ignacio-2.jpg" alt="Estructura principal de las Ruinas de San Ignacio Miní con vegetación circundante">
<img src="San_Ignacio_Mini-2.jpg" alt="Vista lateral de las construcciones jesuíticas en San Ignacio Miní">
<img src="san-ignacio2.jpg" alt="Detalle arquitectónico de las Ruinas de San Ignacio, Patrimonio de la Humanidad">
<img src="IMG-20240403-WA0033.jpg" alt="Grupo de turistas visitando las Ruinas de San Ignacio Miní">

<!-- GALERÍA MINAS DE WANDA (5 imágenes) -->
<img src="Minas_de_Wanda_Argentina.webp" alt="Minas de Wanda, yacimiento de piedras semipreciosas en Misiones, Argentina">
<img src="minas-de-wanda-argentina-7.jpg" alt="Formaciones de cuarzo y amatista en las Minas de Wanda">
<img src="Minas-Wanda.jpg" alt="Interior de las Minas de Wanda mostrando geodas de amatista">
<img src="Paseo_894165356.jpg" alt="Paseo guiado por las Minas de Wanda, excursión desde Puerto Iguazú">
<img src="Minas-de-Wanda.jpg" alt="Entrada a las Minas de Wanda con exhibición de piedras preciosas">

<!-- GALERÍA PARQUE DAS AVES (4 imágenes) -->
<img src="71157-Bird-Park-1.webp" alt="Parque das Aves, santuario de aves exóticas en Foz de Iguazú, Brasil">
<img src="Parque-das-aves-1.jpg" alt="Aves tropicales en su hábitat natural en el Parque das Aves">
<img src="parque-das-aves-foz-do-iguazu-1.jpg" alt="Tucán en el Parque das Aves de Foz de Iguazú">
<img src="parque-de-las-aves-1.jpg" alt="Guacamayos en el Parque das Aves, atracción turística cerca de las Cataratas">

<!-- GALERÍA LA ARIPUCA (2 imágenes) -->
<img src="la-aripuca-1.jpg" alt="La Aripuca, estructura de madera gigante inspirada en trampas guaraníes, Puerto Iguazú">
<img src="la-aripuca-iguazu-falls-5.jpg" alt="La Aripuca, atracción cultural mostrando arquitectura guaraní tradicional">

<!-- COLABORADORES (3 imágenes) -->
<img src="adventure.jpg" alt="Logo de empresa colaboradora Adventure">
<img src="icono-remiseria.webp" alt="Icono de remisería y servicios de transporte">
<img src="[nombre-colaborador].jpg" alt="Logo de [nombre empresa colaboradora]">

<!-- TESTIMONIOS - AVATARES (4 imágenes) -->
<img src="Gemini_Generated_Image_ev16pyev16pyev16.png" alt="Avatar de Santiago Gorostiaga de Córdoba">
<img src="[avatar-2].png" alt="Avatar de Florencia Benavidez de Mendoza">
<img src="[avatar-3].png" alt="Avatar de Martín Ledesma de Buenos Aires">
<img src="[avatar-4].png" alt="Avatar de Lucía Pereyra de Rosario">
```

**Reglas para alt text efectivo:**

1. **Descriptivo y específico:**
   - ❌ "cataratas"
   - ✅ "Vista panorámica de las Cataratas del Iguazú desde el lado argentino"

2. **Incluir keywords naturalmente:**
   - Mencionar ubicación (Iguazú, Misiones, Argentina, Brasil)
   - Mencionar actividad (traslado, excursión, tour)

3. **Longitud óptima:**
   - Máximo: 125 caracteres
   - Ideal: 80-100 caracteres

4. **No usar "imagen de" o "foto de":**
   - El lector de pantalla ya anuncia que es una imagen

5. **Para imágenes decorativas:**
   - Usar `alt=""` (vacío, no omitir el atributo)

**Dependencias:**
- Ninguna (puede implementarse de inmediato)

**Testing:**
- [ ] Todas las imágenes tienen atributo alt
- [ ] Alt text es descriptivo (no genérico)
- [ ] Probar con lector de pantalla (NVDA, JAWS, VoiceOver)
- [ ] Validar en WAVE Web Accessibility Tool
- [ ] Verificar en Google Search Console después de 2 semanas
- [ ] Monitorear tráfico de Google Images

**Mejora esperada:**
- Score accesibilidad: 38 → 65
- Tráfico de Google Images: +40-60% en 3 meses

---

### IMG-002: Dimensiones width/height Ausentes en 70% de Imágenes
**Categoría:** Performance (Core Web Vitals)
**Prioridad:** 🔴 Crítica
**Subcategoría:** Cumulative Layout Shift (CLS)
**Tiempo estimado:** 2 horas
**Dificultad:** Fácil

**Descripción:**
19 de 27 imágenes (70%) no tienen atributos width/height, causando layout shifts durante la carga.

**Impacto:**
- Cumulative Layout Shift (CLS) elevado
- Penalización en Core Web Vitals
- Experiencia de usuario pobre (contenido "salta" mientras carga)
- Usuarios pueden hacer clic accidentalmente en elementos incorrectos
- Penalización en Google Page Experience ranking

**Solución:**
Agregar atributos width y height a todas las imágenes según sus dimensiones reales.

**Código requerido:**

```html
<!-- LOGO (512x512px) -->
<img src="logo-512-site.webp"
     alt="Traslados Iguazú Tours"
     width="512"
     height="512">

<!-- IMÁGENES DE GALERÍA (verificar dimensiones reales de cada imagen) -->
<!-- Asumir ratio 3:2 o 4:3 típico de fotos turísticas -->
<img src="iguazu-falls-awe-inspiring.webp"
     alt="Vista panorámica de las Cataratas del Iguazú"
     width="1200"
     height="800"
     loading="lazy">

<!-- Si no conoces las dimensiones exactas, usa CSS aspect-ratio -->
<img src="cataratas-iguazu.jpg"
     alt="Las imponentes Cataratas del Iguazú"
     width="1200"
     height="800"
     loading="lazy"
     style="aspect-ratio: 3/2;">
```

**Alternativa CSS moderna (si las imágenes son responsive):**

```css
.gallery-image {
  width: 100%;
  height: auto;
  aspect-ratio: 3 / 2; /* O el ratio apropiado: 16/9, 4/3, etc. */
}
```

```html
<img src="iguazu-falls-rainbow.webp"
     alt="Arcoíris sobre las Cataratas"
     class="gallery-image"
     loading="lazy">
```

**Pasos de implementación:**

1. **Obtener dimensiones reales de cada imagen:**
   ```bash
   # En servidor o local
   identify iguazu-falls-rainbow.webp
   # Output: iguazu-falls-rainbow.webp WEBP 1920x1280 ...
   ```

2. **Agregar width/height a HTML:**
   - Si imagen es responsive: usar CSS aspect-ratio
   - Si imagen tiene tamaño fijo: usar width/height directamente

3. **Priorizar imágenes above the fold:**
   - Logo (CRÍTICO)
   - Hero image (CRÍTICO)
   - Primeras 2-3 imágenes visibles (IMPORTANTE)

**Dependencias:**
- Conocer dimensiones reales de cada imagen
- Alternativa: usar herramienta para extraer dimensiones automáticamente

**Testing:**
- [ ] Todas las imágenes tienen width/height o aspect-ratio
- [ ] Medir CLS en Google PageSpeed Insights (objetivo: < 0.1)
- [ ] Verificar en Lighthouse (objetivo: CLS verde)
- [ ] Probar en dispositivos móviles reales
- [ ] Monitorear CLS en Google Search Console (Core Web Vitals report)

**Mejora esperada:**
- CLS: De ~0.25-0.35 a < 0.1 (verde)
- Lighthouse Performance: +10-15 puntos

---

### IMG-003: Lazy Loading Ausente en 24 Imágenes Below the Fold
**Categoría:** Performance
**Prioridad:** 🔴 Crítica
**Subcategoría:** Loading Optimization
**Tiempo estimado:** 1.5 horas
**Dificultad:** Muy fácil

**Descripción:**
24 imágenes que están below the fold (fuera de la vista inicial) no usan `loading="lazy"`, cargando innecesariamente en la carga inicial.

**Impacto:**
- Carga inicial excesivamente pesada (~3-5 MB extra)
- LCP (Largest Contentful Paint) más lento
- FCP (First Contentful Paint) más lento
- Time to Interactive retrasado
- Consumo innecesario de datos móviles
- Experiencia pobre en conexiones lentas

**Solución:**
Agregar `loading="lazy"` a todas las imágenes below the fold (galerías, testimonios).

**Código requerido:**

```html
<!-- IMÁGENES QUE NECESITAN loading="lazy" -->

<!-- Galería de Cataratas (todas below the fold) -->
<img src="iguazu-falls-awe-inspiring.webp"
     alt="Vista panorámica de las Cataratas del Iguazú"
     width="1200" height="800"
     loading="lazy">

<img src="cataratas-iguazu.jpg"
     alt="Las imponentes Cataratas del Iguazú"
     width="1200" height="800"
     loading="lazy">

<!-- Repetir para todas las 6 imágenes de Cataratas -->

<!-- Galería de Ruinas (todas below the fold) -->
<img src="Iguazu-san-ignacio-ruinas-1.webp"
     alt="Ruinas de San Ignacio Miní"
     width="1200" height="800"
     loading="lazy">

<!-- Repetir para las 6 imágenes de Ruinas -->

<!-- Galería Minas de Wanda (todas below the fold) -->
<img src="Minas_de_Wanda_Argentina.webp"
     alt="Minas de Wanda, yacimiento de piedras semipreciosas"
     width="1200" height="800"
     loading="lazy">

<!-- Repetir para las 5 imágenes de Minas -->

<!-- Galería Parque das Aves (todas below the fold) -->
<img src="71157-Bird-Park-1.webp"
     alt="Parque das Aves en Foz de Iguazú"
     width="1200" height="800"
     loading="lazy">

<!-- Repetir para las 4 imágenes de Parque -->

<!-- La Aripuca (2 imágenes below the fold) -->
<img src="la-aripuca-1.jpg"
     alt="La Aripuca, estructura guaraní gigante"
     width="1200" height="800"
     loading="lazy">

<!-- Testimonios - Avatares (below the fold) -->
<img src="Gemini_Generated_Image_ev16pyev16pyev16.png"
     alt="Avatar de Santiago Gorostiaga"
     width="150" height="150"
     loading="lazy">

<!-- Repetir para los 4 avatares -->
```

**IMÁGENES QUE NO DEBEN TENER loading="lazy":**

```html
<!-- Logo (above the fold - visible inmediatamente) -->
<img src="logo-512-site.webp"
     alt="Traslados Iguazú Tours"
     width="512" height="512">
<!-- SIN loading="lazy" ✅ -->

<!-- Hero image (above the fold) -->
<img src="Traslados-Iguazu-2.webp"
     alt="Vehículo de Traslados Iguazú Tours"
     width="655" height="1024">
<!-- SIN loading="lazy" ✅ -->

<!-- Primeras 2-3 imágenes de sección servicios (si above fold) -->
<!-- Evaluar caso por caso según diseño -->
```

**Regla general:**
- **Above the fold (primeros ~800px):** SIN lazy loading
- **Below the fold:** CON lazy loading

**Impacto estimado:**
- Reducción de carga inicial: **70-80%** (solo cargan imágenes visibles)
- Ahorro de datos: **~3-5 MB** en carga inicial
- Mejora de LCP: **30-40%** más rápido
- Mejora de FCP: **25-35%** más rápido

**Dependencias:**
- Requiere IMG-002 (dimensiones) para evitar CLS al cargar lazy images

**Testing:**
- [ ] 24 imágenes tienen loading="lazy"
- [ ] Logo y hero NO tienen loading="lazy"
- [ ] Verificar en Network tab (DevTools) que imágenes lazy solo cargan al hacer scroll
- [ ] Medir LCP en PageSpeed Insights (objetivo: < 2.5s)
- [ ] Probar en conexión 3G lenta
- [ ] Lighthouse Performance score mejora

**Mejora esperada:**
- Lighthouse Performance: +15-20 puntos
- LCP: De ~4-5s a < 2.5s

---

### IMG-004: Conversión de JPG a WebP Pendiente
**Categoría:** Optimización de Formato
**Prioridad:** 🔴 Crítica
**Subcategoría:** Image Format
**Tiempo estimado:** 1.5 horas
**Dificultad:** Media

**Descripción:**
11 de 27 imágenes (41%) todavía usan formato JPG cuando deberían estar en WebP para mejor compresión.

**Impacto:**
- Peso de página innecesariamente alto
- Tiempo de carga más lento
- Consumo de datos móviles excesivo
- WebP ofrece 25-35% mejor compresión que JPG sin pérdida de calidad

**Lista de imágenes JPG a convertir:**

1. cataratas-iguazu.jpg
2. catamaran-iguazu.jpg
3. ruinas-San-ignacio-1.jpg
4. san-ignacio-2.jpg
5. San_Ignacio_Mini-2.jpg
6. san-ignacio2.jpg
7. IMG-20240403-WA0033.jpg
8. minas-de-wanda-argentina-7.jpg
9. Minas-Wanda.jpg
10. Paseo_894165356.jpg
11. Minas-de-Wanda.jpg
12. la-aripuca-1.jpg
13. Parque-das-aves-1.jpg
14. parque-das-aves-foz-do-iguazu-1.jpg
15. parque-de-las-aves-1.jpg
16. la-aripuca-iguazu-falls-5.jpg

**Solución:**
Convertir todas las imágenes JPG a formato WebP.

**Código bash para conversión masiva:**

```bash
# Instalar cwebp (si no está instalado)
sudo apt-get install webp  # Ubuntu/Debian
# o
brew install webp  # macOS

# Convertir imágenes JPG a WebP (calidad 85)
for file in *.jpg; do
  cwebp -q 85 "$file" -o "${file%.jpg}.webp"
done

# Verificar tamaño antes/después
du -sh *.jpg *.webp | sort
```

**Herramientas alternativas:**

1. **ImageMagick:**
   ```bash
   magick convert cataratas-iguazu.jpg -quality 85 cataratas-iguazu.webp
   ```

2. **Squoosh (web):**
   - https://squoosh.app/
   - Permite comparación visual antes/después
   - Ajuste fino de calidad

3. **WordPress plugin (si aplica):**
   - WebP Express
   - Imagify
   - ShortPixel

**Actualización de HTML después de conversión:**

```html
ANTES:
<img src="cataratas-iguazu.jpg"
     alt="Las imponentes Cataratas del Iguazú"
     width="1200" height="800"
     loading="lazy">

DESPUÉS:
<img src="cataratas-iguazu.webp"
     alt="Las imponentes Cataratas del Iguazú"
     width="1200" height="800"
     loading="lazy">
```

**Fallback para navegadores antiguos (opcional):**

```html
<picture>
  <source srcset="cataratas-iguazu.webp" type="image/webp">
  <img src="cataratas-iguazu.jpg"
       alt="Las imponentes Cataratas del Iguazú"
       width="1200" height="800"
       loading="lazy">
</picture>
```

**Ahorro estimado:**
- 11 imágenes JPG: ~2.5 MB total (estimado)
- 11 imágenes WebP: ~1.6-1.8 MB total
- **Ahorro: 700-900 KB (28-36%)**

**Dependencias:**
- Herramienta de conversión (cwebp, ImageMagick, o Squoosh)
- Backup de imágenes originales JPG
- Actualizar referencias en HTML/CSS

**Testing:**
- [ ] Todas las imágenes JPG convertidas a WebP
- [ ] Calidad visual aceptable (mínimo 80/100)
- [ ] Archivos WebP pesan menos que JPG
- [ ] Imágenes se visualizan correctamente en Chrome, Firefox, Safari
- [ ] Verificar en PageSpeed Insights (debe desaparecer warning de formatos)

**Mejora esperada:**
- Reducción de peso total: -700-900 KB
- Lighthouse Performance: +5-8 puntos

---

## Bugs Importantes (🟡)

### IMG-005: Logo en WebP en Lugar de SVG
**Categoría:** Escalabilidad
**Prioridad:** 🟡 Importante
**Subcategoría:** Vector Graphics
**Tiempo estimado:** 1 hora
**Dificultad:** Media

**Descripción:**
El logo está en formato WebP (bitmap) cuando debería ser SVG (vector) para escalabilidad perfecta en cualquier tamaño.

**Impacto:**
- Logo puede verse borroso en pantallas de alta resolución (Retina, 4K)
- No escala perfectamente para diferentes usos (favicon, redes sociales, impresión)
- Archivo SVG pesa menos que PNG/WebP para logos simples
- Mejor para SEO (Google puede leer texto en SVG)

**Solución:**
Crear versión SVG del logo y usar en lugar de WebP.

**Código requerido:**

```html
ANTES:
<img src="logo-512-site.webp"
     alt="Traslados Iguazú Tours"
     width="512" height="512">

DESPUÉS:
<img src="logo-traslados-iguazu-tours.svg"
     alt="Traslados Iguazú Tours"
     width="200" height="60">
<!-- Ajustar width/height según diseño -->
```

**Alternativa con inline SVG (mejor para performance):**

```html
<svg width="200" height="60" viewBox="0 0 200 60" xmlns="http://www.w3.org/2000/svg" aria-labelledby="logo-title">
  <title id="logo-title">Traslados Iguazú Tours</title>
  <!-- Contenido SVG del logo -->
  <path d="M..." fill="#..." />
</svg>
```

**Pasos de implementación:**

1. **Obtener diseño original del logo:**
   - Contactar diseñador gráfico
   - Si existe en AI/EPS/PDF, convertir a SVG

2. **Convertir logo a SVG:**
   - Usar Adobe Illustrator: File → Save As → SVG
   - O herramienta online: https://convertio.co/png-svg/

3. **Optimizar SVG:**
   ```bash
   # Instalar SVGO
   npm install -g svgo

   # Optimizar SVG
   svgo logo.svg -o logo-optimized.svg
   ```

4. **Implementar en sitio:**
   - Reemplazar referencias a logo-512-site.webp
   - Ajustar tamaño con CSS si es necesario

**Ventajas de SVG:**
- ✅ Escalabilidad perfecta (cualquier tamaño sin pérdida)
- ✅ Peso menor (típicamente < 10 KB para logos)
- ✅ Modificable con CSS (cambiar colores, etc.)
- ✅ Animable si se requiere
- ✅ Accesible (texto dentro es legible)

**Dependencias:**
- Logo original en formato vectorial (AI, EPS, PDF)
- Alternativa: rediseñar logo en SVG

**Testing:**
- [ ] Logo SVG se visualiza correctamente
- [ ] Escala perfectamente en diferentes tamaños
- [ ] Se ve nítido en pantallas Retina/4K
- [ ] Peso del archivo SVG < logo WebP
- [ ] Funciona en todos los navegadores

**Mejora esperada:**
- Calidad visual: Perfección en cualquier resolución
- Peso: Reducción de ~50-70 KB a < 10 KB

---

## Mejoras Recomendadas (🟢)

### IMG-006: Implementar Responsive Images con srcset
**Categoría:** Performance Móvil
**Prioridad:** 🟢 Mejora
**Subcategoría:** Responsive Images
**Tiempo estimado:** 2 horas
**Dificultad:** Media

**Descripción:**
Las imágenes no usan srcset, sirviendo la misma imagen grande a móviles y desktop.

**Impacto:**
- Usuarios móviles descargan imágenes innecesariamente grandes
- Desperdicio de datos móviles
- Carga más lenta en móviles
- Oportunidad de optimización para diferentes tamaños de pantalla

**Solución:**
Crear versiones de diferentes tamaños y usar srcset.

**Código requerido:**

```html
<!-- Versión simple con srcset por ancho -->
<img
  src="iguazu-falls-rainbow-800w.webp"
  srcset="
    iguazu-falls-rainbow-400w.webp 400w,
    iguazu-falls-rainbow-800w.webp 800w,
    iguazu-falls-rainbow-1200w.webp 1200w,
    iguazu-falls-rainbow-1600w.webp 1600w
  "
  sizes="(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 800px"
  alt="Arcoíris sobre las Cataratas del Iguazú"
  width="1200"
  height="800"
  loading="lazy">
```

**Versión con picture element (más control):**

```html
<picture>
  <source media="(max-width: 640px)"
          srcset="iguazu-falls-rainbow-400w.webp">
  <source media="(max-width: 1024px)"
          srcset="iguazu-falls-rainbow-800w.webp">
  <img src="iguazu-falls-rainbow-1200w.webp"
       alt="Arcoíris sobre las Cataratas del Iguazú"
       width="1200"
       height="800"
       loading="lazy">
</picture>
```

**Generación de versiones de diferentes tamaños:**

```bash
# Usando ImageMagick
convert iguazu-falls-rainbow.webp -resize 400 iguazu-falls-rainbow-400w.webp
convert iguazu-falls-rainbow.webp -resize 800 iguazu-falls-rainbow-800w.webp
convert iguazu-falls-rainbow.webp -resize 1200 iguazu-falls-rainbow-1200w.webp
convert iguazu-falls-rainbow.webp -resize 1600 iguazu-falls-rainbow-1600w.webp
```

**Tamaños recomendados:**
- Móvil pequeño: 400px
- Móvil grande/tablet: 800px
- Desktop: 1200px
- Desktop grande: 1600px

**Ahorro estimado:**
- Móvil recibe imagen 400px (~50 KB) en lugar de 1600px (~300 KB)
- **Ahorro por imagen en móvil: 250 KB**
- **Ahorro total en móvil: ~6 MB** (24 imágenes × 250 KB)

**Dependencias:**
- Generar múltiples versiones de cada imagen
- Espacio de almacenamiento adicional
- Naming convention consistente

**Testing:**
- [ ] Verificar que móvil carga versión pequeña
- [ ] Desktop carga versión grande
- [ ] Usar DevTools → Network para verificar tamaño descargado
- [ ] Probar en diferentes dispositivos reales
- [ ] Lighthouse muestra imágenes adecuadamente dimensionadas

---

## Tabla Resumen de Bugs

| ID | Categoría | Descripción | Prioridad | Tiempo | Dificultad |
|----|-----------|-------------|-----------|--------|------------|
| IMG-001 | Accesibilidad | Alt text ausente en 89% (24 imgs) | 🔴 Crítica | 2.5h | Fácil |
| IMG-002 | Performance | Dimensiones ausentes 70% (19 imgs) | 🔴 Crítica | 2h | Fácil |
| IMG-003 | Performance | Lazy loading ausente (24 imgs) | 🔴 Crítica | 1.5h | Muy fácil |
| IMG-004 | Optimización | Convertir JPG a WebP (11 imgs) | 🔴 Crítica | 1.5h | Media |
| IMG-005 | Escalabilidad | Logo en WebP en lugar de SVG | 🟡 Importante | 1h | Media |
| IMG-006 | Performance Móvil | Implementar responsive images srcset | 🟢 Mejora | 2h | Media |

---

## Plan de Implementación

### Sprint 1: Urgente - Accesibilidad y Performance Crítica (1 semana) - 6 horas
**Objetivo:** Resolver violaciones de accesibilidad y performance
**Score esperado:** 28 → 70

**Tareas:**
1. **IMG-001:** Agregar alt text a 24 imágenes (2.5h)
   - Redactar alt text descriptivo para cada categoría
   - Implementar en HTML
   - Validar con herramienta accesibilidad

2. **IMG-002:** Agregar width/height a 19 imágenes (2h)
   - Obtener dimensiones reales de cada imagen
   - Implementar atributos width/height
   - Verificar CLS mejorado

3. **IMG-003:** Implementar lazy loading en 24 imágenes (1.5h)
   - Agregar loading="lazy" a imágenes below fold
   - Verificar que logo/hero NO tienen lazy
   - Medir mejora en LCP

**Entregables:**
- ✅ 100% de imágenes con alt text
- ✅ 100% de imágenes con dimensiones
- ✅ Lazy loading implementado correctamente
- ✅ CLS < 0.1
- ✅ WCAG 2.1 Nivel A cumplido

### Sprint 2: Importante - Optimización de Formatos (1-2 semanas) - 2.5 horas
**Objetivo:** Optimizar formatos y escalabilidad
**Score esperado:** 70 → 85

**Tareas:**
4. **IMG-004:** Convertir JPG a WebP (1.5h)
   - Convertir 11 imágenes JPG a WebP
   - Actualizar referencias HTML
   - Verificar calidad visual

5. **IMG-005:** Convertir logo a SVG (1h)
   - Obtener/crear versión SVG del logo
   - Implementar en sitio
   - Verificar escalabilidad

**Entregables:**
- ✅ 100% imágenes en formatos modernos (WebP/SVG)
- ✅ Logo escalable perfectamente
- ✅ Reducción de ~800 KB en peso total

### Sprint 3: Mejoras - Performance Móvil (Futuro) - 2 horas
**Objetivo:** Optimizar experiencia móvil
**Score esperado:** 85 → 95

**Tareas:**
6. **IMG-006:** Implementar responsive images (2h)
   - Generar versiones múltiples tamaños
   - Implementar srcset
   - Probar en dispositivos reales

**Entregables:**
- ✅ Responsive images con srcset
- ✅ Ahorro de ~6 MB en móviles
- ✅ Lighthouse móvil score 90+

---

## Impacto Estimado Post-Implementación

### Después de Sprint 1 (1 semana):
- ✅ Score imágenes: 28 → 70
- ✅ Cumplimiento WCAG 2.1 Nivel A: 100%
- ✅ CLS: De ~0.35 a < 0.1
- ✅ LCP: Mejora de 30-40%
- ✅ Accesible para usuarios con discapacidad visual

### Después de Sprint 2 (2-3 semanas):
- ✅ Score imágenes: 70 → 85
- ✅ Peso total de imágenes: -800 KB (-~25%)
- ✅ Logo nítido en cualquier resolución
- ✅ Lighthouse Performance: +20-25 puntos

### Después de Sprint 3 (1-2 meses):
- ✅ Score imágenes: 85 → 95
- ✅ Ahorro móvil: -6 MB
- ✅ Experiencia móvil optimizada
- ✅ Google Images ranking mejorado

---

## Checklist de Validación

```
Sprint 1 - Urgente:
[ ] IMG-001: 27/27 imágenes tienen alt text
[ ] IMG-001: Alt text es descriptivo (80-125 chars)
[ ] IMG-001: Validado con WAVE Tool (0 errores)
[ ] IMG-001: Probado con lector de pantalla
[ ] IMG-002: 27/27 imágenes tienen width/height
[ ] IMG-002: CLS verificado < 0.1 en PageSpeed
[ ] IMG-003: 24 imágenes below fold tienen loading="lazy"
[ ] IMG-003: Logo y hero NO tienen loading="lazy"
[ ] IMG-003: LCP mejorado (verificar en PageSpeed)

Sprint 2 - Importante:
[ ] IMG-004: 11 imágenes JPG convertidas a WebP
[ ] IMG-004: Calidad visual verificada (mínimo 80/100)
[ ] IMG-004: Peso total reducido ~800 KB
[ ] IMG-004: HTML actualizado con nuevas rutas .webp
[ ] IMG-005: Logo SVG creado y optimizado
[ ] IMG-005: Logo SVG implementado en header/footer
[ ] IMG-005: Logo se ve nítido en Retina/4K
[ ] IMG-005: Peso logo SVG < logo WebP original

Sprint 3 - Mejoras:
[ ] IMG-006: Generadas versiones 400w, 800w, 1200w, 1600w
[ ] IMG-006: srcset implementado en imágenes principales
[ ] IMG-006: Móvil carga versión pequeña (verificado en Network tab)
[ ] IMG-006: Desktop carga versión grande
[ ] IMG-006: Lighthouse móvil score > 90
```

---

## Template GitHub Issue

```markdown
### [IMG-001] Alt Text Ausente en 89% de Imágenes

**Prioridad:** 🔴 Crítica
**Categoría:** Accesibilidad
**Tiempo estimado:** 2.5 horas

**Descripción:**
24 de 27 imágenes no tienen atributo alt, violando WCAG 2.1 Nivel A.

**Impacto:**
- Usuarios con lectores de pantalla no pueden acceder al contenido visual
- Penalización SEO en rankings
- Riesgo legal (accesibilidad)

**Tareas:**
- [ ] Redactar alt text para 6 imágenes de Cataratas
- [ ] Redactar alt text para 6 imágenes de Ruinas
- [ ] Redactar alt text para 5 imágenes de Minas de Wanda
- [ ] Redactar alt text para 4 imágenes de Parque das Aves
- [ ] Redactar alt text para 2 imágenes de La Aripuca
- [ ] Agregar alt a logo (2 instancias)
- [ ] Validar con WAVE Tool
- [ ] Probar con lector de pantalla

**Solución:**
Ver ejemplos detallados en bug-tracker/04-tickets-imagenes.md

**Referencias:**
- Reporte completo: traslados-iguazu-tours/04-reporte-imagenes-trasladosiguazutours.md
- WCAG 2.1: https://www.w3.org/WAI/WCAG21/quickref/#non-text-content

**Labels:** `accessibility`, `critical`, `wcag`, `sprint-1`
```

---

**Reporte generado:** 2025-12-25
**Basado en:** 04-reporte-imagenes-trasladosiguazutours.md
**Total tiempo estimado:** ~10.5 horas (todos los sprints)
**Score mejora esperada:** 28 → 95 (después de 3 sprints)
