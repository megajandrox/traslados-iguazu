# Bug Tracker - Accesibilidad
**Generado desde:** 01-reporte-accesibilidad-trasladosiguazutours.md
**Fecha:** 24 de diciembre de 2024
**URL:** https://trasladosiguazutours.com/
**Skill:** accessibility-checker

---

## Resumen Ejecutivo

| Métrica | Valor |
|---------|-------|
| Total de bugs | 29 |
| 🔴 Críticos | 14 |
| 🟡 Importantes | 9 |
| 🟢 Mejoras | 6 |
| Tiempo estimado total | 7-10 horas |
| Score actual | 38/100 |
| Score objetivo | 85/100 |

---

## 🔴 Bugs Críticos (Nivel A - WCAG)

### A-001: 93% de imágenes sin texto alternativo
**Categoría:** Contenido Multimedia
**Prioridad:** 🔴 Crítica
**Subcategoría:** Alt Text
**WCAG:** 1.1.1 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
25 de 27 imágenes carecen de atributo `alt` descriptivo, impidiendo que usuarios con lectores de pantalla accedan al contenido visual.

**Ubicaciones afectadas:**
- Logo principal: `logo-512-site.webp`
- Imagen hero: `Iguazu-Falls.jpg`
- Galería Cataratas: 6 imágenes sin alt
- Galería San Ignacio: 5 imágenes sin alt
- Galería Minas de Wanda: 4 imágenes sin alt
- Galería Parque das Aves: 6 imágenes sin alt
- Imágenes de testimonios: 4 imágenes sin alt

**Impacto:**
- Usuarios ciegos: BLOQUEANTE
- Usuarios con baja visión: ALTO
- SEO: Negativo

**Solución:**
Agregar atributo `alt` descriptivo a todas las imágenes:

```html
<!-- Logo -->
<img src="logo-512-site.webp" alt="Traslados Iguazú Tours - Servicio de traslados privados">

<!-- Hero -->
<img src="Iguazu-Falls.jpg" alt="Vista panorámica de las Cataratas del Iguazú con arcoíris">

<!-- Galería - Cataratas -->
<img src="iguazu-falls-1.webp" alt="Garganta del Diablo, Cataratas del Iguazú lado argentino">
<img src="iguazu-falls-2.webp" alt="Pasarelas sobre las Cataratas del Iguazú">

<!-- Galería - San Ignacio -->
<img src="san-ignacio-1.jpg" alt="Ruinas jesuíticas de San Ignacio Miní, fachada principal">
<img src="san-ignacio-2.jpg" alt="Muros de piedra de las Misiones Jesuíticas Guaraníes">

<!-- Galería - Minas de Wanda -->
<img src="wanda-1.jpg" alt="Formaciones de piedras semipreciosas en Minas de Wanda">
<img src="wanda-2.jpg" alt="Amatista y cuarzo en Minas de Wanda, Misiones">

<!-- Galería - Parque das Aves -->
<img src="parque-aves-1.jpg" alt="Tucanes en el Parque das Aves, Foz do Iguaçu">
<img src="parque-aves-2.jpg" alt="Mariposas en vivario del Parque das Aves">

<!-- Testimonios -->
<img src="testimonio-1.jpg" alt="Foto de perfil del cliente Juan Pérez">
```

**Tiempo estimado:** 2 horas
**Dificultad:** Baja
**Dependencias:** Ninguna

**Testing:**
- [ ] Verificar con lector de pantalla (NVDA/JAWS)
- [ ] Validar con axe DevTools
- [ ] Comprobar con Lighthouse
- [ ] Test manual navegación sin imágenes

---

### A-002: Sin elemento `<main>` para contenido principal
**Categoría:** Estructura HTML
**Prioridad:** 🔴 Crítica
**Subcategoría:** Semántica HTML5
**WCAG:** 1.3.1 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
El sitio carece del elemento semántico `<main>` que identifica el contenido principal de la página. Lectores de pantalla no pueden distinguir entre navegación, contenido y complementos.

**Ubicación afectada:**
- Todo el sitio (estructura general)

**Impacto:**
- Usuarios de lectores de pantalla: BLOQUEANTE
- Navegación rápida: IMPOSIBLE
- SEO: Negativo

**Solución:**
Reestructurar HTML con elementos semánticos:

```html
<body>
  <header role="banner">
    <nav role="navigation" aria-label="Navegación principal">
      <ul>
        <li><a href="#home">Home</a></li>
        <li><a href="#nosotros">Nosotros</a></li>
        <li><a href="#servicios">Servicios</a></li>
        <li><a href="#galeria">Galería de Fotos</a></li>
        <li><a href="#contacto">Contacto</a></li>
      </ul>
    </nav>
  </header>

  <main id="main-content" role="main">
    <section id="hero" aria-labelledby="hero-heading">
      <h1 id="hero-heading">VIAJES IGUAZÚ TRASLADOS</h1>
      <h2>Traslados en Iguazú: Su Viaje Cómodo, Seguro</h2>
    </section>

    <section id="servicios" aria-labelledby="servicios-heading">
      <h2 id="servicios-heading">Su Mapa de Movilidad: Todos Nuestros Traslados en un Solo Lugar</h2>

      <article class="servicio">
        <h3>Traslados Aeropuerto (IGR/IGU)</h3>
        <!-- contenido del servicio -->
      </article>

      <article class="servicio">
        <h3>Conexión Directa: Hoteles & Alojamientos</h3>
        <!-- contenido del servicio -->
      </article>
    </section>

    <section id="nosotros" aria-labelledby="nosotros-heading">
      <h2 id="nosotros-heading">NOSOTROS</h2>
      <!-- contenido -->
    </section>

    <section id="galeria" aria-labelledby="galeria-heading">
      <h2 id="galeria-heading">Galería de Destinos</h2>
      <!-- contenido -->
    </section>

    <section id="contacto" aria-labelledby="contacto-heading">
      <h2 id="contacto-heading">Contacto - Cotización</h2>
      <!-- formulario -->
    </section>
  </main>

  <footer role="contentinfo">
    <h3>Navegación</h3>
    <p>© 2025 Created by ipagewebsite</p>
  </footer>
</body>
```

**Tiempo estimado:** 3 horas
**Dificultad:** Media
**Dependencias:** Requiere modificar templates de Elementor

**Archivos a modificar:**
- Template principal de WordPress/Elementor
- CSS para mantener estilos actuales

**Testing:**
- [ ] Verificar con lector de pantalla navegación por landmarks
- [ ] Validar HTML5 con W3C Validator
- [ ] Test con axe DevTools
- [ ] Verificar jerarquía con HeadingsMap extension

---

### A-003: Navegación por teclado sin indicador visual de foco
**Categoría:** Navegación
**Prioridad:** 🔴 Crítica
**Subcategoría:** Estilos CSS
**WCAG:** 2.4.7 (Nivel AA)
**Skill:** accessibility-checker

**Descripción:**
No existen estilos CSS para `:focus` o `:focus-visible`. Usuarios que navegan con teclado no pueden identificar qué elemento está enfocado.

**Ubicación afectada:**
- Todos los elementos interactivos (links, botones, inputs)
- Navegación principal
- Formulario de contacto

**Impacto:**
- Usuarios con discapacidad motora: BLOQUEANTE
- Usuarios de teclado: CRÍTICO
- Usuarios con baja visión: ALTO

