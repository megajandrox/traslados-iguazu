
---
name: accessibility-checker
description: Valida cumplimiento con WCAG 2.1 y estándares de accesibilidad web incluyendo HTML semántico, ARIA labels, navegación por teclado, contraste de colores, y compatibilidad con lectores de pantalla. Usa este skill cuando evalúes accesibilidad o asegures compliance con estándares de inclusión.
allowed-tools: [WebFetch, Grep]
---

# Accessibility Checker

## Propósito

Este skill evalúa la accesibilidad de sitios web según los estándares WCAG 2.1 (Web Content Accessibility Guidelines), identificando barreras que podrían impedir el acceso a personas con discapacidades visuales, auditivas, motoras o cognitivas.

## Instrucciones

### 1. Análisis de HTML Semántico

Verifica el uso correcto de elementos semánticos HTML5:

**Elementos a buscar:**
- `<header>` - Encabezado de página o sección
- `<nav>` - Navegación principal
- `<main>` - Contenido principal (debe ser único)
- `<article>` - Contenido independiente
- `<section>` - Secciones temáticas
- `<aside>` - Contenido complementario
- `<footer>` - Pie de página

**Evaluación:**
- Presencia de elementos semánticos vs `<div>` genéricos
- Uso apropiado (no usar `<nav>` para contenido no navegacional)
- Estructura lógica del documento

**WCAG:** Principio Perceptible - Pauta 1.3.1 (Nivel A)

### 2. Análisis de Imágenes y Alternativas de Texto

Examina todas las imágenes y su accesibilidad:

**Verificaciones:**
- Todas las `<img>` tienen atributo `alt`
- El `alt` es descriptivo (no "imagen", "foto", "banner")
- Imágenes decorativas tienen `alt=""` (vacío, no omitido)
- Imágenes complejas (gráficos, diagramas) tienen descripción extendida
- Iconos funcionales tienen texto alternativo apropiado

**Casos especiales:**
- Logo: `alt="Nombre de la empresa"`
- Botones de imagen: `alt="Acción que realiza"`
- Imágenes decorativas: `alt=""`
- Captchas: alternativas disponibles

**WCAG:** Pauta 1.1.1 - Contenido no textual (Nivel A)

### 3. Análisis de Formularios

Evalúa la accesibilidad de formularios:

**Labels:**
- Cada `<input>`, `<select>`, `<textarea>` tiene un `<label>` asociado
- Asociación correcta via `for="id"` o wrapping
- Labels visibles (no solo placeholders)

**Estructura:**
```html
✅ Correcto:
<label for="nombre">Nombre:</label>
<input type="text" id="nombre" name="nombre">

❌ Incorrecto:
<input type="text" placeholder="Nombre">
```

**Campos requeridos:**
- Indicación visual y programática (`required` attribute)
- Mensajes de error accesibles (`aria-describedby`, `aria-invalid`)

**Agrupación:**
- Uso de `<fieldset>` y `<legend>` para grupos de campos relacionados

**WCAG:** Pauta 1.3.1, 3.3.2, 4.1.2

### 4. Análisis de Estructura de Headings

Verifica la jerarquía de encabezados para navegación con lectores de pantalla:

**Verificaciones:**
- Existe un H1 (debe haber exactamente uno)
- No se saltan niveles (no pasar de H2 a H4)
- Jerarquía lógica que refleja la estructura del contenido
- Headings descriptivos del contenido que encabezan

**Ejemplo de jerarquía correcta:**
```
H1 - Título principal
  H2 - Sección 1
    H3 - Subsección 1.1
    H3 - Subsección 1.2
  H2 - Sección 2
    H3 - Subsección 2.1
```

**WCAG:** Pauta 1.3.1, 2.4.6 (Nivel AA)

### 5. Análisis ARIA (Accessible Rich Internet Applications)

Examina el uso de atributos ARIA:

**Landmarks ARIA:**
- `role="banner"` (header)
- `role="navigation"` (nav)
- `role="main"` (main)
- `role="complementary"` (aside)
- `role="contentinfo"` (footer)
- `role="search"` (búsqueda)

**Estados y propiedades:**
- `aria-label` y `aria-labelledby` para etiquetas
- `aria-describedby` para descripciones adicionales
- `aria-hidden="true"` para elementos decorativos
- `aria-live` para contenido dinámico
- `aria-expanded`, `aria-controls` para componentes interactivos

**Buenas prácticas:**
- No usar ARIA si HTML semántico es suficiente
- No sobrescribir semántica nativa con roles incorrectos

**WCAG:** Pauta 4.1.2 (Nivel A)

### 6. Análisis de Navegación por Teclado

Verifica la navegabilidad con teclado:

**Verificaciones:**
- Todos los elementos interactivos son focusables (links, buttons, form fields)
- Orden de tabulación lógico (no usar `tabindex` > 0)
- Focus visible (no `outline: none` sin alternativa)
- Sin keyboard traps (puedes entrar y salir de todos los componentes)

**Indicadores:**
- Buscar `tabindex` en el HTML
- Verificar estilos de `:focus`
- Detectar JavaScript que pueda afectar navegación

**WCAG:** Pauta 2.1.1, 2.1.2, 2.4.7 (Niveles A y AA)

### 7. Análisis de Contraste de Color

Identifica posibles problemas de contraste (nota: análisis básico):

**Verificaciones:**
- Buscar estilos inline que puedan indicar bajo contraste
- Identificar combinaciones problemáticas comunes (gris claro sobre blanco, amarillo sobre blanco)
- Verificar si hay indicadores de color como único medio de información

**Ratios requeridos WCAG:**
- Texto normal: mínimo 4.5:1 (Nivel AA), 7:1 (Nivel AAA)
- Texto grande (18pt+ o 14pt bold): mínimo 3:1 (Nivel AA), 4.5:1 (Nivel AAA)

**Nota:** El análisis visual completo requiere herramientas especializadas. Este skill identifica patrones problemáticos evidentes.

**WCAG:** Pauta 1.4.3 (Nivel AA), 1.4.6 (Nivel AAA)

### 8. Análisis de Contenido Multimedia

Verifica accesibilidad de contenido multimedia:

**Video:**
- `<video>` tiene subtítulos (captions) via `<track kind="captions">`
- Transcripciones disponibles
- Descripciones de audio para contenido visual

**Audio:**
- Transcripciones disponibles
- Controles accesibles

**WCAG:** Pauta 1.2 (varios niveles)

### 9. Análisis de Links

Evalúa la accesibilidad de enlaces:

**Verificaciones:**
- Texto del link descriptivo (no "click aquí", "más info", "leer más")
- Links diferenciados de texto normal (no solo por color)
- Target del link predecible
- Links a archivos indican tipo y tamaño

**Ejemplos:**
```
❌ <a href="...">Click aquí</a>
✅ <a href="...">Descargar informe anual 2024 (PDF, 2MB)</a>
```

**WCAG:** Pauta 2.4.4 (Nivel A), 2.4.9 (Nivel AAA)

### 10. Análisis de Idioma

Verifica la declaración de idioma:

**Verificaciones:**
- Atributo `lang` en el `<html>` tag
- Atributo `lang` en contenido en otro idioma
- Código de idioma válido (ISO 639-1)

```html
✅ <html lang="es">
✅ <p lang="en">This paragraph is in English</p>
```

**WCAG:** Pauta 3.1.1 (Nivel A), 3.1.2 (Nivel AA)

## Output Format

Genera un reporte detallado en Markdown:

```markdown
# Reporte de Accesibilidad
**URL:** [URL analizada]
**Fecha:** [Fecha actual]
**Estándar:** WCAG 2.1

## Score General: [X/100]

---

## Cumplimiento por Nivel WCAG

| Nivel | Cumplimiento | Problemas |
|-------|-------------|-----------|
| A (Mínimo) | [X]% | [N] issues |
| AA (Recomendado) | [X]% | [N] issues |
| AAA (Avanzado) | [X]% | [N] issues |

---

## 1. HTML Semántico

**Elementos encontrados:**
- `<header>`: ✅ / ❌
- `<nav>`: ✅ / ❌
- `<main>`: ✅ / ❌
- `<article>`: ✅ / ❌
- `<aside>`: ✅ / ❌
- `<footer>`: ✅ / ❌

**Evaluación:** [Descripción del uso de HTML semántico]
**Score:** [X/15] ✅ / ⚠️ / ❌

**Problemas:**
- [Lista de problemas encontrados]

---

## 2. Imágenes y Texto Alternativo

**Estadísticas:**
- Total de imágenes: [N]
- Con alt: [N] ([X]%)
- Sin alt: [N] ([X]%)
- Alt vacío (decorativas): [N]
- Alt descriptivo: [N]

**Problemas encontrados:**
```
[Lista de imágenes sin alt o con alt problemático]
```

**Score:** [X/20] ✅ / ⚠️ / ❌

---

## 3. Formularios

**Estadísticas:**
- Total de inputs: [N]
- Con label asociado: [N] ([X]%)
- Sin label: [N]
- Con placeholder únicamente: [N]

**Problemas encontrados:**
- [Lista de campos sin labels apropiados]

**Score:** [X/15] ✅ / ⚠️ / ❌

---

## 4. Estructura de Headings

**Jerarquía:**
```
H1: [N] - [Contenido]
  H2: [N]
    H3: [N]
      H4: [N]
        H5: [N]
          H6: [N]
```

**Problemas:**
- [Lista de problemas de jerarquía]

**Score:** [X/10] ✅ / ⚠️ / ❌

---

## 5. ARIA Landmarks y Atributos

**Landmarks encontrados:**
- role="banner": ✅ / ❌
- role="navigation": ✅ / ❌
- role="main": ✅ / ❌
- role="contentinfo": ✅ / ❌

**Atributos ARIA detectados:**
- [Lista de atributos ARIA en uso]

**Problemas:**
- [Uso incorrecto de ARIA si aplica]

**Score:** [X/15] ✅ / ⚠️ / ❌

---

## 6. Navegación por Teclado

**Verificaciones:**
- Focus visible: ✅ / ⚠️ / ❌
- Tabindex apropiado: ✅ / ⚠️ / ❌
- Orden lógico: ✅ / ⚠️ / ❌

**Problemas detectados:**
- [Lista de problemas]

**Score:** [X/10] ✅ / ⚠️ / ❌

---

## 7. Contraste de Color

**Análisis básico:**
- [Indicadores de posibles problemas de contraste]

**Nota:** Para análisis detallado de contraste, usar herramientas especializadas como WebAIM Contrast Checker.

**Score:** [X/5] ✅ / ⚠️ / ❌

---

## 8. Multimedia

**Elementos multimedia:**
- Videos: [N]
- Con subtítulos: [N]
- Audios: [N]
- Con transcripción: [N]

**Score:** [X/5] ✅ / ⚠️ / ❌ / N/A

---

## 9. Links

**Estadísticas:**
- Total de links: [N]
- Links descriptivos: [N]
- Links genéricos ("click aquí", etc.): [N]

**Problemas:**
- [Lista de links con texto no descriptivo]

**Score:** [X/5] ✅ / ⚠️ / ❌

---

## 10. Idioma

- Atributo lang en HTML: ✅ `[código]` / ❌
- Código de idioma válido: ✅ / ❌

**Score:** [X/5] ✅ / ⚠️ / ❌

---

## Resumen de Problemas

### 🔴 Críticos (Nivel A - Bloqueantes)
1. [Problema que viola WCAG Nivel A]
2. [Problema que viola WCAG Nivel A]

### 🟡 Importantes (Nivel AA - Recomendado)
1. [Problema que viola WCAG Nivel AA]
2. [Problema que viola WCAG Nivel AA]

### 🟢 Mejoras (Nivel AAA - Opcional)
1. [Mejora para alcanzar Nivel AAA]
2. [Mejora para alcanzar Nivel AAA]

---

## Recomendaciones Prioritarias

1. **[Título de la recomendación]**
   - Problema: [Descripción]
   - Solución: [Cómo resolverlo]
   - WCAG: [Pauta específica]

2. **[Título de la recomendación]**
   - Problema: [Descripción]
   - Solución: [Cómo resolverlo]
   - WCAG: [Pauta específica]

---

## Checklist de Accesibilidad

### Nivel A (Mínimo)
- [ ] Imágenes tienen texto alternativo
- [ ] Formularios tienen labels
- [ ] Estructura de headings lógica
- [ ] Idioma declarado
- [ ] Contenido accesible por teclado
- [ ] Sin keyboard traps

### Nivel AA (Recomendado)
- [ ] Contraste de color suficiente
- [ ] Múltiples formas de navegación
- [ ] Focus visible
- [ ] Links descriptivos
- [ ] Labels visibles
- [ ] Cambios de idioma marcados

### Nivel AAA (Avanzado)
- [ ] Contraste de color mejorado
- [ ] Descripciones extendidas para multimedia
- [ ] Links muy descriptivos
- [ ] Ayuda contextual disponible

**Completado:** Nivel A: [X/6] | Nivel AA: [X/6] | Nivel AAA: [X/4]

---

## Impacto por Tipo de Discapacidad

| Tipo | Barreras Encontradas | Nivel de Impacto |
|------|---------------------|------------------|
| Visual (Ceguera) | [N] problemas | Alto / Medio / Bajo |
| Visual (Baja visión) | [N] problemas | Alto / Medio / Bajo |
| Motora | [N] problemas | Alto / Medio / Bajo |
| Auditiva | [N] problemas | Alto / Medio / Bajo |
| Cognitiva | [N] problemas | Alto / Medio / Bajo |
```

