---
name: canonical-checker
description: Detecta problemas con URLs canónicas incluyendo canonical tags ausentes, self-referencing problems, canonicales cross-domain, y potenciales issues de contenido duplicado. Usa este skill cuando diagnostiques problemas SEO de duplicate content o canonicalization.
allowed-tools: [WebFetch, Grep]
---

# Canonical Checker

## Propósito

Este skill analiza la implementación de URLs canónicas para prevenir problemas de contenido duplicado en motores de búsqueda, verificando que cada página especifique correctamente su versión canónica.

## Instrucciones

### 1. Detección de Canonical Tag

Buscar el link canonical en el HTML:

**Ubicación esperada:**
```html
<head>
  <link rel="canonical" href="https://example.com/page">
</head>
```

**Verificaciones básicas:**
- ✅ Tag canonical presente
- ❌ Tag canonical ausente
- ⚠️ Múltiples canonical tags (ERROR)

**Extracción:**
- URL especificada en el `href`
- Ubicación en el documento (debe estar en `<head>`)

### 2. Validación de URL Canónica

Analizar la URL especificada en el canonical:

**Formato de URL:**

**✅ URL válida:**
```html
<link rel="canonical" href="https://example.com/page">
```
- URL absoluta (incluye protocolo y dominio)
- Protocolo HTTPS
- Formato correcto

**❌ URL problemática:**
```html
<!-- URLs relativas (NO recomendado) -->
<link rel="canonical" href="/page">
<link rel="canonical" href="page">

<!-- Protocolo mixto -->
<link rel="canonical" href="http://example.com/page">  <!-- cuando la página es HTTPS -->

<!-- URL mal formada -->
<link rel="canonical" href="example.com/page">  <!-- falta protocolo -->
```

**Recomendación:** SIEMPRE usar URLs absolutas con HTTPS

### 3. Self-Referencing Canonical

Comparar canonical URL con la URL actual de la página:

**Caso ideal (Self-referencing):**
```
URL actual: https://example.com/page
Canonical:  https://example.com/page
✅ Correcto - la página se auto-referencia
```

**Canonical a otra página:**
```
URL actual: https://example.com/page-variant
Canonical:  https://example.com/page
✅ Válido - indica que esta es una variante de /page
⚠️ Verificar - asegurarse que sea intencional
```

**Aspectos a verificar:**
- ¿La URL actual coincide con canonical? (self-referencing)
- ¿Canonical apunta a otra URL? (consolidación de variantes)
- ¿Canonical apunta a homepage cuando debería ser específica? (problema)

### 4. Problemas de Protocolo (HTTP vs HTTPS)

Detectar mismatches entre protocolo de página y canonical:

**❌ Problemas comunes:**

**Página HTTPS → Canonical HTTP:**
```
URL actual: https://example.com/page  (navegador en HTTPS)
Canonical:  http://example.com/page   (apunta a HTTP)
❌ ERROR - canonical debe ser HTTPS
```

**Página HTTP → Canonical HTTPS:**
```
URL actual: http://example.com/page   (página servida en HTTP)
Canonical:  https://example.com/page  (apunta a HTTPS)
⚠️ Warning - idealmente toda la página debería ser HTTPS
```

**✅ Consistente:**
```
URL actual: https://example.com/page
Canonical:  https://example.com/page
✅ Correcto
```

### 5. Problemas de Dominio

Verificar coincidencia de dominio:

**Same-domain canonical (normal):**
```
URL actual: https://www.example.com/page
Canonical:  https://www.example.com/page
✅ Normal
```

**Subdomain mismatch:**
```
URL actual: https://www.example.com/page
Canonical:  https://example.com/page    (sin www)
⚠️ Warning - verificar intencionalidad
```

```
URL actual: https://example.com/page
Canonical:  https://www.example.com/page  (con www)
⚠️ Warning - verificar intencionalidad
```

**Cross-domain canonical (raro pero válido):**
```
URL actual: https://blog.example.com/article
Canonical:  https://www.mainsite.com/article
⚠️ Válido en casos específicos (sindicación, consolidación)
```

### 6. Problemas con Trailing Slashes

Detectar inconsistencias con trailing slash:

**Ejemplos de problemas:**
```
URL actual: https://example.com/page/   (con slash)
Canonical:  https://example.com/page    (sin slash)
⚠️ Warning - inconsistencia
```

```
URL actual: https://example.com/page    (sin slash)
Canonical:  https://example.com/page/   (con slash)
⚠️ Warning - inconsistencia
```

**✅ Consistente:**
```
URL actual: https://example.com/page
Canonical:  https://example.com/page
✅ Correcto
```