**Solución:**
Agregar estilos de focus al CSS global:

```css
/* ===================================
   ESTILOS DE FOCUS - ACCESIBILIDAD
   =================================== */

/* Focus para todos los elementos interactivos */
a:focus,
button:focus,
input:focus,
select:focus,
textarea:focus,
[tabindex]:focus {
  outline: 3px solid #E76B38;
  outline-offset: 2px;
  box-shadow: 0 0 0 3px rgba(231, 107, 56, 0.2);
}

/* Focus visible (navegadores modernos) */
:focus-visible {
  outline: 3px solid #E76B38;
  outline-offset: 2px;
  box-shadow: 0 0 0 3px rgba(231, 107, 56, 0.2);
}

/* Remover outline solo cuando focus-visible no aplica */
*:focus:not(:focus-visible) {
  outline: none;
}

/* Focus específico para navegación */
nav a:focus,
nav button:focus {
  background-color: rgba(231, 107, 56, 0.1);
  outline: 3px solid #E76B38;
  outline-offset: -2px;
}

/* Focus para botones primarios */
button.primary:focus,
.elementor-button:focus {
  outline: 3px solid #E76B38;
  outline-offset: 2px;
  box-shadow: 0 0 0 5px rgba(231, 107, 56, 0.3);
}

/* Focus para inputs del formulario */
input:focus,
textarea:focus,
select:focus {
  outline: 2px solid #E76B38;
  outline-offset: 0;
  border-color: #E76B38;
  box-shadow: 0 0 0 3px rgba(231, 107, 56, 0.15);
}

/* Focus para links en texto */
p a:focus,
li a:focus {
  outline: 2px dashed #E76B38;
  outline-offset: 2px;
  background-color: rgba(231, 107, 56, 0.05);
}

/* Asegurar que nunca se elimine outline sin reemplazo */
*:focus {
  /* Este comentario previene outline:none sin alternativa */
}

/* Focus para mobile toggle */
.wpr-mobile-toggle:focus {
  outline: 3px solid #E76B38;
  outline-offset: 2px;
  border-color: #E76B38;
}

.wpr-mobile-toggle:focus .wpr-mobile-toggle-text {
  color: #E76B38;
}

/* Skip to main content link */
.skip-link:focus {
  top: 0;
  z-index: 999999;
}
```

**Tiempo estimado:** 1 hora
**Dificultad:** Baja
**Dependencias:** Acceso a CSS global o Elementor Custom CSS

**Archivos a modificar:**
- `style.css` o Custom CSS de Elementor
- Posiblemente `elementor-custom.css`

**Testing:**
- [ ] Navegar con Tab todo el sitio
- [ ] Verificar visibilidad de focus en todos los elementos
- [ ] Test con Lighthouse (Focus indicator score)
- [ ] Validar contraste del outline (mínimo 3:1)
- [ ] Test en diferentes navegadores (Chrome, Firefox, Safari)

---

### A-004: Sin skip navigation link
**Categoría:** Navegación
**Prioridad:** 🔴 Crítica
**Subcategoría:** Atajos de teclado
**WCAG:** 2.4.1 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
Usuarios de teclado deben tabular a través de toda la navegación en cada página para llegar al contenido principal.

**Ubicación afectada:**
- Inicio del `<body>` (antes del header)

**Impacto:**
- Usuarios de teclado: ALTO
- Usuarios de lectores de pantalla: ALTO
- Eficiencia de navegación: MUY BAJA

**Solución:**
Agregar link "Saltar al contenido principal" al inicio del HTML:

```html
<!-- Agregar inmediatamente después de <body> -->
<a href="#main-content" class="skip-link">Saltar al contenido principal</a>

<header>
  <!-- navegación existente -->
</header>

<main id="main-content" tabindex="-1">
  <!-- contenido principal -->
</main>
```

**CSS para skip link:**

```css
/* Skip to main content link */
.skip-link {
  position: absolute;
  top: -40px;
  left: 0;
  background: #000;
  color: #fff;
  padding: 8px 16px;
  text-decoration: none;
  font-weight: bold;
  z-index: 100;
  border-radius: 0 0 4px 0;
  transition: top 0.2s ease;
}

.skip-link:focus {
  top: 0;
  outline: 3px solid #E76B38;
  outline-offset: 2px;
}

/* Asegurar que sea el primer elemento en tab order */
.skip-link {
  order: -1;
}
```

**JavaScript opcional (mejorar comportamiento):**

```javascript
// Mejorar focus en main al usar skip link
document.querySelector('.skip-link').addEventListener('click', function(e) {
  e.preventDefault();
  const main = document.querySelector('#main-content');
  main.setAttribute('tabindex', '-1');
  main.focus();
  window.location.hash = 'main-content';
});
```

**Tiempo estimado:** 30 minutos
**Dificultad:** Baja
**Dependencias:** Requiere A-002 (elemento main) implementado

**Archivos a modificar:**
- Template header de WordPress/Elementor
- CSS global

**Testing:**
- [ ] Presionar Tab al cargar página
- [ ] Verificar que skip link aparece con focus
- [ ] Confirmar que al hacer click salta a main
- [ ] Test con lector de pantalla
- [ ] Validar con axe DevTools

---

### A-005: Logo sin texto alternativo
**Categoría:** Contenido Multimedia
**Prioridad:** 🔴 Crítica
**Subcategoría:** Imágenes funcionales
**WCAG:** 1.1.1 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
El logo principal del sitio (`logo-512-site.webp`) carece de atributo `alt`, impidiendo que usuarios con lectores de pantalla identifiquen la marca.

**Ubicación afectada:**
- Header (navegación principal)
- Posiblemente footer

**Impacto:**
- Usuarios ciegos: BLOQUEANTE para identificar sitio
- SEO: Negativo
- Branding: Invisible para lectores de pantalla

**Solución:**

```html
<!-- Logo como link al home -->
<a href="/" aria-label="Traslados Iguazú Tours - Ir al inicio">
  <img src="logo-512-site.webp"
       alt="Traslados Iguazú Tours"
       width="512"
       height="512">
</a>

<!-- Alternativamente, si el logo está dentro del link -->
<a href="/">
  <img src="logo-512-site.webp"
       alt="Traslados Iguazú Tours - Inicio"
       width="512"
       height="512">
</a>
```

**Buenas prácticas:**
- Logo como link: `alt` describe la marca
- Logo NO como link: `alt` describe la marca + "logo"
- Si hay texto junto al logo, puede ser `alt=""`

**Tiempo estimado:** 5 minutos
**Dificultad:** Muy baja
**Dependencias:** Ninguna

**Archivos a modificar:**
- Template header de Elementor
- Posiblemente footer template

**Testing:**
- [ ] Verificar con lector de pantalla (NVDA)
- [ ] Confirmar lectura correcta del alt
- [ ] Validar que es el primer elemento anunciado
- [ ] Test con Lighthouse

---

### A-006: Imágenes hero sin alt text
**Categoría:** Contenido Multimedia
**Prioridad:** 🔴 Crítica
**Subcategoría:** Imágenes decorativas vs informativas
**WCAG:** 1.1.1 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
La imagen principal hero (`Iguazu-Falls.jpg`) no tiene texto alternativo descriptivo.

**Ubicación afectada:**
- Sección hero/banner principal