## Ejemplos de Uso

### Ejemplo 1: Evaluación Completa
```
Usuario: Analiza la accesibilidad de https://www.ejemplo.com
```

### Ejemplo 2: Enfoque Específico
```
Usuario: Verifica si los formularios de mi sitio son accesibles
```

### Ejemplo 3: Compliance Check
```
Usuario: Necesito saber si mi sitio cumple con WCAG 2.1 Nivel AA
```

## Consideraciones Importantes

### Niveles WCAG

- **Nivel A:** Mínimo legal en muchas jurisdicciones. El sitio es parcialmente accesible.
- **Nivel AA:** Estándar recomendado. El sitio es accesible para la mayoría de usuarios.
- **Nivel AAA:** Máxima accesibilidad. Difícil de alcanzar para todo el contenido.

### Priorización

1. **Primero:** Nivel A (bloqueantes)
2. **Segundo:** Nivel AA (recomendado, a menudo requerido legalmente)
3. **Tercero:** Nivel AAA (mejoras incrementales)

### Testing Real

Este análisis automatizado complementa pero NO reemplaza:
- Testing con lectores de pantalla reales (NVDA, JAWS, VoiceOver)
- Pruebas de navegación por teclado manual
- Pruebas con usuarios con discapacidades

### Limitaciones

Este skill puede detectar:
- Problemas estructurales en el HTML
- Ausencia de atributos requeridos
- Patrones conocidos de inaccesibilidad

Este skill NO puede:
- Evaluar la calidad del texto alternativo (solo su presencia)
- Medir contraste de color exacto (requiere renderizado visual)
- Probar interacciones dinámicas complejas con JavaScript
- Verificar usabilidad real con tecnologías asistivas
- Evaluar comprensibilidad del contenido

Para evaluación completa, combinar con:
- Herramientas especializadas (axe, WAVE, Lighthouse)
- Testing manual con lectores de pantalla
- Pruebas de usuarios reales