**Recomendación:** Mantener consistencia (elegir con o sin slash y ser consistente)

### 7. Problemas con Query Strings

Analizar manejo de parámetros:

**Canonical limpia (común):**
```
URL actual: https://example.com/page?utm_source=twitter&utm_campaign=promo
Canonical:  https://example.com/page
✅ Correcto - canonical sin tracking parameters
```

**Canonical con parámetros:**
```
URL actual: https://example.com/products?category=shoes&sort=price
Canonical:  https://example.com/products?category=shoes&sort=price
⚠️ Evaluar - ¿los parámetros son parte del contenido único?
```

**Canonical con parámetros esenciales:**
```
URL actual: https://example.com/product?id=123&color=red
Canonical:  https://example.com/product?id=123
✅ Válido si color no cambia contenido significativamente
```

### 8. Problemas de Canonicalización Múltiple

Detectar variantes de la misma página:

**Variantes comunes que deberían tener mismo canonical:**
```
https://example.com/page
https://www.example.com/page
http://example.com/page
https://example.com/page/
https://example.com/page?ref=social
```

**Todas deberían apuntar a:**
```html
<link rel="canonical" href="https://www.example.com/page">
```

### 9. Canonical vs Otros Tags SEO

Verificar consistencia con otros tags:

**Canonical vs og:url:**
```html
<link rel="canonical" href="https://example.com/page">
<meta property="og:url" content="https://example.com/page">
✅ Consistentes
```

```html
<link rel="canonical" href="https://example.com/page-a">
<meta property="og:url" content="https://example.com/page-b">
❌ Inconsistentes - problema
```

**Canonical vs sitemap:**
- La URL canonical debería estar en el sitemap
- El sitemap no debería incluir páginas que canonicalizan a otras

### 10. Problemas Comunes y Edge Cases

**Homepage canonical:**
```html
<!-- ✅ Correcto -->
<link rel="canonical" href="https://www.example.com/">

<!-- ❌ Problemático -->
<link rel="canonical" href="https://www.example.com">  (sin trailing slash en homepage)
```

**Canonical en páginas paginadas:**
```
/products/page/1  →  canonical a /products/ (debatible)
/products/page/2  →  canonical a /products/page/2 (self-ref) o /products/ (consolidar)
```

**Canonical en páginas de búsqueda/filtros:**
```
/search?q=shoes  →  ¿debería tener canonical o noindex?
```

**Canonical loop (ERROR grave):**
```
Page A canonical → Page B
Page B canonical → Page A
❌ Loop detectado
```

**Canonical chain (desaconsejar):**
```
Page A canonical → Page B
Page B canonical → Page C
⚠️ Warning - evitar cadenas, preferir directo A → C
```

## Output Format