**Impacto:**
- Primera impresión: PERDIDA para usuarios ciegos
- Contexto visual: NO ACCESIBLE
- SEO: Imagen no indexada correctamente

**Solución:**

```html
<img src="Iguazu-Falls.jpg"
     alt="Vista panorámica de las Cataratas del Iguazú con arcoíris, lado argentino"
     loading="lazy"
     width="1920"
     height="1080">
```

**Consideraciones:**
- Describir qué se ve, no solo "cataratas"
- Incluir elementos distintivos (arcoíris, ángulo, etc.)
- Mantener alt conciso (< 150 caracteres)

**Tiempo estimado:** 5 minutos
**Dificultad:** Muy baja
**Dependencias:** Ninguna

**Testing:**
- [ ] Lector de pantalla lee descripción clara
- [ ] Alt text es informativo y conciso
- [ ] No es redundante con texto circundante

---

### A-007: Galería de Cataratas sin alt text (6 imágenes)
**Categoría:** Contenido Multimedia
**Prioridad:** 🔴 Crítica
**Subcategoría:** Galerías de imágenes
**WCAG:** 1.1.1 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
6 imágenes de la galería de Cataratas del Iguazú no tienen texto alternativo.

**Ubicación afectada:**
- Sección "Galería de Destinos" → Tab "Cataratas del Iguazú"

**Archivos afectados:**
- `iguazu-falls-awe-inspiring-cbulatdxz3z4e86a.webp`
- `cataratas-iguazu.jpg`
- `catamaran-iguazu.jpg`
- `iguazu-falls-7th-wonder-of-the-world-i5d9sff20puu21mu.webp`
- `iguazu-falls-rainbow-ni6okss4v8kh9f12-1.webp`
- `iguazu-tiered-falls-a7ik7sfri4ms5ig8.webp`

**Impacto:**
- Contenido de galería: INACCESIBLE
- Experiencia de usuario: INCOMPLETA

**Solución:**

```html
<!-- Imagen 1 -->
<img src="iguazu-falls-awe-inspiring-cbulatdxz3z4e86a.webp"
     alt="Vista impresionante de la Garganta del Diablo desde pasarelas, Cataratas del Iguazú">

<!-- Imagen 2 -->
<img src="cataratas-iguazu.jpg"
     alt="Salto San Martín de las Cataratas del Iguazú con vegetación selvática">

<!-- Imagen 3 -->
<img src="catamaran-iguazu.jpg"
     alt="Paseo en catamarán acercándose a los saltos de las Cataratas">

<!-- Imagen 4 -->
<img src="iguazu-falls-7th-wonder-of-the-world-i5d9sff20puu21mu.webp"
     alt="Panorámica aérea de las Cataratas del Iguazú, una de las 7 maravillas naturales del mundo">

<!-- Imagen 5 -->
<img src="iguazu-falls-rainbow-ni6okss4v8kh9f12-1.webp"
     alt="Arcoíris doble sobre las Cataratas del Iguazú al atardecer">

<!-- Imagen 6 -->
<img src="iguazu-tiered-falls-a7ik7sfri4ms5ig8.webp"
     alt="Caída de agua en múltiples niveles rodeada de selva subtropical">
```

**Tiempo estimado:** 30 minutos
**Dificultad:** Baja
**Dependencias:** Ninguna

**Testing:**
- [ ] Navegar galería con lector de pantalla
- [ ] Verificar que cada imagen tiene alt único
- [ ] Confirmar que alt es descriptivo, no genérico

---

### A-008: Galería San Ignacio sin alt text (5 imágenes)
**Categoría:** Contenido Multimedia
**Prioridad:** 🔴 Crítica
**Subcategoría:** Galerías de imágenes
**WCAG:** 1.1.1 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
5 imágenes de las Ruinas de San Ignacio no tienen texto alternativo.

**Ubicación afectada:**
- Sección "Galería de Destinos" → Tab "San Ignacio"

**Solución:**

```html
<img src="7b-1.jpg"
     alt="Fachada principal de las Ruinas Jesuíticas de San Ignacio Miní">

<img src="Iguazu-san-ignacio-ruinas-1.webp"
     alt="Muros de piedra arenisca roja de las Misiones Jesuíticas Guaraníes">

<img src="ruinas-San-ignacio-1.jpg"
     alt="Arcos coloniales de la iglesia de San Ignacio Miní, siglo XVII">

<img src="san-ignacio-2.jpg"
     alt="Vista interior de las ruinas con columnas y cielo abierto">

<img src="San_Ignacio_Mini-2.jpg"
     alt="Conjunto arquitectónico de las Ruinas de San Ignacio Miní, Patrimonio de la Humanidad UNESCO">
```

**Tiempo estimado:** 20 minutos
**Dificultad:** Baja

---

### A-009: Galería Minas de Wanda sin alt text (4 imágenes)
**Categoría:** Contenido Multimedia
**Prioridad:** 🔴 Crítica
**Subcategoría:** Galerías de imágenes
**WCAG:** 1.1.1 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
4 imágenes de las Minas de Wanda no tienen texto alternativo.

**Solución:**

```html
<img src="IMG-20240403-WA0033.jpg"
     alt="Formaciones de amatista y cuarzo en las Minas de Wanda">

<img src="Minas_de_Wanda_Argentina.webp"
     alt="Interior de las Minas de Wanda con piedras semipreciosas en las paredes">

<img src="minas-de-wanda-argentina-7.jpg"
     alt="Exhibición de ágatas y amatistas extraídas de las minas">

<img src="Minas-Wanda.jpg"
     alt="Entrada a las galerías subterráneas de las Minas de Wanda, Misiones">
```

**Tiempo estimado:** 15 minutos
**Dificultad:** Baja

---

### A-010: Galería Parque das Aves sin alt text (6 imágenes)
**Categoría:** Contenido Multimedia
**Prioridad:** 🔴 Crítica
**Subcategoría:** Galerías de imágenes
**WCAG:** 1.1.1 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
6 imágenes del Parque das Aves / La Aripuca no tienen texto alternativo.

**Solución:**

```html
<img src="71157-Bird-Park-1.webp"
     alt="Tucanes de pico colorido en el Parque das Aves, Foz do Iguaçu">

<img src="la-aripuca-1.jpg"
     alt="Estructura de troncos gigantes de La Aripuca, Puerto Iguazú">

<img src="Parque-das-aves-1.jpg"
     alt="Mariposas en vivario tropical del Parque das Aves">

<img src="parque-das-aves-foz-do-iguazu-1.jpg"
     alt="Guacamayos en vuelo libre dentro del Parque das Aves">

<img src="parque-de-las-aves-1.jpg"
     alt="Visitantes observando aves exóticas en jaula inmersiva">

<img src="la-aripuca-iguazu-falls-5.jpg"
     alt="Artesanías y exhibición cultural en La Aripuca">
```

**Tiempo estimado:** 25 minutos
**Dificultad:** Baja

---

### A-011: Imágenes de testimonios sin alt text (4 imágenes)
**Categoría:** Contenido Multimedia
**Prioridad:** 🟡 Importante
**Subcategoría:** Avatares/Perfiles
**WCAG:** 1.1.1 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
4 imágenes de avatares en la sección de testimonios no tienen texto alternativo.

**Nota:** Estas son imágenes generadas por Gemini AI (avatares genéricos)

**Solución:**

