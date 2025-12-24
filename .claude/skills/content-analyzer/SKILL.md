---
name: content-analyzer
description: Analiza calidad de contenido incluyendo densidad de keywords, métricas de readability, longitud de contenido, distribución de headings, y estructura general. Usa este skill cuando optimices contenido para SEO o mejores legibilidad.
allowed-tools: [WebFetch, Grep]
---

# Content Analyzer

## Propósito

Este skill evalúa la calidad, estructura, y optimización SEO del contenido textual de una página web, proporcionando métricas de legibilidad, análisis de keywords, y recomendaciones para mejorar el contenido.

## Instrucciones

### 1. Extracción del Contenido Principal

Identificar y extraer el contenido principal (main content) de la página:

**Elementos a buscar:**
- `<main>` tag
- `<article>` tag
- `<div class="content">` o similar
- Contenido dentro de section/article tags

**Elementos a excluir:**
- `<nav>` - Navegación
- `<header>` - Header del sitio
- `<footer>` - Footer
- `<aside>` - Sidebar
- `<div class="sidebar">` o similar
- Comentarios y ads

**Extracción:**
- Todo el texto visible del main content
- Preservar estructura (párrafos, listas, etc.)
- Excluir código, scripts, estilos

### 2. Análisis de Longitud de Contenido

Contar palabras del contenido principal:

**Métricas básicas:**
- Total de palabras
- Total de caracteres (con espacios)
- Total de caracteres (sin espacios)
- Cantidad de párrafos
- Cantidad de oraciones

**Benchmarks por tipo de contenido:**

**Blog post / Article:**
- Mínimo: 300 palabras
- Recomendado: 800-1500 palabras
- Óptimo para SEO: 1500-2500 palabras
- Long-form: 2500+ palabras

**Product page:**
- Mínimo: 150 palabras
- Recomendado: 300-500 palabras

**Homepage:**
- Mínimo: 200 palabras
- Varía según propósito

**Landing page:**
- Varía ampliamente (300-1000 palabras)

**Evaluación:**
```
< 300 palabras: ⚠️ Contenido muy corto (thin content)
300-800 palabras: ⚠️ Contenido breve
800-1500 palabras: ✅ Longitud adecuada
1500-2500 palabras: ✅ Longitud óptima
> 2500 palabras: ✅ Long-form content
```

### 3. Análisis de Legibilidad (Readability)

Calcular métricas de legibilidad:

**Longitud promedio de palabra:**
```
Total caracteres / Total palabras
```
- Ideal: 4-6 caracteres promedio
- > 7: Puede ser difícil de leer

**Longitud promedio de oración:**
```
Total palabras / Total oraciones
```
- Ideal: 15-20 palabras por oración
- < 10: Muy corto, puede parecer simplista
- 10-20: ✅ Óptimo
- 20-30: ⚠️ Aceptable, puede ser complejo
- > 30: ❌ Demasiado largo, difícil de leer

**Párrafos:**
- Longitud promedio de párrafo (oraciones por párrafo)
- Ideal: 2-4 oraciones
- > 6 oraciones: Párrafo muy largo

**Readability Score (simplificado):**
```
Score = 100 - (promedio palabras/oración * 2) - (promedio caracteres/palabra * 5)
```
- 90-100: Muy fácil (5th grade)
- 80-90: Fácil (6th grade)
- 70-80: Bastante fácil (7th grade)
- 60-70: Estándar (8th-9th grade)
- 50-60: Bastante difícil (10th-12th grade)
- 30-50: Difícil (college level)
- 0-30: Muy difícil (college graduate)

**Target:** 60-70 para contenido web general

### 4. Análisis de Keywords

Identificar y analizar palabras clave:

**Extracción de keywords:**
- Palabras más frecuentes (excluyendo stop words)
- Frases de 2-3 palabras (bigrams, trigrams)

**Stop words comunes en español:**
```
el, la, los, las, de, del, a, al, en, y, o, un, una, es, por, para,
con, que, como, este, esta, pero, su, sus, más, muy, etc.
```

**Métricas de keywords:**