```markdown
# Análisis de Canonical URLs
**URL:** [URL analizada]
**Fecha:** [Fecha]

## Resumen Ejecutivo

**Estado del Canonical:** ✅ Correcto / ⚠️ Advertencias / ❌ Problemas

**Canonical encontrado:**
```html
<link rel="canonical" href="[URL]">
```

**Score:** [X]/100

---

## 1. Detección de Canonical Tag

**Presencia:**
- ✅ Canonical tag presente
- ❌ Canonical tag ausente
- ❌ Múltiples canonical tags encontrados ([N])

**Ubicación:**
- ✅ En `<head>` / ⚠️ En `<body>` (subóptimo) / ❌ No encontrado

---

## 2. Validación de URL Canónica

**URL Canonical:** `[URL completa]`

### Formato de URL

| Aspecto | Estado | Detalles |
|---------|--------|----------|
| URL absoluta | ✅ / ❌ | [URL completa vs relativa] |
| Protocolo | ✅ HTTPS / ⚠️ HTTP / ❌ Falta | [http/https] |
| Dominio | ✅ / ⚠️ / ❌ | [dominio] |
| Path | ✅ / ⚠️ | [path] |

**Evaluación:**
- [Descripción de la validez de la URL]

---

## 3. Self-Referencing Analysis

**URL Actual (navegador):** `[URL]`
**Canonical URL:** `[URL]`

**Comparación:**

| Componente | URL Actual | Canonical | Match |
|------------|------------|-----------|-------|
| Protocolo | [http/https] | [http/https] | ✅ / ❌ |
| Dominio | [domain] | [domain] | ✅ / ❌ |
| Path | [path] | [path] | ✅ / ❌ |
| Query | [query] | [query] | ✅ / ⚠️ / N/A |
| Fragment | [#hash] | [#hash] | N/A |

**Resultado:**
- ✅ Self-referencing canonical (ideal)
- ⚠️ Canonical apunta a URL diferente: `[URL]`
  - Razón probable: [Consolidación de variantes / Parámetros tracking / Otro]
  - Evaluación: ✅ Intencional / ⚠️ Verificar / ❌ Problema

---

## 4. Análisis de Protocolo (HTTP/HTTPS)

**Mismatch detectado:**
- ✅ No hay mismatch (ambos HTTPS)
- ⚠️ Página HTTPS → Canonical HTTP (❌ ERROR)
- ⚠️ Página HTTP → Canonical HTTPS (⚠️ migrar sitio a HTTPS)

**Recomendación:**
- [Acción recomendada si hay problema]

---

## 5. Análisis de Dominio

**Dominio página:** `[domain]`
**Dominio canonical:** `[domain]`

**Análisis:**
- ✅ Same-domain canonical
- ⚠️ Subdomain variant:
  - www vs non-www
  - Evaluación: [intencional o problema]
- ⚠️ Cross-domain canonical:
  - De: `[domain A]`
  - A: `[domain B]`
  - Justificación: [sindicación / consolidación / otro]

---

## 6. Trailing Slash Consistency

**URL actual:** `[URL]` [con / sin trailing slash]
**Canonical:** `[URL]` [con / sin trailing slash]

**Estado:**
- ✅ Consistente
- ⚠️ Inconsistente (trailing slash differ)
  - Impacto: Potencial contenido duplicado
  - Solución: [Mantener consistencia]

---

## 7. Query String Handling

**URL actual:** `[URL con query strings si aplica]`
**Canonical:** `[URL canónica]`

**Query parameters en URL actual:**
```
?param1=value1
&param2=value2
```

**Canonical handling:**
- ✅ Canonical limpia (sin tracking params)
- ⚠️ Canonical incluye parámetros
  - Parámetros incluidos: [lista]
  - Evaluación: [necesarios o redundantes]

**Parámetros removidos (correcto):**
- utm_source, utm_medium, utm_campaign (tracking) ✅
- ref, source (referral tracking) ✅
- [otros parámetros de tracking]

**Parámetros preservados:**
- [lista de parámetros que afectan contenido]
- Evaluación: ✅ / ⚠️ / ❌

---

## 8. Consistencia con Otros Tags

### Canonical vs Open Graph URL

**Canonical:** `[URL]`
**og:url:** `[URL]` / ❌ No presente

**Estado:**
- ✅ Consistentes
- ❌ Inconsistentes
  - Problema: [Descripción]
  - Impacto: Confusión para crawlers y redes sociales

### Canonical vs Sitemap (Inferencia)

**Recomendación:**
- La URL `[canonical URL]` debería estar en sitemap.xml
- Si esta página es variante de otra, NO debería estar en sitemap

---

## 9. Problemas Detectados

### 🔴 Errores Críticos

[Si no hay errores críticos:]
✅ No se detectaron errores críticos

[Si hay errores:]

1. **Múltiples canonical tags**
   - Problema: [N] canonical tags encontrados
   - Impacto: Google puede ignorar todos
   - Solución: Mantener solo UNO

2. **Canonical relativa (no absoluta)**
   - Problema: `<link rel="canonical" href="/page">`
   - Impacto: Puede no resolverse correctamente
   - Solución:
   ```html
   <link rel="canonical" href="https://example.com/page">
   ```

3. **Protocolo mismatch**
   - Problema: Página HTTPS con canonical HTTP
   - Impacto: Señal confusa a Google
   - Solución: Cambiar canonical a HTTPS

### ⚠️ Advertencias

1. **[Advertencia si aplica]**
   - Descripción: [Detalles]
   - Impacto: [Impacto potencial]
   - Recomendación: [Acción sugerida]

### ✅ Buenas Prácticas Implementadas

- Self-referencing canonical
- URL absoluta con HTTPS
- Sin parámetros de tracking
- Consistente con og:url

---

## 10. Casos Especiales

### Paginación

[Si es página paginada:]
- Página: [N]
- Canonical approach: [self-ref / canonical a page 1 / rel=prev/next]
- Recomendación: [Estrategia apropiada]

### Variantes de Producto

[Si es página de producto con variantes:]
- Variante actual: [color/size/etc]
- Canonical: [URL]
- Evaluación: [apropiado o no]

### Páginas de Búsqueda/Filtros

[Si es página de búsqueda:]
- Tipo: Búsqueda / Filtro / Categoría
- Canonical strategy: [self-ref / noindex / canonical a categoría]
- Recomendación: [Estrategia SEO apropiada]

---

## 11. Recomendaciones

### Implementación Correcta

**Canonical óptimo para esta página:**
```html
<link rel="canonical" href="[URL recomendada]">
```

**Por qué esta URL:**
- [Justificación]

### Mejores Prácticas Generales

1. **Siempre usar URLs absolutas:**
   ```html
   ✅ <link rel="canonical" href="https://example.com/page">
   ❌ <link rel="canonical" href="/page">
   ```

2. **Protocolo HTTPS:**
   ```html
   ✅ <link rel="canonical" href="https://...">
   ❌ <link rel="canonical" href="http://...">
   ```

3. **Consistency:**
   - Trailing slashes consistentes
   - Dominio consistente (www o non-www)
   - Sin parámetros de tracking

4. **Self-referencing por defecto:**
   - Mayoría de páginas deben auto-referenciarse
   - Solo usar canonical a otra URL cuando sea intencional

### Páginas Relacionadas

**Si esta página tiene variantes, verificar que todas apunten a la correcta canonical:**
```
[Lista de variantes potenciales]
https://example.com/page
https://www.example.com/page
http://example.com/page
https://example.com/page/
https://example.com/page?utm_source=...
```

Todas deberían tener:
```html
<link rel="canonical" href="https://www.example.com/page">
```

---

## Testing & Validation

**Herramientas recomendadas:**

1. **Google Search Console**
   - Verificar en Coverage report si Google respeta el canonical
   - URL Inspection tool para ver canonical detectado

2. **Screaming Frog SEO Spider**
   - Crawl del sitio completo
   - Detectar problemas de canonical en escala

3. **Manual check:**
   - View source de variantes de la misma página
   - Verificar consistencia

---

## Score Detallado

| Criterio | Score | Peso |
|----------|-------|------|
| Presencia de canonical | [X]/20 | 20% |
| Formato de URL válido | [X]/20 | 20% |
| Self-referencing apropiado | [X]/20 | 20% |
| Protocolo consistente | [X]/15 | 15% |
| Dominio consistente | [X]/10 | 10% |
| Query string handling | [X]/10 | 10% |
| Consistencia con otros tags | [X]/5 | 5% |

**Score Total:** [X]/100

---

## Impacto SEO

**Con el canonical actual:**
- ✅ / ⚠️ / ❌ Prevención de contenido duplicado
- ✅ / ⚠️ / ❌ Consolidación de señales de ranking
- ✅ / ⚠️ / ❌ Indexación correcta

**Después de implementar recomendaciones:**
- Mejora esperada: [Descripción]
```