```html
<!-- Si son decorativas -->
<img src="Gemini_Generated_Image_1.png" alt="" role="presentation">

<!-- Si identifican al testimonio -->
<img src="Gemini_Generated_Image_1.png"
     alt="Foto de perfil de María González, cliente de Traslados Iguazú">

<img src="Gemini_Generated_Image_2.png"
     alt="Foto de perfil de Juan Pérez, cliente de Traslados Iguazú">

<img src="Gemini_Generated_Image_3.png"
     alt="Foto de perfil de Ana Rodríguez, cliente de Traslados Iguazú">

<img src="Gemini_Generated_Image_4.png"
     alt="Foto de perfil de Carlos López, cliente de Traslados Iguazú">
```

**Consideración:**
- Si las imágenes son puramente decorativas y el nombre está en texto: usar `alt=""`
- Si las imágenes ayudan a identificar la persona: usar alt descriptivo

**Tiempo estimado:** 10 minutos
**Dificultad:** Muy baja

---

### A-012: Imagen de colaboradores sin alt text
**Categoría:** Contenido Multimedia
**Prioridad:** 🟡 Importante
**Subcategoría:** Logos de empresas
**WCAG:** 1.1.1 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
Imágenes en la sección "Algunos de nuestros colaboradores" sin alt text.

**Archivos afectados:**
- `adventure.jpg`
- `hotel2.jpg`
- `Travel1.jpg`

**Solución:**

```html
<img src="adventure.jpg"
     alt="Logo de Adventure Tour Operator, colaborador">

<img src="hotel2.jpg"
     alt="Logo de Hotel Partner, alojamiento colaborador">

<img src="Travel1.jpg"
     alt="Logo de Travel Agency, agencia de viajes colaboradora">
```

**Tiempo estimado:** 10 minutos
**Dificultad:** Muy baja

---

### A-013: Imagen destacada sin alt text
**Categoría:** Contenido Multimedia
**Prioridad:** 🔴 Crítica
**Subcategoría:** Imágenes de contenido
**WCAG:** 1.1.1 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
Imagen destacada `Traslados-Iguazu-2-655x1024.webp` tiene alt genérico.

**Estado actual:**
```html
<img src="Traslados-Iguazu-2-655x1024.webp" alt="Traslados Iguazu">
```

**Solución mejorada:**

```html
<img src="Traslados-Iguazu-2-655x1024.webp"
     alt="Vehículo moderno de Traslados Iguazú Tours frente a las Cataratas del Iguazú"
     width="655"
     height="1024">
```

**Tiempo estimado:** 5 minutos
**Dificultad:** Muy baja

---

### A-014: Imagen de ubicación/mapa sin alt
**Categoría:** Contenido Multimedia
**Prioridad:** 🟡 Importante
**Subcategoría:** Mapas e infografías
**WCAG:** 1.1.1 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
Si hay una imagen de mapa en la sección "Nuestra ubicación", debe tener alt descriptivo.

**Solución:**

```html
<!-- Si es mapa estático -->
<img src="mapa-ubicacion.jpg"
     alt="Mapa mostrando ubicación de Traslados Iguazú Tours en Puerto Iguazú, Misiones, Argentina">

<!-- Si es iframe de Google Maps -->
<iframe src="..."
        title="Ubicación de Traslados Iguazú Tours en Google Maps"
        aria-label="Mapa interactivo mostrando la ubicación de nuestra oficina">
</iframe>
```

**Tiempo estimado:** 5 minutos
**Dificultad:** Muy baja

---

## 🟡 Bugs Importantes (Nivel AA - WCAG)

### A-015: Saltos en jerarquía de headings (H2 → H4)
**Categoría:** Estructura HTML
**Prioridad:** 🟡 Importante
**Subcategoría:** Headings
**WCAG:** 1.3.1 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
Existen saltos de H2 directamente a H4, omitiendo H3. Esto confunde la navegación con lectores de pantalla.

**Ubicaciones afectadas:**

1. **Sección NOSOTROS:**
   ```
   H2: "NOSOTROS"
   └─ H4: "Nuestra Promesa" ❌ (debería ser H3)
   └─ H4: "Expertos Locales" ❌ (debería ser H3)
   ```

2. **Sección Cataratas:**
   ```
   H2: "Cataratas del Iguazú..."
   └─ H4: "Planifica tu Traslado..." ❌ (debería ser H3)
   ```

**Impacto:**
- Navegación por headings: CONFUSA
- Estructura de contenido: POCO CLARA
- SEO: Ligeramente negativo

**Solución:**

```html
<!-- ANTES (incorrecto) -->
<h2>NOSOTROS</h2>
<h3>Conozca a Traslados Iguazú Tours</h3>
  <h4>Nuestra Promesa</h4>
  <h4>Expertos Locales</h4>

<!-- DESPUÉS (correcto) -->
<h2>NOSOTROS</h2>
  <h3>Conozca a Traslados Iguazú Tours: Su Socio de Viaje en la Triple Frontera</h3>
    <h4>Nuestra Promesa</h4>
    <h4>Expertos Locales a su Servicio</h4>

<!-- Alternativa: Si no hay H3 necesario, cambiar H4 a H3 -->
<h2>NOSOTROS</h2>
  <h3>Nuestra Promesa</h3>
  <h3>Expertos Locales a su Servicio</h3>
```

**Jerarquía recomendada completa:**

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
│  ├─ H3: "Conozca a Traslados Iguazú Tours"
│  │  ├─ H4: "Nuestra Promesa"
│  │  ├─ H4: "Expertos Locales"
│  │  └─ H4: "Planifica tu Traslado Perfecto"
│  └─ H3: "¿Por Qué Elegirnos? Su Tranquilidad es Nuestra Ruta"
├─ H2: "Cataratas del Iguazú: Traslados Exclusivos"
├─ H2: "Galería de Destinos"
├─ H2: "Lo Que Dicen Nuestros Clientes"
├─ H2: "Contacto - Cotización"
└─ H2: "Nuestra ubicación"
```

**Tiempo estimado:** 1 hora
**Dificultad:** Baja-Media
**Dependencias:** Requiere editar templates de Elementor

**Testing:**
- [ ] Usar HeadingsMap extension para visualizar jerarquía
- [ ] Navegar con lector de pantalla por headings (H tecla en NVDA)
- [ ] Validar con axe DevTools
- [ ] Verificar con Lighthouse

---

### A-016: Sin ARIA landmarks
**Categoría:** Estructura HTML
**Prioridad:** 🟡 Importante
**Subcategoría:** ARIA Roles
**WCAG:** 4.1.2 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
No hay atributos ARIA `role` para complementar la semántica HTML y facilitar la navegación.

**Landmarks ausentes:**
- `role="banner"` en header
- `role="navigation"` en nav
- `role="main"` en main
- `role="contentinfo"` en footer
- `role="complementary"` en aside (si aplica)
- `role="search"` en buscador (si aplica)

**Impacto:**
- Navegación por landmarks: IMPOSIBLE
- Acceso rápido a regiones: NO DISPONIBLE

**Solución:**

```html
<body>
  <!-- Header -->
  <header role="banner">
    <nav role="navigation" aria-label="Navegación principal">
      <ul>
        <li><a href="#home">Home</a></li>
        <li><a href="#nosotros">Nosotros</a></li>
        <li><a href="#servicios">Servicios</a></li>
        <li><a href="#galeria">Galería</a></li>
        <li><a href="#contacto">Contacto</a></li>
      </ul>
    </nav>
  </header>

  <!-- Contenido principal -->
  <main role="main" id="main-content">
    <section id="hero" aria-labelledby="hero-heading">
      <h1 id="hero-heading">VIAJES IGUAZÚ TRASLADOS</h1>
    </section>

    <section id="servicios" aria-labelledby="servicios-heading">
      <h2 id="servicios-heading">Nuestros Servicios</h2>
      <!-- contenido -->
    </section>

    <!-- Si hay sidebar -->
    <aside role="complementary" aria-label="Información adicional">
      <!-- contenido complementario -->
    </aside>

    <!-- Si hay buscador -->
    <form role="search" aria-label="Buscar en el sitio">
      <label for="search">Buscar:</label>
      <input type="search" id="search" name="q">
      <button type="submit">Buscar</button>
    </form>
  </main>

  <!-- Footer -->
  <footer role="contentinfo">
    <nav role="navigation" aria-label="Navegación secundaria">
      <!-- links del footer -->
    </nav>
    <p>© 2025 Traslados Iguazú Tours</p>
  </footer>