**Densidad de keyword:**
```
Densidad = (frecuencia de keyword / total palabras) * 100
```

**Densidad óptima:**
- Keyword principal: 0.5-2.5%
- Keywords secundarias: 0.3-1%
- > 3%: ⚠️ Keyword stuffing

**Top keywords (5-10):**
- Listar palabras más frecuentes con su conteo
- Calcular densidad de cada una
- Identificar si hay sobre-optimización

### 5. Análisis de Ubicación de Keywords

Verificar presencia de keywords en ubicaciones estratégicas:

**Ubicaciones críticas:**

**Primeras 100 palabras:**
- ✅ Keyword principal presente
- ❌ Keyword ausente

**Título (H1):**
- ✅ Keyword en H1
- ❌ Keyword ausente en H1

**Subtítulos (H2-H3):**
- Contar presencia en headers
- ✅ Presente en al menos 1-2 H2/H3
- ⚠️ Ausente en headers

**Último párrafo:**
- ✅ Keyword presente (refuerza tema)
- ⚠️ Ausente

**Meta description:**
- ✅ Keyword presente
- ⚠️ Ausente

### 6. Análisis de Estructura de Headers

Evaluar distribución y jerarquía de encabezados:

**Conteo por nivel:**
```
H1: [N]
H2: [N]
H3: [N]
H4: [N]
H5: [N]
H6: [N]
```

**Evaluación de distribución:**
- Relación H2:H3 (ideal: 1:2 a 1:4)
- Uso de H4-H6 (típicamente innecesario)

**Longitud de headers:**
- H1: 20-70 caracteres
- H2: 20-60 caracteres
- H3-H6: 15-50 caracteres

**Descripción de headers:**
- ✅ Descriptivos del contenido que encabezan
- ⚠️ Genéricos ("Introducción", "Conclusión")
- ❌ Solo keywords sin contexto

### 7. Análisis de Estructura de Párrafos

Evaluar organización del contenido:

**Distribución de párrafos:**
- Total de párrafos
- Párrafos muy cortos (< 20 palabras)
- Párrafos muy largos (> 150 palabras)
- Longitud promedio

**Evaluación:**
```
✅ Párrafos balanceados (40-100 palabras)
⚠️ Muchos párrafos muy largos (> 150 palabras)
⚠️ Muchos párrafos muy cortos (< 20 palabras)
```

**Bloques de texto:**
- Identificar "walls of text" (múltiples párrafos largos consecutivos)
- Recomendar romper con subheadings, listas, o imágenes

### 8. Análisis de Listas y Formato

Detectar uso de elementos de formato:

**Listas:**
- Listas ordenadas (`<ol>`)
- Listas desordenadas (`<ul>`)
- Total de ítems en listas

**Beneficios de listas:**
- Mejoran scannability
- Rompen bloques de texto
- Featured snippets en Google

**Otros elementos:**
- `<blockquote>` - Citas
- `<em>` / `<i>` - Énfasis
- `<strong>` / `<b>` - Negrita
- `<code>` - Código

**Evaluación:**
- ✅ Uso balanceado de formato
- ⚠️ Falta de variación (solo párrafos)
- ⚠️ Sobre-uso de negrita/énfasis

### 9. Análisis de Enlaces Internos

Evaluar links internos del contenido:

**Métricas:**
- Total de enlaces internos
- Enlaces a páginas relacionadas
- Anchor text de enlaces

**Benchmarks:**
```
Por cada 300 palabras: 1-3 enlaces internos
< 1 enlace/300 palabras: ⚠️ Poco interlinking
> 5 enlaces/300 palabras: ⚠️ Demasiados enlaces
```

**Anchor text:**
- ✅ Descriptivo ("guía de SEO")
- ⚠️ Genérico ("click aquí", "leer más")

### 10. Análisis de Contenido Multimedia

Verificar presencia de elementos multimedia:

**Elementos a contar:**
- Imágenes
- Videos (embeds)
- Infografías
- Tablas
- Gráficos

**Proporción imagen:texto:**
```
Recomendado: 1 imagen cada 300-500 palabras
```

