---
name: seo-analyzer
description: Realiza análisis SEO completo de sitios web incluyendo meta tags, títulos, descripciones, estructura de headers (h1-h6), y elementos on-page fundamentales. Usa este skill cuando analices optimización para motores de búsqueda o diagnostiques problemas SEO.
allowed-tools: [WebFetch, Grep]
---

# SEO Analyzer

## Propósito

Este skill proporciona un análisis exhaustivo de los factores SEO on-page de un sitio web, evaluando elementos críticos para el posicionamiento en motores de búsqueda y generando recomendaciones accionables para mejorar la visibilidad orgánica.

## Instrucciones

### 1. Análisis del Title Tag

Extrae y evalúa el título de la página:

**Verificaciones:**
- Longitud del title (óptimo: 50-60 caracteres, máximo 70 antes de truncamiento)
- Presencia de keywords relevantes
- Unicidad (no duplicado, no genérico)
- Formato apropiado (ej: "Título de página - Nombre del sitio")
- Presencia en el `<head>`

**Puntuación:**
- Longitud óptima (50-60 chars): +25 puntos
- Longitud aceptable (30-70 chars): +15 puntos
- Demasiado corto (<30) o largo (>70): +5 puntos
- Contains keywords: +25 puntos

### 2. Análisis de Meta Description

Extrae y evalúa la meta descripción:

**Verificaciones:**
- Longitud (óptimo: 150-160 caracteres, máximo 165)
- Incluye call-to-action
- Contiene keywords relevantes
- Es descriptiva y única
- Está presente

**Puntuación:**
- Longitud óptima (150-160 chars): +25 puntos
- Longitud aceptable (120-165 chars): +15 puntos
- Demasiado corta o larga: +5 puntos
- Descriptiva y con keywords: +25 puntos

### 3. Análisis de Estructura de Headers

Extrae y evalúa todos los headers (h1-h6):

**Verificaciones h1:**
- Debe haber exactamente UN h1 por página
- Longitud apropiada (30-70 caracteres)
- Contiene keywords principales
- Es descriptivo del contenido

**Verificaciones h2-h6:**
- Jerarquía lógica (no saltar niveles: h2 → h4)
- Distribución equilibrada
- Headers descriptivos
- Uso de keywords secundarias

**Puntuación:**
- Un h1 único y optimizado: +25 puntos
- Jerarquía correcta: +15 puntos
- Keywords en headers: +10 puntos

### 4. Análisis de Meta Tags Técnicos

Verifica tags técnicos importantes:

**Meta Robots:**
- Verifica `<meta name="robots" content="...">
`
- Detecta "noindex", "nofollow", "index", "follow"
- Identifica posibles problemas de indexación

**Charset y Language:**
- `<meta charset="UTF-8">` presente
- `<html lang="es">` o idioma apropiado
- Declaración de codificación

**Viewport (Mobile):**
- `<meta name="viewport" content="width=device-width, initial-scale=1">`
- Configuración mobile-friendly

### 5. Análisis de Keywords y Contenido

Analiza el uso de keywords en la página:

**Verificaciones:**
- Densidad de keywords (óptimo: 1-2%)
- Keywords en ubicaciones estratégicas (title, h1, primeros 100 palabras)
- Sobre-optimización (keyword stuffing)
- Variaciones y sinónimos

### 6. Análisis de URLs

Evalúa la estructura de la URL:

**Verificaciones:**
- URL descriptiva y legible
- Uso de guiones (-) en lugar de guiones bajos (_)
- Longitud razonable (< 100 caracteres)
- Sin parámetros innecesarios
- Uso de HTTPS

**Puntuación:**
- URL limpia y descriptiva: +10 puntos
- HTTPS: +5 puntos

### 7. Análisis de Links Internos

Revisa la estructura de links internos:

**Verificaciones:**
- Cantidad de links internos
- Anchor text descriptivo
- Links rotos (si es detectable)

### 8. Factores Adicionales

**Favicon:**
- Presencia de favicon

**Language/hreflang:**
- Tags hreflang para sitios multiidioma

**Velocidad de carga:**
- Indicadores básicos de performance

## Output Format

Genera un reporte en formato Markdown:

```markdown
# Análisis SEO
**URL:** [URL analizada]
**Fecha:** [Fecha actual]

## Score General: [X/100]

---

## 1. Title Tag

**Contenido:** `[Título extraído]`
- **Longitud:** [X] caracteres ✅ / ⚠️ / ❌
- **Evaluación:** [Análisis del título]
- **Score:** [X/50]

**Recomendaciones:**
- [Recomendación específica si aplica]

---

## 2. Meta Description

**Contenido:** `[Descripción extraída]`
- **Longitud:** [X] caracteres ✅ / ⚠️ / ❌
- **Evaluación:** [Análisis de la descripción]
- **Score:** [X/50]

**Recomendaciones:**
- [Recomendación específica si aplica]

---

## 3. Estructura de Headers

### H1
- **Cantidad:** [X] (✅ 1 / ⚠️ 0 o >1)
- **Contenido:** `[H1 extraído]`
- **Longitud:** [X] caracteres

### Jerarquía de Headers
```
h1: [cantidad]
  h2: [cantidad]
    h3: [cantidad]
      h4: [cantidad]
        h5: [cantidad]
          h6: [cantidad]