</body>
```

**Nota sobre redundancia:**
En HTML5, elementos como `<header>`, `<nav>`, `<main>`, `<footer>` tienen roles implícitos, pero agregar `role` explícito mejora compatibilidad con navegadores/lectores antiguos.

**Tiempo estimado:** 30 minutos
**Dificultad:** Baja
**Dependencias:** Requiere A-002 implementado

**Testing:**
- [ ] Navegar por landmarks con lector de pantalla (D tecla en NVDA)
- [ ] Verificar que todos los landmarks son accesibles
- [ ] Confirmar etiquetas aria-label únicas
- [ ] Validar con axe DevTools

---

### A-017: Textarea sin ARIA para límite de caracteres
**Categoría:** Formularios
**Prioridad:** 🟡 Importante
**Subcategoría:** ARIA describedby
**WCAG:** 3.3.2 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
El textarea tiene `maxlength="180"` pero el contador visual "0 / 180" no está asociado mediante ARIA, por lo que usuarios de lectores de pantalla no conocen el límite.

**Ubicación:**
- Formulario de contacto, campo "Mensaje"

**Estado actual:**
```html
<textarea name="textarea-1" maxlength="180" required></textarea>
<span class="forminator-counter">0 / 180</span>
```

**Impacto:**
- Usuarios ciegos: NO CONOCEN el límite
- Errores de validación: INESPERADOS

**Solución:**

```html
<label for="mensaje">
  Mensaje
  <span class="required" aria-label="obligatorio">*</span>
</label>

<textarea
  id="mensaje"
  name="textarea-1"
  maxlength="180"
  required
  aria-describedby="mensaje-hint mensaje-count"
  aria-required="true">
</textarea>

<p id="mensaje-hint" class="form-hint">
  Por favor, describa brevemente su consulta o solicitud de cotización.
</p>

<p id="mensaje-count" aria-live="polite" aria-atomic="true" class="char-counter">
  <span id="current-count">0</span> / 180 caracteres
</p>
```

**JavaScript para actualizar contador:**

```javascript
const textarea = document.getElementById('mensaje');
const currentCount = document.getElementById('current-count');

textarea.addEventListener('input', function() {
  const count = this.value.length;
  currentCount.textContent = count;

  // Opcional: avisar cuando se acerca al límite
  if (count > 160) {
    currentCount.parentElement.setAttribute('role', 'alert');
  } else {
    currentCount.parentElement.removeAttribute('role');
  }
});
```

**CSS para el contador:**

```css
.char-counter {
  font-size: 0.875rem;
  color: #666;
  margin-top: 0.25rem;
}

.char-counter[role="alert"] {
  color: #E76B38;
  font-weight: bold;
}
```

**Tiempo estimado:** 30 minutos
**Dificultad:** Baja
**Dependencias:** Acceso a template de Forminator

**Testing:**
- [ ] Lector de pantalla lee el límite al enfocar textarea
- [ ] Contador se anuncia al cambiar (aria-live)
- [ ] Alerta se dispara cerca del límite
- [ ] Validar con axe DevTools

---

### A-018: Enlaces "Obtenga más información" sin contexto
**Categoría:** Navegación
**Prioridad:** 🟡 Importante
**Subcategoría:** Anchor text
**WCAG:** 2.4.4 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
El enlace "Obtenga más información" no tiene contexto sobre a dónde lleva (probablemente WhatsApp).

**Estado actual:**
```html
<a href="https://wa.link/5w3rig">Obtenga más información</a>
```

**Impacto:**
- Usuarios de lectores de pantalla: CONTEXTO INSUFICIENTE
- Lista de links: AMBIGUO

**Solución:**

**Opción 1: Mejorar el texto del link**
```html
<a href="https://wa.link/5w3rig">
  Consultar por WhatsApp
</a>
```

**Opción 2: Agregar aria-label**
```html
<a href="https://wa.link/5w3rig"
   aria-label="Consultar disponibilidad y tarifas por WhatsApp">
  Obtenga más información
</a>
```

**Opción 3: Contexto oculto visualmente**
```html
<a href="https://wa.link/5w3rig">
  Obtenga más información
  <span class="sr-only">sobre traslados por WhatsApp</span>
</a>

<style>
.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0,0,0,0);
  white-space: nowrap;
  border: 0;
}
</style>
```

**Recomendación:** Usar Opción 1 (más simple y claro para todos)

**Tiempo estimado:** 10 minutos
**Dificultad:** Muy baja

**Testing:**
- [ ] Navegar lista de links con lector de pantalla
- [ ] Verificar que el destino es claro
- [ ] Confirmar que no hay ambigüedad

---

### A-019: Enlaces de redes sociales sin etiquetas descriptivas
**Categoría:** Navegación
**Prioridad:** 🟡 Importante
**Subcategoría:** Iconos sin texto
**WCAG:** 2.4.4 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
Si hay iconos de redes sociales (Facebook, Instagram, WhatsApp) sin texto visible, necesitan aria-label.

**Estado probable:**
```html
<a href="https://facebook.com/...">
  <i class="fab fa-facebook"></i>
</a>
```

**Impacto:**
- Usuarios de lectores de pantalla: LINK SIN PROPÓSITO
- Iconos fuera de contexto: CONFUSOS

**Solución:**

```html
<!-- Facebook -->
<a href="https://facebook.com/trasladosiguazutours"
   aria-label="Visitar nuestra página de Facebook">
  <i class="fab fa-facebook" aria-hidden="true"></i>
</a>

<!-- Instagram -->
<a href="https://instagram.com/trasladosiguazutours"
   aria-label="Seguirnos en Instagram">
  <i class="fab fa-instagram" aria-hidden="true"></i>
</a>

<!-- WhatsApp -->
<a href="https://wa.link/5w3rig"
   aria-label="Contactar por WhatsApp al +54 3757-32 9660">
  <i class="fab fa-whatsapp" aria-hidden="true"></i>
</a>

<!-- Email -->
<a href="mailto:info@trasladosiguazutours.com"
   aria-label="Enviar email a info@trasladosiguazutours.com">
  <i class="fas fa-envelope" aria-hidden="true"></i>