**Evaluación:**
- ✅ Contenido mixto (texto + visual)
- ⚠️ Solo texto (puede ser aburrido)
- ⚠️ Demasiadas imágenes (distrae)

### 11. Detección de Problemas de Contenido

**Red flags de calidad:**

**Duplicate content (interno):**
- Frases repetidas múltiples veces
- Párrafos idénticos

**Keyword stuffing:**
- Densidad de keyword > 3%
- Uso antinatural de keywords
- Repetición excesiva

**Thin content:**
- < 300 palabras en página de contenido
- Poco valor agregado

**Contenido genérico:**
- Frases muy comunes
- Falta de insights únicos

**Problemas técnicos:**
- Texto oculto (display: none)
- Texto del mismo color que fondo
- Contenido en iframes

### 12. Análisis de Tono y Estilo

Indicadores básicos de tono:

**Persona gramatical:**
- Primera persona (yo, nosotros)
- Segunda persona (tú, usted)
- Tercera persona (él, ella, ellos)

**Voz:**
- Activa vs pasiva (contar aproximado)
- Preferir voz activa para claridad

**Preguntas:**
- Cantidad de preguntas en el texto
- Uso de preguntas para engagement

### 13. Análisis de Llamados a Acción (CTAs)

Detectar CTAs en el contenido:

**Buscar patrones:**
- "Haga clic", "Descargue", "Regístrese"
- Botones con texto
- Links destacados

**Evaluación:**
- ✅ CTAs claros y relevantes
- ⚠️ Sin CTAs (página sin conversión)
- ⚠️ Demasiados CTAs (confunde)

## Output Format

```markdown
# Análisis de Contenido
**URL:** [URL]
**Fecha:** [Fecha]

## Score General: [X]/100

---

## 1. Métricas Básicas

| Métrica | Valor | Evaluación |
|---------|-------|------------|
| Total palabras | [N] | ✅ / ⚠️ / ❌ |
| Total caracteres | [N] | - |
| Párrafos | [N] | ✅ / ⚠️ |
| Oraciones | [N] | - |
| Tiempo de lectura | ~[N] min | - |

**Evaluación de longitud:**
- [Descripción basada en tipo de contenido]
- Tipo detectado: [Blog post / Product / etc.]
- Benchmark: [rango de palabras recomendado]
- Estado: ✅ Óptimo / ⚠️ Corto / ❌ Muy corto (thin content)

**Score:** [X]/20

---

## 2. Análisis de Legibilidad

### Métricas de Legibilidad

| Métrica | Valor | Ideal | Evaluación |
|---------|-------|-------|------------|
| Palabras/oración | [N] | 15-20 | ✅ / ⚠️ / ❌ |
| Caracteres/palabra | [N] | 4-6 | ✅ / ⚠️ / ❌ |
| Oraciones/párrafo | [N] | 2-4 | ✅ / ⚠️ / ❌ |

**Readability Score:** [X]/100
- Nivel: [Descripción del nivel de lectura]
- Target audience: ✅ Apropiado / ⚠️ Muy complejo / ⚠️ Muy simple

**Distribución de longitud de oraciones:**
```
Cortas (< 10 palabras): [N] ([X]%)
Medias (10-20 palabras): [N] ([X]%) ✅
Largas (20-30 palabras): [N] ([X]%)
Muy largas (> 30 palabras): [N] ([X]%) ⚠️
```

**Recomendaciones:**
- [Lista de sugerencias para mejorar legibilidad]

**Score:** [X]/20

---

## 3. Análisis de Keywords

### Top Keywords (excl. stop words)

| Rank | Keyword | Frecuencia | Densidad | Evaluación |
|------|---------|------------|----------|------------|
| 1 | [palabra] | [N] | [X]% | ✅ / ⚠️ / ❌ |
| 2 | [palabra] | [N] | [X]% | ✅ / ⚠️ / ❌ |
| 3 | [palabra] | [N] | [X]% | ✅ / ⚠️ / ❌ |
| 4 | [palabra] | [N] | [X]% | ✅ / ⚠️ / ❌ |
| 5 | [palabra] | [N] | [X]% | ✅ / ⚠️ / ❌ |

### Frases Clave (2-3 palabras)

| Frase | Frecuencia |
|-------|------------|
| [frase] | [N] |
| [frase] | [N] |
| [frase] | [N] |

**Evaluación de densidad:**
- Keyword principal: [keyword] - [X]%
  - ✅ Óptimo (0.5-2.5%)
  - ⚠️ Baja (< 0.5%)
  - ❌ Alta - keyword stuffing (> 3%)

**Problemas detectados:**
- [Lista de issues si hay keyword stuffing o falta de focus keyword]

**Score:** [X]/20

---

## 4. Ubicación Estratégica de Keywords

**Keyword principal:** [keyword detectada]

| Ubicación | Presente | Evaluación |
|-----------|----------|------------|
| H1 (título) | ✅ / ❌ | [Importancia: crítica] |
| Primeras 100 palabras | ✅ / ❌ | [Importancia: alta] |
| Subtítulos (H2/H3) | ✅ / ❌ | [Cantidad: N] |
| Último párrafo | ✅ / ❌ | [Importancia: media] |
| Meta description | ✅ / ❌ | [Importancia: alta] |
| URL | ✅ / ❌ | [Importancia: media] |

**Evaluación general:**
- [Descripción de qué tan bien está optimizada la ubicación de keywords]

**Score:** [X]/15

---

## 5. Estructura de Headers

### Jerarquía de Headings

```
H1: [N] - "[contenido]"
  H2: [N]
    - "[ejemplo de H2]"
    - "[ejemplo de H2]"
    H3: [N]
      - "[ejemplo de H3]"
  H2: [N]
    ...
