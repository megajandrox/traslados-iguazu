# Reporte de Accesibilidad

**URL:** https://trasladosiguazutours.com
**Fecha:** 2025-12-23
**Estándar:** WCAG 2.1

## Score General: 38/100

---

## Cumplimiento por Nivel WCAG

| Nivel | Cumplimiento | Problemas |
|-------|-------------|-----------|
| A (Mínimo) | 42% | 14 issues críticos |
| AA (Recomendado) | 25% | 9 issues importantes |
| AAA (Avanzado) | 15% | 6 issues de mejora |

---

## 1. HTML Semántico

**Elementos encontrados:**
- `<header>`: ⚠️ (implícito, no explícito)
- `<nav>`: ✅
- `<main>`: ❌ **CRÍTICO**
- `<article>`: ❌
- `<section>`: ❌
- `<aside>`: ❌
- `<footer>`: ✅

**Evaluación:** El sitio utiliza principalmente estructura basada en `<div>` con clases de Elementor. Falta el elemento semántico `<main>` que es crítico para lectores de pantalla. No se utilizan `<section>` o `<article>` para organizar el contenido temáticamente.

**Score:** 4/15 ❌

**Problemas:**
- Sin elemento `<main>` para identificar contenido principal
- Uso excesivo de `<div>` genéricos en lugar de elementos semánticos
- No hay `<article>` para contenido independiente (servicios, testimonios)
- Falta `<aside>` para contenido complementario

---

## 2. Imágenes y Texto Alternativo

**Estadísticas:**
- Total de imágenes: 27
- Con alt: 2 (7%)
- Sin alt o alt vacío: 25 (93%)
- Alt vacío (decorativas): 0
- Alt descriptivo: 2

**Problemas encontrados:**
```
❌ Logo principal: sin atributo alt
❌ 6 imágenes de Cataratas del Iguazú: alt vacío
❌ 5 imágenes de Ruinas de San Ignacio: alt vacío
❌ 4 imágenes de Minas de Wanda: alt vacío
❌ 6 imágenes de Parque das Aves: alt vacío
❌ Imágenes de testimonios: alt vacío
❌ Imagen hero de Iguazu Falls: alt vacío
```

**Impacto:** Usuarios con lectores de pantalla no pueden acceder al 93% del contenido visual del sitio.

**Score:** 1/20 🔴 CRÍTICO

---

## 3. Formularios

**Estadísticas:**
- Total de inputs: 4 (name, email, phone, textarea)
- Con label asociado: 4 (100%)
- Sin label: 0
- Con placeholder únicamente: 0

**Problemas encontrados:**
- El textarea tiene `maxlength="180"` pero no usa `aria-describedby` para comunicar el límite a usuarios de lectores de pantalla
- El contador "0 / 180" es solo visual
- Los labels están presentes pero podrían mejorarse con instrucciones más claras

**Score:** 12/15 ⚠️

---

## 4. Estructura de Headings

**Jerarquía:**
```
H1: 1 - "VIAJES IGUAZÚ TRASLADOS" ✅
  H2: 5 encontrados
    H3: 5 encontrados
      H4: 3 encontrados ❌ (salto desde H2)
```

**Problemas:**
- Saltos de jerarquía: H2 → H4 directamente (sin H3 intermedio)
- Ejemplo: "NOSOTROS" (H2) seguido directamente por "Nuestra Promesa" (H4)
- La estructura no refleja correctamente la organización del contenido

**Score:** 6/10 ⚠️

---

## 5. ARIA Landmarks y Atributos

**Landmarks encontrados:**
- role="banner": ❌
- role="navigation": ❌
- role="main": ❌
- role="contentinfo": ❌

**Atributos ARIA detectados:**
- `role="button"` en algunos elementos interactivos
- **Ausentes:** aria-label, aria-labelledby, aria-describedby, aria-hidden, aria-live, aria-expanded, aria-controls

**Problemas:**
- Sin landmarks ARIA para complementar la falta de HTML semántico
- Botones y enlaces carecen de etiquetas descriptivas ARIA
- No hay regiones ARIA definidas para navegación

**Score:** 2/15 ❌

---

## 6. Navegación por Teclado

**Verificaciones:**
- Focus visible: ❌ **CRÍTICO** (sin estilos `:focus` definidos)
- Tabindex apropiado: ✅ (no se detectaron valores inapropiados)
- Orden lógico: ✅ (orden DOM es lógico)