```

**Evaluación:**
- [Análisis de jerarquía]
- **Score:** [X/50]

**Recomendaciones:**
- [Recomendaciones si aplica]

---

## 4. Meta Tags Técnicos

| Tag | Estado | Valor |
|-----|--------|-------|
| Robots | ✅ / ❌ | [content value] |
| Charset | ✅ / ❌ | [charset] |
| Language | ✅ / ❌ | [lang] |
| Viewport | ✅ / ❌ | [viewport] |

**Problemas detectados:**
- [Lista de problemas si los hay]

---

## 5. URL Analysis

**URL:** `[URL completa]`
- **Protocolo:** [HTTP/HTTPS] ✅ / ❌
- **Longitud:** [X] caracteres ✅ / ⚠️ / ❌
- **Estructura:** ✅ Descriptiva / ⚠️ Poco descriptiva / ❌ Parámetros complejos
- **Score:** [X/15]

---

## 6. Análisis de Keywords

**Keywords principales detectadas:**
1. [keyword 1] - [X] menciones
2. [keyword 2] - [X] menciones
3. [keyword 3] - [X] menciones

**Densidad:** [X]% ✅ / ⚠️ / ❌

**Ubicaciones estratégicas:**
- Title: ✅ / ❌
- H1: ✅ / ❌
- Primeros 100 palabras: ✅ / ❌
- Meta description: ✅ / ❌

---

## Resumen de Recomendaciones Prioritarias

### 🔴 Crítico (Alta Prioridad)
1. [Problema crítico 1]
2. [Problema crítico 2]

### 🟡 Importante (Media Prioridad)
1. [Problema importante 1]
2. [Problema importante 2]

### 🟢 Optimizaciones (Baja Prioridad)
1. [Optimización 1]
2. [Optimización 2]

---

## Checklist SEO

- [ ] Title tag optimizado (50-60 chars, con keywords)
- [ ] Meta description presente (150-160 chars)
- [ ] Un solo H1 por página
- [ ] Jerarquía de headers lógica
- [ ] URL descriptiva y limpia
- [ ] HTTPS habilitado
- [ ] Meta robots configurado correctamente
- [ ] Charset declarado
- [ ] Viewport para mobile
- [ ] Keywords en ubicaciones estratégicas

**Completado:** [X/10] ítems
```

## Ejemplos de Uso

### Ejemplo 1: Análisis Completo
```
Usuario: Analiza el SEO de https://www.ejemplo.com
```

### Ejemplo 2: Análisis con Enfoque
```
Usuario: Verifica los meta tags y estructura de headers de mi sitio web
```

### Ejemplo 3: Comparación
```
Usuario: Compara el SEO de https://sitio-a.com vs https://sitio-b.com
```

## Consideraciones Importantes

### Scoring System

El score total se calcula de 100 puntos:
- Title Tag: 25 puntos
- Meta Description: 25 puntos
- Headers (H1-H6): 25 puntos
- URL Structure: 10 puntos
- Technical Meta Tags: 10 puntos
- Keyword Usage: 5 puntos

### Rangos de Evaluación

- **90-100:** Excelente optimización SEO
- **70-89:** Buena optimización, mejoras menores
- **50-69:** Optimización moderada, mejoras significativas necesarias
- **30-49:** Optimización pobre, requiere trabajo urgente
- **0-29:** Sin optimización SEO, rediseño necesario

### Buenas Prácticas

1. **Title Tag:**
   - Fórmula ideal: "Keyword principal - Keyword secundaria | Marca"
   - Evitar "Inicio", "Home", "Untitled"
   - Único para cada página

2. **Meta Description:**
   - Incluir call-to-action ("Descubre", "Aprende", "Compra ahora")
   - Resumir el valor único de la página
   - Única para cada página

3. **Headers:**
   - H1 = tema principal de la página
   - H2 = secciones principales
   - H3-H6 = subsecciones
   - No usar headers solo para estilos

4. **Keywords:**
   - Usar variaciones naturales
   - Evitar repetición excesiva
   - Contexto > densidad

### Limitaciones

Este skill analiza factores SEO on-page visibles en el HTML. No puede:
- Analizar SEO técnico avanzado (Core Web Vitals exactos, mobile-friendliness score)
- Verificar backlinks o autoridad del dominio
- Medir rankings actuales en buscadores
- Analizar contenido renderizado por JavaScript (solo HTML inicial)
- Evaluar la calidad del contenido desde perspectiva humana

Para análisis más profundo, combinar con otros skills:
- `page-speed-analyzer` para performance
- `structured-data-validator` para rich snippets
- `meta-tags-checker` para social media
- `canonical-checker` para problemas de duplicación