</a>
```

**Importante:**
- Agregar `aria-hidden="true"` al icono para que no se lea
- El `aria-label` en el link es lo que se anunciará

**Tiempo estimado:** 15 minutos
**Dificultad:** Muy baja

**Testing:**
- [ ] Lector de pantalla lee el destino correcto
- [ ] Iconos no se leen como caracteres raros
- [ ] Navegación clara por lista de links

---

### A-020: Botón de menú móvil sin label
**Categoría:** Navegación
**Prioridad:** 🟡 Importante
**Subcategoría:** Controles interactivos
**WCAG:** 4.1.2 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
El botón hamburger del menú móvil probablemente carece de etiqueta descriptiva accesible.

**Estado probable:**
```html
<button class="wpr-mobile-toggle">
  <span class="wpr-mobile-toggle-icon"></span>
</button>
```

**Impacto:**
- Usuarios móviles con lectores de pantalla: BOTÓN SIN PROPÓSITO

**Solución:**

```html
<button class="wpr-mobile-toggle"
        aria-label="Abrir menú de navegación"
        aria-expanded="false"
        aria-controls="mobile-menu">
  <span class="wpr-mobile-toggle-icon" aria-hidden="true"></span>
  <span class="wpr-mobile-toggle-text sr-only">Menú</span>
</button>

<!-- El menú -->
<nav id="mobile-menu" aria-label="Navegación móvil" hidden>
  <!-- contenido del menú -->
</nav>
```

**JavaScript para manejar estado:**

```javascript
const menuToggle = document.querySelector('.wpr-mobile-toggle');
const mobileMenu = document.getElementById('mobile-menu');

menuToggle.addEventListener('click', function() {
  const isExpanded = this.getAttribute('aria-expanded') === 'true';

  this.setAttribute('aria-expanded', !isExpanded);
  this.setAttribute('aria-label', isExpanded ? 'Abrir menú de navegación' : 'Cerrar menú de navegación');

  mobileMenu.hidden = isExpanded;
});
```

**Tiempo estimado:** 30 minutos
**Dificultad:** Media
**Dependencias:** Requiere modificar JavaScript de Elementor/WPR

**Testing:**
- [ ] Lector de pantalla anuncia "Abrir menú"
- [ ] Estado aria-expanded cambia al hacer click
- [ ] Focus se mueve al menú al abrir
- [ ] Test en móvil con TalkBack (Android) o VoiceOver (iOS)

---

### A-021: Formulario sin mensajes de error accesibles
**Categoría:** Formularios
**Prioridad:** 🟡 Importante
**Subcategoría:** Validación y feedback
**WCAG:** 3.3.1, 3.3.3 (Nivel A, AA)
**Skill:** accessibility-checker

**Descripción:**
Cuando el formulario tiene errores de validación, los mensajes probablemente no están asociados correctamente con los campos mediante ARIA.

**Estado probable:**
```html
<input type="email" name="email-1" required>
<span class="error">Email inválido</span>
```

**Impacto:**
- Usuarios de lectores de pantalla: NO SABEN QUÉ CORREGIR

**Solución:**

```html
<div class="form-group">
  <label for="email">
    Correo electrónico
    <span class="required" aria-label="obligatorio">*</span>
  </label>

  <input
    type="email"
    id="email"
    name="email-1"
    required
    aria-required="true"
    aria-invalid="false"
    aria-describedby="email-error">

  <span id="email-error" class="error" role="alert" aria-live="polite" hidden>
    Por favor, ingrese un email válido (ej: nombre@ejemplo.com)
  </span>
</div>
```

**JavaScript para validación:**

```javascript
const emailInput = document.getElementById('email');
const emailError = document.getElementById('email-error');

emailInput.addEventListener('blur', function() {
  if (!this.validity.valid) {
    // Mostrar error
    this.setAttribute('aria-invalid', 'true');
    emailError.hidden = false;
  } else {
    // Limpiar error
    this.setAttribute('aria-invalid', 'false');
    emailError.hidden = true;
  }
});
```

**CSS para errores:**

```css
input[aria-invalid="true"] {
  border-color: #d32f2f;
  background-color: #fff5f5;
}

.error {
  color: #d32f2f;
  font-size: 0.875rem;
  margin-top: 0.25rem;
  display: block;
}

.error::before {
  content: "⚠ ";
}
```

**Tiempo estimado:** 1 hora
**Dificultad:** Media
**Dependencias:** Requiere modificar JavaScript de Forminator

**Testing:**
- [ ] Enviar formulario con errores
- [ ] Lector de pantalla anuncia errores
- [ ] aria-invalid cambia correctamente
- [ ] Focus se mueve al primer campo con error
- [ ] Validar con axe DevTools

---

### A-022: Tabs de galería sin ARIA
**Categoría:** Interactividad
**Prioridad:** 🟡 Importante
**Subcategoría:** Tabs/Accordion
**WCAG:** 4.1.2 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
La galería tiene tabs (Cataratas, San Ignacio, Minas, Aves) que probablemente no usan el patrón ARIA correcto.

**Estado probable:**
```html
<div class="tabs">
  <button class="tab">Cataratas del Iguazú</button>
  <button class="tab">San Ignacio</button>
</div>
<div class="tab-content">...</div>
```

**Impacto:**
- Navegación por tabs: CONFUSA
- Estado activo: NO ANUNCIADO

**Solución (patrón ARIA Tabs):**

```html
<div class="gallery-tabs">
  <!-- Tab list -->
  <div role="tablist" aria-label="Destinos turísticos">
    <button
      role="tab"
      id="tab-cataratas"
      aria-selected="true"
      aria-controls="panel-cataratas"
      tabindex="0">
      Cataratas del Iguazú
    </button>

    <button
      role="tab"
      id="tab-sanignacio"
      aria-selected="false"
      aria-controls="panel-sanignacio"
      tabindex="-1">
      San Ignacio
    </button>

    <button
      role="tab"
      id="tab-minas"
      aria-selected="false"
      aria-controls="panel-minas"
      tabindex="-1">
      Minas de Wanda
    </button>

    <button
      role="tab"
      id="tab-aves"
      aria-selected="false"
      aria-controls="panel-aves"
      tabindex="-1">
      Parque das Aves
    </button>
  </div>

  <!-- Tab panels -->
  <div role="tabpanel"
       id="panel-cataratas"
       aria-labelledby="tab-cataratas"
       tabindex="0">
    <!-- Galería de Cataratas -->
  </div>

  <div role="tabpanel"
       id="panel-sanignacio"
       aria-labelledby="tab-sanignacio"
       hidden
       tabindex="0">
    <!-- Galería de San Ignacio -->
  </div>

  <!-- ... otros panels -->
</div>
```

**JavaScript para manejo de tabs:**

```javascript
const tabs = document.querySelectorAll('[role="tab"]');
const panels = document.querySelectorAll('[role="tabpanel"]');

tabs.forEach(tab => {
  tab.addEventListener('click', changeTabs);
  tab.addEventListener('keydown', handleKeyboard);
});

function changeTabs(e) {
  const target = e.target;
  const parent = target.parentNode;
  const grandparent = parent.parentNode;

  // Remover aria-selected de todos
  parent.querySelectorAll('[aria-selected="true"]').forEach(t => {
    t.setAttribute('aria-selected', false);
    t.setAttribute('tabindex', '-1');
  });

  // Set aria-selected en el clickeado
  target.setAttribute('aria-selected', true);
  target.setAttribute('tabindex', '0');

  // Ocultar todos los panels
  grandparent.querySelectorAll('[role="tabpanel"]').forEach(p => {
    p.hidden = true;
  });

  // Mostrar panel correspondiente
  const controlledPanel = document.getElementById(target.getAttribute('aria-controls'));
  controlledPanel.hidden = false;
  controlledPanel.focus();
}

