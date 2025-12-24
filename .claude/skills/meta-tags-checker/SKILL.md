---
name: meta-tags-checker
description: Valida meta tags de redes sociales incluyendo Open Graph (Facebook), Twitter Cards, y otras plataformas. Verifica robots meta tags y viewport configuration. Usa este skill cuando optimices compartir en redes sociales o diagnostiques problemas de previews.
allowed-tools: [WebFetch, Grep]
---

# Meta Tags Checker

## Propósito

Este skill analiza y valida meta tags especializados, con enfoque en optimización para redes sociales (Open Graph, Twitter Cards), control de indexación (robots), y configuración móvil (viewport), asegurando que el contenido se presente correctamente cuando se comparte.

## Instrucciones

### 1. Análisis de Open Graph Tags

Open Graph es el protocolo usado por Facebook, LinkedIn, y otras plataformas.

**Tags básicos requeridos:**

```html
<meta property="og:title" content="...">
<meta property="og:description" content="...">
<meta property="og:image" content="...">
<meta property="og:url" content="...">
<meta property="og:type" content="...">
```

**Validación de cada tag:**

**og:title**
- Debe estar presente
- Longitud óptima: 60-90 caracteres
- Puede diferir del `<title>` para optimización social

**og:description**
- Debe estar presente
- Longitud óptima: 155-200 caracteres
- Descripción atractiva para compartir