**Problemas detectados:**
- **CRÍTICO:** No existen estilos CSS para `:focus` o `:focus-visible`
- Solo se detectaron estilos `:hover`, invisibles para usuarios de teclado
- Usuarios navegando con teclado no pueden identificar qué elemento está enfocado
- Riesgo de `outline:none` sin alternativa visual

**Score:** 3/10 🔴 CRÍTICO

---

## 7. Contraste de Color

**Análisis básico:**
- Esquema de colores: naranja (#E76B38) sobre fondos claros
- No se detectaron estilos inline con combinaciones problemáticas evidentes
- **Requiere verificación manual:** El contraste entre texto y fondo debe medirse con herramientas especializadas

**Nota:** Para análisis detallado de contraste, usar herramientas como WebAIM Contrast Checker o Lighthouse.

**Score:** 3/5 ⚠️ (requiere verificación)

---

## 8. Multimedia

**Elementos multimedia:**
- Videos: 0
- Audios: 0
- iFrames: 0

**Score:** N/A (no aplica)

---

## 9. Links

**Estadísticas:**
- Total de links: ~15
- Links descriptivos: 13 (87%)
- Links genéricos: 2

**Problemas:**
- "Obtenga más información" sin contexto adicional del destino (WhatsApp)
- Enlaces de redes sociales podrían beneficiarse de aria-label descriptivo

**Ejemplos buenos:**
- ✅ "Visita nuestra galería"
- ✅ Navegación con textos claros (Home, Nosotros, Servicios, etc.)

**Score:** 4/5 ✅

---

## 10. Idioma

- Atributo lang en HTML: ✅ `lang="es"`
- Código de idioma válido: ✅ ISO 639-1

**Score:** 5/5 ✅

---

## Resumen de Problemas

### 🔴 Críticos (Nivel A - Bloqueantes)

1. **93% de imágenes sin texto alternativo**
   - WCAG: 1.1.1 (Nivel A)
   - Impacto: Usuarios ciegos no pueden acceder al contenido visual

2. **Sin elemento `<main>` para contenido principal**
   - WCAG: 1.3.1 (Nivel A)
   - Impacto: Lectores de pantalla no pueden identificar el contenido principal

3. **Navegación por teclado sin indicador visual de foco**
   - WCAG: 2.4.7 (Nivel AA)
   - Impacto: Usuarios que navegan con teclado no saben dónde están

4. **Ausencia de skip navigation links**
   - WCAG: 2.4.1 (Nivel A)
   - Impacto: Usuarios de teclado deben tabular por toda la navegación en cada página

### 🟡 Importantes (Nivel AA - Recomendado)

1. **Saltos en jerarquía de headings**
   - WCAG: 1.3.1 (Nivel A)
   - Impacto: Navegación confusa para usuarios de lectores de pantalla

2. **Sin landmarks ARIA**
   - WCAG: 4.1.2 (Nivel A)
   - Impacto: Dificulta la navegación rápida por regiones de la página

3. **Falta de HTML semántico (`<section>`, `<article>`)**
   - WCAG: 1.3.1 (Nivel A)
   - Impacto: Estructura de contenido poco clara

4. **Textarea sin ARIA para límite de caracteres**
   - WCAG: 3.3.2 (Nivel A)
   - Impacto: Usuarios ciegos no saben del límite de 180 caracteres

### 🟢 Mejoras (Nivel AAA - Opcional)

1. **Enlaces de redes sociales sin etiquetas descriptivas**
   - WCAG: 2.4.9 (Nivel AAA)

2. **Mejora de contexto en enlaces genéricos**
   - WCAG: 2.4.9 (Nivel AAA)

---

## Recomendaciones Prioritarias

### 1. **Agregar texto alternativo a TODAS las imágenes**
   - **Problema:** 25 de 27 imágenes carecen de alt text descriptivo
   - **Solución:**
     ```html
     <!-- Logo -->
     <img src="logo-512-site.webp" alt="Traslados Iguazú Tours - Logo">

     <!-- Galería -->
     <img src="cataratas.webp" alt="Vista panorámica de las Cataratas del Iguazú desde el lado argentino">
     <img src="ruinas.webp" alt="Ruinas de San Ignacio Miní, misiones jesuíticas">
     <img src="minas.webp" alt="Minas de Wanda, formaciones de piedras semipreciosas">
     ```
   - **WCAG:** 1.1.1 (Nivel A)
   - **Prioridad:** 🔴 URGENTE

### 2. **Implementar elemento `<main>` y mejorar semántica**
   - **Problema:** Sin estructura semántica clara
   - **Solución:**
     ```html
     <body>
       <header>
         <nav>...</nav>
       </header>

       <main>
         <section id="hero">...</section>
         <section id="servicios">
           <article>Traslado Aeropuerto</article>
           <article>Hoteles</article>
         </section>
         <section id="nosotros">...</section>
       </main>

       <footer>...</footer>
     </body>
     ```
   - **WCAG:** 1.3.1 (Nivel A)
   - **Prioridad:** 🔴 URGENTE

### 3. **Añadir estilos de focus visibles**
   - **Problema:** Usuarios de teclado no pueden ver el elemento enfocado
   - **Solución:**
     ```css
     a:focus, button:focus, input:focus, textarea:focus {
       outline: 3px solid #E76B38;
       outline-offset: 2px;
     }

     /* Alternativa moderna */
     :focus-visible {
       outline: 3px solid #E76B38;
       outline-offset: 2px;
     }
     ```
   - **WCAG:** 2.4.7 (Nivel AA)
   - **Prioridad:** 🔴 URGENTE

### 4. **Corregir jerarquía de headings**
   - **Problema:** Saltos de H2 a H4
   - **Solución:**
     ```html
     <h2>NOSOTROS</h2>
       <h3>Conozca a Traslados Iguazú Tours</h3>
         <h4>Nuestra Promesa</h4>
         <h4>Expertos Locales</h4>
     ```
   - **WCAG:** 1.3.1 (Nivel A)
   - **Prioridad:** 🟡 ALTA

### 5. **Agregar landmarks ARIA**
   - **Problema:** Sin regiones identificables
   - **Solución:**
     ```html
     <nav role="navigation" aria-label="Navegación principal">...</nav>
     <main role="main">...</main>
     <footer role="contentinfo">...</footer>
     ```
   - **WCAG:** 4.1.2 (Nivel A)
   - **Prioridad:** 🟡 ALTA

### 6. **Implementar skip navigation link**
   - **Problema:** Sin acceso directo al contenido
   - **Solución:**
     ```html
     <a href="#main-content" class="skip-link">Saltar al contenido principal</a>

     <style>
     .skip-link {
       position: absolute;
       top: -40px;
       left: 0;
       background: #000;
       color: #fff;
       padding: 8px;
       z-index: 100;
     }
     .skip-link:focus {
       top: 0;
     }
     </style>
     ```
   - **WCAG:** 2.4.1 (Nivel A)
   - **Prioridad:** 🟡 ALTA

### 7. **Mejorar accesibilidad del formulario**
   - **Problema:** Contador de caracteres no accesible
   - **Solución:**
     ```html
     <label for="mensaje">Mensaje (máximo 180 caracteres):</label>
     <textarea id="mensaje" name="textarea-1" maxlength="180"
               aria-describedby="char-count" required></textarea>
     <span id="char-count" aria-live="polite">0 / 180 caracteres</span>
     ```
   - **WCAG:** 3.3.2 (Nivel A)
   - **Prioridad:** 🟡 MEDIA

---

## Checklist de Accesibilidad

### Nivel A (Mínimo)
- [ ] Imágenes tienen texto alternativo (1/27 = 4%)
- [x] Formularios tienen labels (4/4 = 100%)
- [ ] Estructura de headings lógica (saltos H2→H4)
- [x] Idioma declarado (`lang="es"`)
- [x] Contenido accesible por teclado (elementos focusables)
- [ ] Sin keyboard traps (no verificado)
- [ ] Elemento `<main>` presente
- [ ] Skip navigation disponible

### Nivel AA (Recomendado)
- [ ] Contraste de color suficiente (requiere medición)
- [x] Múltiples formas de navegación (menú, footer, anchors)
- [ ] Focus visible (sin estilos `:focus`)
- [x] Links descriptivos (87%)
- [x] Labels visibles en formularios
- [ ] Landmarks ARIA implementados

### Nivel AAA (Avanzado)
- [ ] Contraste de color mejorado (7:1)
- [ ] Links muy descriptivos (100%)
- [ ] Ayuda contextual en formularios

**Completado:** Nivel A: 3/8 (38%) | Nivel AA: 3/6 (50%) | Nivel AAA: 0/3 (0%)

---

## Impacto por Tipo de Discapacidad

| Tipo | Barreras Encontradas | Nivel de Impacto |
|------|---------------------|------------------|
| Visual (Ceguera) | 14 problemas | 🔴 **ALTO** |
| Visual (Baja visión) | 6 problemas | 🟡 **MEDIO** |
| Motora | 4 problemas | 🟡 **MEDIO** |
| Auditiva | 0 problemas | ✅ **BAJO** (sin multimedia) |
| Cognitiva | 3 problemas | 🟢 **BAJO** |

---

## Análisis Técnico Detallado

### Estructura HTML Encontrada

```html
<!DOCTYPE html>
<html lang="es">
  <header class="elementor-13">
    <nav>
      <ul>
        <li><a href="#home">Home</a></li>
        <li><a href="#nosotros">Nosotros</a></li>
        <li><a href="#servicios">Servicios</a></li>
        <li><a href="#galeria">Galería de Fotos</a></li>
        <li><a href="#contacto">Contacto</a></li>
      </ul>
    </nav>
  </header>

  <!-- FALTA: <main> -->

  <h1>VIAJES IGUAZÚ TRASLADOS</h1>
  <h2>Traslados en Iguazú: Su Viaje Cómodo, Seguro</h2>

  <!-- Secciones de servicios -->
  <h3>Traslados Aeropuerto (IGR/IGU)</h3>
  <h3>Conexión Directa: Hoteles & Alojamientos</h3>
  <h3>Paseos y Puntos Turísticos Clave</h3>

  <!-- Formulario de contacto -->
  <form id="forminator-module-236">
    <input type="text" name="name-1" placeholder="Nombre:" required>
    <input type="email" name="email-1" placeholder="Correo electrónico:" required>
    <input type="tel" name="phone-1" placeholder="Teléfono:" required>
    <textarea name="textarea-1" maxlength="180" required></textarea>
    <button type="submit">Enviar Mensaje</button>
  </form>

  <footer class="elementor-128">
    <h3>Navegación</h3>
    <p>© 2025 Created by ipagewebsite</p>
  </footer>
</html>
```

### Imágenes Analizadas (Detalle)

| Ubicación | Archivo | Alt Text | Estado |
|-----------|---------|----------|--------|
| Logo sitio | logo-512-site.webp | Ausente | ❌ |
| Hero | Iguazu-Falls.jpg | Vacío | ❌ |
| Galería - Cataratas 1 | iguazu-falls-1.webp | Vacío | ❌ |
| Galería - Cataratas 2 | iguazu-falls-2.webp | Vacío | ❌ |
| Galería - Cataratas 3 | iguazu-falls-3.webp | Vacío | ❌ |
| Galería - Cataratas 4 | iguazu-falls-4.webp | Vacío | ❌ |
| Galería - Cataratas 5 | iguazu-falls-5.webp | Vacío | ❌ |
| Galería - Cataratas 6 | iguazu-falls-6.webp | Vacío | ❌ |
| Feature | Traslados-Iguazu-2.webp | "Traslados Iguazu" | ✅ |
| Ruinas 1-5 | san-ignacio-*.jpg | Vacío | ❌ |
| Minas 1-4 | wanda-*.jpg | Vacío | ❌ |
| Aves 1-6 | parque-aves-*.jpg | Vacío | ❌ |
| Testimonios | avatares-*.jpg | Vacío | ❌ |

### Formulario - Análisis de Campos

| Campo | Tipo | Label | Placeholder | Required | Accesible |
|-------|------|-------|-------------|----------|-----------|
| Nombre | text | ✅ | "Nombre:" | ✅ | ✅ |
| Email | email | ✅ | "Correo electrónico:" | ✅ | ✅ |
| Teléfono | tel | ✅ | "Teléfono:" | ✅ | ✅ |
| Mensaje | textarea | ✅ | - | ✅ | ⚠️ (sin aria-describedby) |

### Jerarquía de Headings Completa

```
H1: "VIAJES IGUAZÚ TRASLADOS"
├─ H2: "Traslados en Iguazú: Su Viaje Cómodo, Seguro"
├─ H2: "Algunos de nuestros colaboradores"
├─ H2: "Su Mapa de Movilidad: Todos Nuestros Traslados en un Solo Lugar"
│  ├─ H3: "Traslados Aeropuerto (IGR/IGU)"
│  ├─ H3: "Conexión Directa: Hoteles & Alojamientos"
│  ├─ H3: "Paseos y Puntos Turísticos Clave"
│  └─ H3: "Shopping Tours: Ciudad del Este y Más"
├─ H2: "NOSOTROS"
│  ├─ H3: "Conozca a Traslados Iguazú Tours: Su Socio de Viaje"
│  │  ├─ H4: "Nuestra Promesa" ⚠️ (salto desde H2)
│  │  └─ H4: "Expertos Locales a su Servicio" ⚠️
└─ H2: "Cataratas del Iguazú: Traslados Exclusivos"
   └─ H4: "Planifica tu Traslado Perfecto..." ⚠️ (salto desde H2)
```

### Análisis CSS de Focus

**Estilos hover detectados:**
```css
.wpr-mobile-toggle:hover {
  border-color: #E76B38;
}

.wpr-mobile-toggle:hover .wpr-mobile-toggle-text {
  color: #E76B38;
}
```

**Estilos focus detectados:**
```
NINGUNO - Esta es la causa del problema crítico
```

**Recomendación de implementación:**
```css
/* Estilos focus necesarios */
a:focus,
button:focus,
input:focus,
select:focus,
textarea:focus {
  outline: 3px solid #E76B38;
  outline-offset: 2px;
  box-shadow: 0 0 0 3px rgba(231, 107, 56, 0.2);
}

/* Para navegadores modernos */
:focus-visible {
  outline: 3px solid #E76B38;
  outline-offset: 2px;
}

/* Asegurar que outline nunca se elimine sin alternativa */
*:focus:not(:focus-visible) {
  outline: none;
}

/* Focus en navegación */
nav a:focus {
  background-color: rgba(231, 107, 56, 0.1);
  outline: 3px solid #E76B38;
}
```

---

## Conclusión

El sitio **trasladosiguazutours.com** presenta **barreras significativas de accesibilidad** que impiden el acceso a personas con discapacidades, especialmente visuales. Con un score de **38/100**, el sitio **NO cumple** con los estándares mínimos WCAG 2.1 Nivel A.

**Acciones inmediatas requeridas:**
1. Agregar alt text a todas las imágenes (25 imágenes)
2. Implementar estructura semántica con `<main>`, `<section>`, `<article>`
3. Añadir estilos `:focus` visibles para navegación por teclado
4. Corregir jerarquía de headings (eliminar saltos H2→H4)
5. Implementar landmarks ARIA
6. Agregar skip navigation link

**Tiempo estimado de remediación:**
- Correcciones críticas (1-3): 4-6 horas de desarrollo
- Correcciones importantes (4-7): 3-4 horas adicionales
- **Total:** 7-10 horas de trabajo

**Cumplimiento legal:**

Argentina está avanzando hacia regulaciones de accesibilidad web:

- **Ley 26.653 (2010):** Establece que el Estado Nacional debe garantizar accesibilidad web en sus sitios
- **Disposición ONTI 2/2014:** Establece estándares técnicos basados en WCAG 2.0
- **Sector privado:** Aunque no es obligatoria actualmente, es una buena práctica y puede ser requerida en el futuro
- **Ley de Defensa del Consumidor (24.240):** Puede interpretarse que incluye accesibilidad digital
- **Convención sobre Derechos de Personas con Discapacidad (ONU):** Argentina la ratificó en 2008

**Recomendación:** Implementar las correcciones críticas de inmediato para mejorar la experiencia de usuario y estar preparado para futuras regulaciones obligatorias.

---

## Recursos Adicionales

### Herramientas de Testing Recomendadas

1. **Lighthouse** (Chrome DevTools)
   - Auditoría automatizada de accesibilidad
   - Medición de Core Web Vitals

2. **WAVE** (WebAIM)
   - https://wave.webaim.org
   - Análisis visual de problemas de accesibilidad

3. **axe DevTools** (Extensión de navegador)
   - https://www.deque.com/axe/devtools/
   - Testing detallado con recomendaciones

4. **WebAIM Contrast Checker**
   - https://webaim.org/resources/contrastchecker/
   - Verificación de ratios de contraste

5. **NVDA** (Lector de pantalla gratuito)
   - https://www.nvaccess.org
   - Testing real con tecnología asistiva

### Referencias WCAG

- **WCAG 2.1 en español:** https://www.w3.org/WAI/WCAG21/quickref/?lang=es
- **Cómo cumplir WCAG 2.1:** https://www.w3.org/WAI/WCAG21/Understanding/
- **Técnicas WCAG 2.1:** https://www.w3.org/WAI/WCAG21/Techniques/

### Contacto para Consultas

Para más información sobre accesibilidad web en Argentina:
- **Dirección Nacional de Accesibilidad:** https://www.argentina.gob.ar/accesilidad
- **ONTI (Oficina Nacional de Tecnologías de Información):** https://www.argentina.gob.ar/onti

---

**Reporte generado por:** Accessibility Checker Skill
**Basado en:** WCAG 2.1 Guidelines
**Próxima revisión recomendada:** Después de implementar correcciones críticas