function handleKeyboard(e) {
  const key = e.key;
  const target = e.target;
  const parent = target.parentNode;
  const tabs = Array.from(parent.querySelectorAll('[role="tab"]'));
  const currentIndex = tabs.indexOf(target);

  // Arrow key navigation
  if (key === 'ArrowRight') {
    e.preventDefault();
    const nextTab = tabs[(currentIndex + 1) % tabs.length];
    nextTab.focus();
    nextTab.click();
  } else if (key === 'ArrowLeft') {
    e.preventDefault();
    const prevTab = tabs[(currentIndex - 1 + tabs.length) % tabs.length];
    prevTab.focus();
    prevTab.click();
  } else if (key === 'Home') {
    e.preventDefault();
    tabs[0].focus();
    tabs[0].click();
  } else if (key === 'End') {
    e.preventDefault();
    tabs[tabs.length - 1].focus();
    tabs[tabs.length - 1].click();
  }
}
```

**Tiempo estimado:** 1.5 horas
**Dificultad:** Media-Alta
**Dependencias:** Requiere modificar widget de Elementor

**Testing:**
- [ ] Navegar tabs con flechas (← →)
- [ ] Lector de pantalla anuncia "tab 1 de 4"
- [ ] aria-selected se actualiza
- [ ] Panels se muestran/ocultan correctamente
- [ ] Validar con axe DevTools patrón ARIA Tabs

---

### A-023: Botón WhatsApp flotante sin label
**Categoría:** Navegación
**Prioridad:** 🟡 Importante
**Subcategoría:** Widgets flotantes
**WCAG:** 4.1.2 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
El botón flotante de WhatsApp (plugin creame-whatsapp-me) probablemente solo tiene un icono sin etiqueta accesible.

**Solución:**

```html
<a href="https://wa.link/5w3rig"
   class="whatsapp-button"
   aria-label="Contactar por WhatsApp al +54 3757-32 9660"
   target="_blank"
   rel="noopener noreferrer">
  <i class="fab fa-whatsapp" aria-hidden="true"></i>
  <span class="sr-only">WhatsApp</span>
</a>
```

**Tiempo estimado:** 5 minutos
**Dificultad:** Muy baja

---

## 🟢 Bugs de Mejora (Nivel AAA y mejores prácticas)

### A-024: Contraste de color sin verificar
**Categoría:** Diseño Visual
**Prioridad:** 🟢 Mejora
**Subcategoría:** Contraste
**WCAG:** 1.4.3 (Nivel AA), 1.4.6 (Nivel AAA)
**Skill:** accessibility-checker

**Descripción:**
El contraste entre texto y fondo debe medirse con herramientas especializadas para cumplir WCAG AA (4.5:1 texto normal, 3:1 texto grande) y AAA (7:1 texto normal, 4.5:1 texto grande).

**Colores a verificar:**
- Naranja #E76B38 sobre fondo blanco
- Verde #D3E99E sobre fondo oscuro
- Gris #556757 en header
- Texto blanco sobre fondos de color

**Herramientas:**
- WebAIM Contrast Checker: https://webaim.org/resources/contrastchecker/
- Chrome DevTools Accessibility panel
- Lighthouse audit

**Solución si hay problemas:**
Oscurecer o aclarar colores según sea necesario.

**Tiempo estimado:** 1 hora (medición + ajustes)
**Dificultad:** Baja-Media

---

### A-025: Textos justificados
**Categoría:** Diseño Visual
**Prioridad:** 🟢 Mejora
**Subcategoría:** Legibilidad
**WCAG:** 1.4.8 (Nivel AAA)
**Skill:** accessibility-checker

**Descripción:**
Si hay párrafos con `text-align: justify`, puede dificultar la lectura para personas con dislexia por los espacios irregulares.

**Solución:**

```css
p {
  text-align: left; /* mejor que justify */
}

/* Si se necesita justify, mejorar con hyphens */
p.justified {
  text-align: justify;
  hyphens: auto;
  -webkit-hyphens: auto;
  -ms-hyphens: auto;
}
```

**Tiempo estimado:** 15 minutos
**Dificultad:** Muy baja

---

### A-026: Sin opción para pausar animaciones
**Categoría:** Interactividad
**Prioridad:** 🟢 Mejora
**Subcategoría:** Animaciones y movimiento
**WCAG:** 2.2.2, 2.3.3 (Nivel A, AAA)
**Skill:** accessibility-checker

**Descripción:**
Si hay animaciones CSS (detectadas: fadeIn, zoomIn, rollIn, bounce), debería haber opción de desactivarlas para usuarios con problemas vestibulares o de atención.

**Solución:**

```css
/* Respetar preferencia del sistema */
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

**Opcional: Botón manual:**

```html
<button id="toggle-animations" aria-pressed="false">
  Desactivar animaciones
</button>

<script>
const toggleBtn = document.getElementById('toggle-animations');
const html = document.documentElement;

toggleBtn.addEventListener('click', function() {
  const isPressed = this.getAttribute('aria-pressed') === 'true';

  this.setAttribute('aria-pressed', !isPressed);
  this.textContent = isPressed ? 'Desactivar animaciones' : 'Activar animaciones';

  html.classList.toggle('no-animations');
});
</script>

<style>
.no-animations * {
  animation: none !important;
  transition: none !important;
}
</style>
```

**Tiempo estimado:** 30 minutos
**Dificultad:** Baja

---

### A-027: Lang en contenido mixto (español/portugués)
**Categoría:** Estructura HTML
**Prioridad:** 🟢 Mejora
**Subcategoría:** Idioma
**WCAG:** 3.1.2 (Nivel AA)
**Skill:** accessibility-checker

**Descripción:**
Si hay palabras o frases en portugués (ej: "Parque das Aves", "Foz do Iguaçu"), deberían tener `lang="pt"` para correcta pronunciación.

**Solución:**

```html
<h3>Parque <span lang="pt-BR">das Aves</span></h3>
<p>Ubicado en <span lang="pt-BR">Foz do Iguaçu</span>, Brasil...</p>
```

**Tiempo estimado:** 20 minutos
**Dificultad:** Muy baja

---

### A-028: Mejora de labels de formulario
**Categoría:** Formularios
**Prioridad:** 🟢 Mejora
**Subcategoría:** Instrucciones claras
**WCAG:** 3.3.2 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
Los labels actuales usan placeholders. Agregar instrucciones más detalladas.

**Solución:**

```html
<div class="form-group">
  <label for="nombre">
    Nombre completo
    <span class="required" aria-label="obligatorio">*</span>
  </label>
  <input
    type="text"
    id="nombre"
    name="name-1"
    placeholder="Ej: Juan Pérez"
    required
    aria-required="true"
    autocomplete="name">
  <small class="form-hint">Ingrese su nombre y apellido</small>
</div>

<div class="form-group">
  <label for="telefono">
    Teléfono
    <span class="required" aria-label="obligatorio">*</span>
  </label>
  <input
    type="tel"
    id="telefono"
    name="phone-1"
    placeholder="+54 9 3757 123456"
    required
    aria-required="true"
    aria-describedby="phone-hint"
    autocomplete="tel">
  <small id="phone-hint" class="form-hint">
    Incluya código de área. Ej: +54 9 3757 329660
  </small>
</div>
```