## Ejemplos de Uso

### Ejemplo 1: Verificación General
```
Usuario: Verifica el canonical de https://www.ejemplo.com/page
```

### Ejemplo 2: Diagnóstico de Duplicados
```
Usuario: Tengo problemas de contenido duplicado, verifica mis canonicals
```

### Ejemplo 3: Migración HTTPS
```
Usuario: Migré a HTTPS, ¿están bien los canonicals?
```

## Consideraciones Importantes

### Cuándo Usar Canonical

**Self-referencing (siempre):**
- Todas las páginas deberían tener canonical auto-referenciada
- Previene problemas incluso si no hay duplicados

**Consolidación de variantes:**
- Parámetros de tracking (utm_*, ref, etc.)
- Parámetros de sesión
- Variantes de dominio (www vs non-www)
- Protocolo (http vs https)

**Consolidación de contenido similar:**
- Páginas de impresión vs normal
- Variantes móviles (si no es responsive)
- Productos con variantes menores

### Canonical vs Otras Soluciones

**Canonical tag:**
- Señal "hint" para Google (puede ignorarlo)
- Mantiene URL duplicada accesible
- Útil para variantes legítimas

**301 Redirect:**
- Señal permanente
- Remove URL duplicada
- Usar para duplicados verdaderos

**Noindex:**
- Bloquea indexación
- No consolida señales
- Usar para páginas que no deben aparecer en búsqueda

**Robots.txt:**
- Bloquea crawling
- NO previene indexación
- Usar para archivos, no para contenido

### Limitaciones

Este skill puede:
- Detectar canonical tag
- Validar formato
- Comparar con URL actual
- Identificar problemas comunes

Este skill NO puede:
- Crawlear todas las variantes de la página
- Verificar qué canonical respeta Google
- Acceder a Search Console data
- Analizar sitemap completo

Para análisis completo:
- Usar Google Search Console
- Crawl completo con Screaming Frog
- Verificar variantes manualmente