**og:image**
- Debe estar presente (CRÍTICO para preview)
- URL absoluta (https://...)
- Dimensiones recomendadas: 1200x630px
- Formato: JPG o PNG
- Tamaño: < 5 MB

**og:url**
- URL canónica de la página
- URL absoluta
- Sin parámetros de tracking (idealmente)

**og:type**
- Tipo de contenido: website, article, product, etc.
- Valores comunes: website, article, product, video.movie, music.song

**Tags opcionales importantes:**

```html
<meta property="og:site_name" content="...">
<meta property="og:locale" content="es_AR">
<meta property="article:published_time" content="...">
<meta property="article:modified_time" content="...">
<meta property="article:author" content="...">
<meta property="article:section" content="...">
<meta property="article:tag" content="...">
```

**Para productos (og:type="product"):**
```html
<meta property="product:price:amount" content="99.99">
<meta property="product:price:currency" content="USD">
```

### 2. Análisis de Twitter Cards

Twitter tiene su propio sistema de meta tags:

**Tags básicos:**

```html
<meta name="twitter:card" content="...">
<meta name="twitter:title" content="...">
<meta name="twitter:description" content="...">
<meta name="twitter:image" content="...">
```

**twitter:card** - Tipo de tarjeta:
- `summary` - Card estándar (imagen cuadrada)
- `summary_large_image` - Card con imagen grande (MÁS USADO)
- `app` - Para apps móviles
- `player` - Para contenido multimedia

**Dimensiones de imágenes por tipo:**
- summary: 1:1 ratio (mínimo 144x144, recomendado 300x300)
- summary_large_image: 2:1 ratio (mínimo 300x157, recomendado 1200x628)

**Tags opcionales:**
```html
<meta name="twitter:site" content="@username">
<meta name="twitter:creator" content="@username">
```

**Fallback de Twitter:**
- Si faltan tags de Twitter, Twitter usa Open Graph
- Verificar si hay conflictos entre OG y Twitter tags

### 3. Compatibilidad entre Open Graph y Twitter

**Estrategia recomendada:**

**Opción A: Solo Open Graph (mínimo)**
- Twitter hace fallback a OG tags
- Menos código
- Menos control sobre Twitter

**Opción B: Ambos (óptimo)**
- Control completo por plataforma
- Optimización específica
- Más verboso

**Verificar consistencia:**
- og:title vs twitter:title (pueden diferir, pero ¿hace sentido?)
- og:image vs twitter:image (deben ser compatibles)
- og:description vs twitter:description

### 4. Análisis de Robots Meta Tag

Controla cómo los motores de búsqueda indexan la página:

```html
<meta name="robots" content="index, follow">
```

**Directivas comunes:**
- `index` / `noindex` - Permitir/bloquear indexación
- `follow` / `nofollow` - Seguir/no seguir links
- `noarchive` - No mostrar versión en cache
- `nosnippet` - No mostrar snippet en resultados
- `noimageindex` - No indexar imágenes
- `max-snippet:[number]` - Limitar longitud de snippet
- `max-image-preview:[setting]` - Control de preview de imágenes
- `max-video-preview:[number]` - Control de preview de video

**Combinaciones comunes:**
```html
<!-- Página normal -->
<meta name="robots" content="index, follow">

<!-- Bloquear indexación (páginas privadas, thank-you, etc.) -->
<meta name="robots" content="noindex, nofollow">

<!-- Indexar pero no seguir links (páginas de login, etc.) -->
<meta name="robots" content="index, nofollow">
```

**Robots específicos por bot:**
```html
<meta name="googlebot" content="...">
<meta name="bingbot" content="...">
```

**Verificar conflictos:**
- robots meta vs robots.txt
- Directivas contradictorias

### 5. Análisis de Viewport Meta Tag

Esencial para responsive design y mobile-friendly:

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

**Atributos:**
- `width=device-width` - Ancho igual al dispositivo
- `initial-scale=1` - Escala inicial 1:1
- `maximum-scale` - Escala máxima (evitar < 3)
- `minimum-scale` - Escala mínima
- `user-scalable=no` - ⚠️ EVITAR (accesibilidad)

**Configuración recomendada:**
```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

**Anti-patterns a evitar:**
```html
<!-- ❌ Bloquea zoom (problema de accesibilidad) -->
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
```

### 6. Otros Meta Tags Importantes

**Charset (encoding):**
```html
<meta charset="UTF-8">
```

**HTTP-Equiv tags:**
```html
<meta http-equiv="X-UA-Compatible" content="IE=edge">
<meta http-equiv="Content-Security-Policy" content="...">
```

**Theme color (mobile browsers):**
```html
<meta name="theme-color" content="#hexcolor">
```

**Application name (PWA):**
```html
<meta name="application-name" content="App Name">
<meta name="apple-mobile-web-app-title" content="App Name">
```

**Mobile web app tags:**
```html
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black">
```

**Referrer policy:**
```html
<meta name="referrer" content="no-referrer-when-downgrade">
```

### 7. Validación de Imágenes OG/Twitter

**Para cada imagen:**
- Verificar que sea URL absoluta
- Debe usar HTTPS
- Debe existir (no 404)
- Dimensiones apropiadas (cuando sea detectable)

**Problemas comunes:**
- URLs relativas (/images/og.jpg) - NO funciona
- Imágenes demasiado pequeñas
- Imágenes demasiado pesadas (> 5MB)
- Formato no soportado (WebP en OG puede fallar)

### 8. Testing de Previews

**Sugerir herramientas:**
- Facebook Sharing Debugger: https://developers.facebook.com/tools/debug/
- Twitter Card Validator: https://cards-dev.twitter.com/validator
- LinkedIn Post Inspector: https://www.linkedin.com/post-inspector/

## Output Format

```markdown
# Análisis de Meta Tags
**URL:** [URL]
**Fecha:** [Fecha]

## Score General: [X]/100

---

## 1. Open Graph Tags

**Completitud:** [X]/5 tags básicos presentes

| Tag | Estado | Contenido | Evaluación |
|-----|--------|-----------|------------|
| og:title | ✅ / ❌ | "[content]" | [Longitud: X chars] ✅ / ⚠️ |
| og:description | ✅ / ❌ | "[content]" | [Longitud: X chars] ✅ / ⚠️ |
| og:image | ✅ / ❌ | "[URL]" | ✅ URL absoluta / ❌ relativa |
| og:url | ✅ / ❌ | "[URL]" | ✅ / ⚠️ / ❌ |
| og:type | ✅ / ❌ | "[type]" | ✅ / ❌ |

**Tags opcionales presentes:**
- og:site_name: ✅ "[name]" / ❌
- og:locale: ✅ "[locale]" / ❌
- article:published_time: ✅ / ❌ / N/A
- article:author: ✅ / ❌ / N/A

**Problemas encontrados:**
- [Lista de issues]

**Recomendaciones:**
1. [Recomendación específica]
2. [Recomendación específica]

**Score OG:** [X]/40

---

## 2. Twitter Cards

**Tipo de card:** `[tipo]` / ❌ No configurado

| Tag | Estado | Contenido | Evaluación |
|-----|--------|-----------|------------|
| twitter:card | ✅ / ❌ | "[type]" | ✅ / ⚠️ |
| twitter:title | ✅ / ❌ | "[content]" | ✅ / ⚠️ / Fallback OG |
| twitter:description | ✅ / ❌ | "[content]" | ✅ / ⚠️ / Fallback OG |
| twitter:image | ✅ / ❌ | "[URL]" | ✅ / ⚠️ / Fallback OG |

**Configuración:**
- Estrategia: ✅ Ambos (OG + Twitter) / ⚠️ Solo OG (fallback) / ❌ Ninguno

**Tags adicionales:**
- twitter:site: ✅ "@[handle]" / ❌
- twitter:creator: ✅ "@[handle]" / ❌

**Problemas encontrados:**
- [Lista de issues]

**Recomendaciones:**
1. [Recomendación específica]

**Score Twitter:** [X]/30

---

## 3. Consistencia entre Plataformas

**og:title vs twitter:title:**
- ✅ Consistentes / ⚠️ Difieren intencionalmente / ❌ Difieren (posible error)

**og:description vs twitter:description:**
- ✅ Consistentes / ⚠️ Difieren intencionalmente / ❌ Difieren

**og:image vs twitter:image:**
- ✅ Misma imagen / ⚠️ Diferentes (optimizadas por plataforma) / ❌ Incompatibles

**Evaluación:**
[Análisis de si las diferencias tienen sentido]

---

## 4. Robots Meta Tag

**Configuración:**
```html
<meta name="robots" content="[content]">
```

**Directivas encontradas:**
- Indexación: ✅ index / ❌ noindex / ⚠️ no especificado
- Links: ✅ follow / ❌ nofollow / ⚠️ no especificado
- Otras: [lista]

**Evaluación:**
- ✅ Configuración apropiada para tipo de página
- ⚠️ [Advertencia si algo parece extraño]
- ❌ [Error si hay problema]

**Robots específicos:**
- googlebot: ✅ / ❌
- bingbot: ✅ / ❌

**Score Robots:** [X]/10

---

## 5. Viewport Configuration

**Configuración:**
```html
<meta name="viewport" content="[content]">
```

**Evaluación:**
- ✅ Presente y correctamente configurado
- ⚠️ Presente pero subóptimo
- ❌ Ausente (NO mobile-friendly)

**Atributos:**
- width: [valor] ✅ / ⚠️ / ❌
- initial-scale: [valor] ✅ / ⚠️ / ❌
- user-scalable: [valor] ✅ / ⚠️ si está en "no"
- maximum-scale: [valor] ⚠️ si < 3

**Problemas de accesibilidad:**
- [Lista si user-scalable=no o maximum-scale muy bajo]

**Score Viewport:** [X]/10

---

## 6. Otros Meta Tags

### Charset
- ✅ UTF-8 / ⚠️ Otro / ❌ No especificado

### Theme Color
- ✅ Especificado: "[color]" / ❌ No especificado

### Referrer Policy
- ✅ Especificado: "[policy]" / ❌ No especificado

### HTTP-Equiv Tags
- [Lista de tags encontrados]

**Score Otros:** [X]/10

---

## 7. Validación de Imágenes

### Open Graph Image

**URL:** `[URL de og:image]`

**Verificaciones:**
- ✅ / ❌ URL absoluta
- ✅ / ❌ HTTPS
- ⚠️ Dimensiones recomendadas: 1200x630px (verificar manualmente)
- ⚠️ Tamaño < 5 MB (verificar manualmente)
- ⚠️ Formato JPG/PNG (verificar manualmente)

### Twitter Image

**URL:** `[URL de twitter:image]`

**Verificaciones:**
- ✅ / ❌ URL absoluta
- ✅ / ❌ HTTPS
- ⚠️ Dimensiones según card type (verificar manualmente)

**Recomendaciones para imágenes:**
- [Lista de sugerencias si hay problemas]

---

## 8. Preview Testing

**Para validar los tags implementados, usar:**

### Facebook
**Sharing Debugger:** https://developers.facebook.com/tools/debug/

Pegar la URL: `[URL de la página]`

**Acciones recomendadas:**
- Ver preview de cómo se verá el post
- Forzar re-scrape si ya fue compartida antes
- Verificar advertencias

### Twitter
**Card Validator:** https://cards-dev.twitter.com/validator

Pegar la URL: `[URL de la página]`

**Verificar:**
- Tipo de card correcto
- Imagen se muestra bien
- Título y descripción apropiados

### LinkedIn
**Post Inspector:** https://www.linkedin.com/post-inspector/

Pegar la URL: `[URL de la página]`

---

## Resumen de Problemas

### 🔴 Críticos (Bloquean funcionalidad)

1. **[Problema]**
   - Impacto: [Descripción]
   - Solución:
   ```html
   [Código de ejemplo]
   ```

### 🟡 Importantes (Mejoran presentación)

1. **[Problema]**
   - Impacto: [Descripción]
   - Solución: [Cómo resolver]

### 🟢 Optimizaciones (Nice to have)

1. **[Mejora]**
   - Beneficio: [Descripción]

---

## Checklist de Meta Tags

### Open Graph (Facebook, LinkedIn)
- [ ] og:title presente y optimizado
- [ ] og:description presente y atractiva
- [ ] og:image presente (1200x630px, < 5MB)
- [ ] og:url presente y correcta
- [ ] og:type apropiado
- [ ] og:site_name presente
- [ ] og:locale especificado

### Twitter Cards
- [ ] twitter:card definido
- [ ] twitter:title / fallback OG
- [ ] twitter:description / fallback OG
- [ ] twitter:image optimizada para card type
- [ ] twitter:site especificado (opcional)

### SEO & Indexación
- [ ] robots meta tag apropiado
- [ ] Sin conflictos index/noindex
- [ ] Sin bloqueos innecesarios

### Mobile & Responsive
- [ ] viewport meta tag presente
- [ ] width=device-width
- [ ] initial-scale=1
- [ ] user-scalable permitido (accesibilidad)

### Técnicos
- [ ] charset UTF-8
- [ ] theme-color (opcional)

**Completado:** [X]/[Total] ítems

---

## Score por Categoría

| Categoría | Score | Peso |
|-----------|-------|------|
| Open Graph | [X]/40 | 40% |
| Twitter Cards | [X]/30 | 30% |
| Robots Meta | [X]/10 | 10% |
| Viewport | [X]/10 | 10% |
| Otros Meta Tags | [X]/10 | 10% |

**Score Total:** [X]/100

---

## Impacto Estimado

**Con los tags actuales:**
- Compartir en Facebook: ✅ Excelente / ⚠️ Funcional / ❌ Pobre
- Compartir en Twitter: ✅ Excelente / ⚠️ Funcional / ❌ Pobre
- Compartir en LinkedIn: ✅ Excelente / ⚠️ Funcional / ❌ Pobre
- Mobile-friendly: ✅ / ❌
- Indexación: ✅ Correcta / ⚠️ Revisar / ❌ Bloqueada

**Después de implementar recomendaciones:**
- Mejora estimada en CTR desde redes sociales: +[X]%
- Mejora en presentación de previews: ✅
```

## Ejemplos de Uso

### Ejemplo 1: Verificación Completa
```
Usuario: Verifica todos los meta tags de https://www.ejemplo.com
```

### Ejemplo 2: Enfoque Social
```
Usuario: ¿Por qué cuando comparto mi sitio en Facebook no se ve bien la imagen?
```

### Ejemplo 3: Diagnóstico Mobile
```
Usuario: Verifica si mi sitio está configurado correctamente para móviles
```

## Consideraciones Importantes

### Priorización

1. **Esenciales (implementar primero):**
   - viewport (mobile-friendly)
   - og:title, og:description, og:image
   - robots (si necesitas control de indexación)

2. **Recomendados:**
   - Twitter cards (si tienes audiencia en Twitter)
   - og:url, og:type
   - charset

3. **Opcionales:**
   - twitter:site, twitter:creator
   - theme-color
   - tags específicos de article/product

### Dimensiones de Imágenes

**Open Graph (Facebook/LinkedIn):**
- Recomendado: 1200 x 630 px (ratio 1.91:1)
- Mínimo: 600 x 315 px
- Máximo tamaño: 5 MB

**Twitter:**
- summary_large_image: 1200 x 628 px (ratio 2:1)
- summary: 300 x 300 px (ratio 1:1)

**Best practice:** Usar la misma imagen 1200x630 para ambos

### Limitaciones

Este skill puede:
- Detectar presencia de meta tags
- Validar sintaxis básica
- Verificar valores
- Sugerir mejoras

Este skill NO puede:
- Cargar imágenes para verificar dimensiones exactas
- Testear previews reales en plataformas
- Verificar cache de Facebook/Twitter (necesita debuggers)
- Analizar contenido JavaScript-rendered

### Testing Real

Siempre testear manualmente con:
- Facebook Sharing Debugger
- Twitter Card Validator
- LinkedIn Post Inspector

Estos tools muestran exactamente cómo se verá el preview.