**Tiempo estimado:** 30 minutos
**Dificultad:** Baja

---

### A-029: Mejorar footer con información de contacto estructurada
**Categoría:** Estructura HTML
**Prioridad:** 🟢 Mejora
**Subcategoría:** Información de contacto
**WCAG:** 1.3.1 (Nivel A)
**Skill:** accessibility-checker

**Descripción:**
El footer podría incluir información de contacto estructurada con microdata o Schema.org.

**Solución:**

```html
<footer role="contentinfo">
  <div itemscope itemtype="https://schema.org/LocalBusiness">
    <h3 itemprop="name">Traslados Iguazú Tours</h3>

    <address itemprop="address" itemscope itemtype="https://schema.org/PostalAddress">
      <span itemprop="streetAddress">[Dirección]</span><br>
      <span itemprop="addressLocality">Puerto Iguazú</span>,
      <span itemprop="addressRegion">Misiones</span><br>
      <span itemprop="addressCountry">Argentina</span>
    </address>

    <p>
      Teléfono:
      <a href="tel:+543757329660" itemprop="telephone">
        +54 3757-32 9660
      </a>
    </p>

    <p>
      Email:
      <a href="mailto:info@trasladosiguazutours.com" itemprop="email">
        info@trasladosiguazutours.com
      </a>
    </p>
  </div>

  <nav aria-label="Navegación del footer">
    <!-- links del footer -->
  </nav>

  <p class="copyright">
    © 2025 Traslados Iguazú Tours. Todos los derechos reservados.
  </p>
</footer>
```

**Tiempo estimado:** 30 minutos
**Dificultad:** Baja

---

## Resumen de Tiempos por Prioridad

### 🔴 Críticos (14 bugs)
| Bug ID | Descripción | Tiempo |
|--------|-------------|--------|
| A-001 | 93% imágenes sin alt | 2h |
| A-002 | Sin elemento main | 3h |
| A-003 | Sin estilos focus | 1h |
| A-004 | Sin skip link | 30min |
| A-005 | Logo sin alt | 5min |
| A-006 | Hero sin alt | 5min |
| A-007 | Galería Cataratas sin alt | 30min |
| A-008 | Galería San Ignacio sin alt | 20min |
| A-009 | Galería Minas sin alt | 15min |
| A-010 | Galería Aves sin alt | 25min |
| A-011 | Testimonios sin alt | 10min |
| A-012 | Colaboradores sin alt | 10min |
| A-013 | Imagen destacada alt genérico | 5min |
| A-014 | Mapa sin alt | 5min |
| **TOTAL CRÍTICOS** | | **~8 horas** |

### 🟡 Importantes (9 bugs)
| Bug ID | Descripción | Tiempo |
|--------|-------------|--------|
| A-015 | Jerarquía headings | 1h |
| A-016 | Sin ARIA landmarks | 30min |
| A-017 | Textarea sin describedby | 30min |
| A-018 | Link "más información" sin contexto | 10min |
| A-019 | Redes sociales sin labels | 15min |
| A-020 | Menú móvil sin label | 30min |
| A-021 | Errores formulario no accesibles | 1h |
| A-022 | Tabs sin ARIA | 1.5h |
| A-023 | WhatsApp flotante sin label | 5min |
| **TOTAL IMPORTANTES** | | **~5.5 horas** |

### 🟢 Mejoras (6 bugs)
| Bug ID | Descripción | Tiempo |
|--------|-------------|--------|
| A-024 | Verificar contraste | 1h |
| A-025 | Textos justificados | 15min |
| A-026 | Opción pausar animaciones | 30min |
| A-027 | Lang en contenido mixto | 20min |
| A-028 | Mejorar labels formulario | 30min |
| A-029 | Footer estructurado | 30min |
| **TOTAL MEJORAS** | | **~2.5 horas** |

---

## Tiempo Total Estimado

| Prioridad | Bugs | Tiempo |
|-----------|------|--------|
| 🔴 Críticos | 14 | 8 horas |
| 🟡 Importantes | 9 | 5.5 horas |
| 🟢 Mejoras | 6 | 2.5 horas |
| **TOTAL** | **29** | **~16 horas** |

**Nota:** El tiempo real puede variar según:
- Familiaridad con WordPress/Elementor
- Acceso a templates y archivos
- Complejidad de plugins instalados
- Testing y ajustes adicionales

---

## Plan de Implementación Sugerido

### Sprint 1: Correcciones Críticas (Semana 1)
**Objetivo:** Eliminar barreras bloqueantes
**Tiempo:** 8 horas

1. A-001: Alt text todas las imágenes (2h)
2. A-002: Implementar estructura semántica (3h)
3. A-003: Estilos de focus (1h)
4. A-004: Skip navigation (30min)
5. A-005 a A-014: Alt text específicos (1.5h)

**Resultado esperado:** Score 38 → 65

### Sprint 2: Mejoras Importantes (Semana 2)
**Objetivo:** Mejorar navegación y formularios
**Tiempo:** 5.5 horas

1. A-015: Corregir jerarquía headings (1h)
2. A-016: ARIA landmarks (30min)
3. A-017: Textarea describedby (30min)
4. A-018 a A-020: Links descriptivos (30min)
5. A-021: Errores formulario (1h)
6. A-022: Tabs ARIA (1.5h)
7. A-023: WhatsApp label (5min)

**Resultado esperado:** Score 65 → 80

### Sprint 3: Pulido y Mejoras (Semana 3)
**Objetivo:** Excelencia en accesibilidad
**Tiempo:** 2.5 horas

1. A-024 a A-029: Mejoras de nivel AAA

**Resultado esperado:** Score 80 → 90

---

## Testing y Validación

### Herramientas Obligatorias
- [ ] axe DevTools - Scan automático
- [ ] WAVE - Análisis visual
- [ ] Lighthouse - Score de accesibilidad
- [ ] NVDA - Test con lector de pantalla
- [ ] Navegación por teclado - Manual

### Checklist de Validación
- [ ] Todas las imágenes tienen alt
- [ ] Estructura HTML semántica
- [ ] Focus visible en todos los elementos
- [ ] Skip navigation funciona
- [ ] Jerarquía de headings correcta
- [ ] ARIA landmarks presentes
- [ ] Formulario con errores accesibles
- [ ] Navegación por teclado funcional
- [ ] Contraste de color suficiente (4.5:1)
- [ ] Score Lighthouse >90

---

## Documentación para GitHub Issues

Este reporte puede usarse para crear issues en GitHub con el siguiente formato:

```markdown
**Bug ID:** A-XXX
**Categoría:** [Categoría]
**Prioridad:** [Crítica/Importante/Mejora]
**WCAG:** [Criterio]

**Descripción:**
[Descripción del problema]

**Impacto:**
[Qué usuarios afecta y cómo]

**Solución:**
[Código o pasos para resolver]

**Tiempo estimado:** [Xh/Xmin]
**Archivos afectados:** [Lista]

**Testing:**
- [ ] Criterio 1
- [ ] Criterio 2
```

---

**Próximo paso:** Revisar reportes de otros skills (SEO, Performance, Structured Data) para completar bug tracker