```

**Distribución:**
- Total headers: [N]
- Ratio H2:H3: [N]:[N]
- Uso de H4+: [N] (⚠️ si es excesivo)

**Calidad de headers:**
- ✅ Descriptivos y informativos
- ⚠️ Algunos genéricos
- ❌ Solo keywords sin contexto

**Longitud:**
- Headers muy largos (> 70 chars): [N]
- Headers muy cortos (< 15 chars): [N]

**Problemas:**
- [Lista de issues con jerarquía]

**Score:** [X]/10

---

## 6. Estructura de Párrafos

**Estadísticas:**
- Total párrafos: [N]
- Longitud promedio: [N] palabras
- Párrafos cortos (< 20 palabras): [N]
- Párrafos largos (> 150 palabras): [N] ⚠️

**"Walls of text" detectados:**
- Bloques de [N]+ párrafos largos consecutivos: [N ubicaciones]

**Recomendaciones:**
- Romper párrafos largos
- Agregar subheadings cada 200-300 palabras
- Usar listas donde sea apropiado

**Score:** [X]/10

---

## 7. Formato y Elementos Visuales

### Elementos de Formato

| Elemento | Cantidad | Evaluación |
|----------|----------|------------|
| Listas (ul/ol) | [N] | ✅ / ⚠️ Agregar más |
| Ítems en listas | [N] | - |
| Negritas/énfasis | [N] | ✅ / ⚠️ Sobreuso |
| Blockquotes | [N] | - |
| Tablas | [N] | - |
| Código | [N] | - |

### Contenido Multimedia

| Tipo | Cantidad | Ratio |
|------|----------|-------|
| Imágenes | [N] | [N palabras/imagen] |
| Videos | [N] | - |
| Infografías | [N] | - |

**Evaluación:**
- ✅ Buen balance texto/visual
- ⚠️ Muy poco contenido visual
- ⚠️ Solo texto (puede ser monótono)

**Recomendación:**
- Ideal: 1 imagen cada 300-500 palabras
- Actual: 1 imagen cada [N] palabras

**Score:** [X]/5

---

## 8. Enlaces Internos

**Estadísticas:**
- Enlaces internos: [N]
- Ratio: [N enlaces cada N palabras]
- Benchmark: 1-3 enlaces cada 300 palabras

**Anchor text:**
- Descriptivo: [N] ✅
- Genérico ("click aquí"): [N] ⚠️

**Evaluación:**
- ✅ Buen interlinking
- ⚠️ Poco interlinking (oportunidades perdidas)
- ⚠️ Demasiados enlaces (distrae)

**Score:** [X]/5

---

## 9. Problemas de Calidad

### 🔴 Problemas Críticos

[Si no hay:]
✅ No se detectaron problemas críticos

[Si hay:]

1. **Thin content**
   - Problema: Solo [N] palabras (mínimo 300 recomendado)
   - Impacto: Bajo valor para usuarios y SEO
   - Solución: Expandir contenido con más detalles, ejemplos, casos de uso

2. **Keyword stuffing**
   - Problema: "[keyword]" aparece con densidad del [X]% (> 3%)
   - Impacto: Penalización SEO, lectura antinatural
   - Solución: Reducir menciones, usar sinónimos

### ⚠️ Advertencias

1. **[Advertencia si aplica]**
   - Problema: [Descripción]
   - Solución: [Recomendación]

### ✅ Buenas Prácticas Implementadas

- Longitud de contenido adecuada
- Keywords en ubicaciones estratégicas
- Buena estructura de headers
- [Otras buenas prácticas]

**Score:** [X]/5

---

## 10. Llamados a Acción (CTAs)

**CTAs detectados:** [N]

**Ejemplos:**
- "[Texto del CTA]" - [ubicación]
- "[Texto del CTA]" - [ubicación]

**Evaluación:**
- ✅ CTAs claros y relevantes
- ⚠️ Sin CTAs (página sin objetivo de conversión)
- ⚠️ Demasiados CTAs
- ⚠️ CTAs poco claros

**Score:** [X]/5

---

## Resumen de Recomendaciones

### 🔴 Alta Prioridad

1. **[Recomendación]**
   - Problema: [Descripción]
   - Solución: [Acción específica]
   - Impacto: [Beneficio esperado]

### 🟡 Media Prioridad

1. **[Recomendación]**
   - [Detalles]

### 🟢 Optimizaciones

1. **[Mejora]**
   - [Detalles]

---

## Score por Categoría

| Categoría | Score | Peso |
|-----------|-------|------|
| Longitud de contenido | [X]/20 | 20% |
| Legibilidad | [X]/20 | 20% |
| Keywords | [X]/20 | 20% |
| Ubicación keywords | [X]/15 | 15% |
| Estructura headers | [X]/10 | 10% |
| Estructura párrafos | [X]/10 | 10% |
| Formato/multimedia | [X]/5 | 5% |

**Score Total:** [X]/100

**Nivel de calidad:**
- 90-100: Excelente contenido
- 70-89: Buen contenido, mejoras menores
- 50-69: Contenido aceptable, requiere optimización
- 30-49: Contenido pobre, mejoras significativas necesarias
- 0-29: Contenido deficiente, reescritura recomendada
```

## Ejemplos de Uso

### Ejemplo 1: Análisis Completo
```
Usuario: Analiza el contenido de https://www.ejemplo.com/articulo
```

### Ejemplo 2: Optimización SEO
```
Usuario: ¿Está bien optimizado el contenido de mi blog post para "marketing digital"?
```

### Ejemplo 3: Mejora de Legibilidad
```
Usuario: ¿Cómo puedo hacer mi contenido más fácil de leer?
```

## Consideraciones Importantes

### Limitaciones

Este skill analiza contenido estático HTML. NO puede:
- Evaluar calidad subjetiva del contenido
- Verificar accuracy de información
- Analizar contenido cargado dinámicamente con JS
- Comparar con contenido de competencia
- Evaluar engagement real de usuarios

### Contexto Importa

- **Tipo de contenido:** Blog post, product page, homepage tienen diferentes benchmarks
- **Audiencia:** Contenido técnico puede tener scores de legibilidad más bajos intencionalmente
- **Propósito:** Contenido informativo vs transaccional tiene diferentes objetivos

### Complementos

Combinar con:
- `seo-analyzer` - Optimización SEO general
- `accessibility-checker` - Legibilidad para lectores de pantalla
- Copywriting humano - Calidad y persuasión del contenido
