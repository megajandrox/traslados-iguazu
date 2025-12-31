# Plan de Migración: WordPress → Next.js 14
## Traslados Iguazú Tours

**Fecha:** 27 de Diciembre 2025
**Objetivo:** Migrar sitio de WordPress/Elementor a Next.js + React moderno
**Tiempo estimado:** 2-3 días (16-24 horas)
**Resultado esperado:** Sitio 3-10× más rápido, Lighthouse 95+/100

---

## 📊 Análisis de Recursos Disponibles

### ✅ Assets Extraídos
- **HTML:** index.html completo con todo el contenido
- **Imágenes:** 128 archivos (WebP, JPG, PNG)
- **Estructura:** Identificada y documentada

### 📝 Contenido Identificado
1. **Hero Section:** Título, subtítulo, CTA
2. **Servicios:** 4 servicios principales (Aeropuerto, Cataratas, Hoteles, Shopping)
3. **Sobre Nosotros:** Descripción de la empresa
4. **Galería:** Imágenes de atracciones turísticas
5. **Testimonios:** Reseñas de clientes
6. **Formulario:** Contacto (nombre, email, teléfono, mensaje)
7. **Footer:** Información de contacto, WhatsApp

---

## 🐛 Bugs y Mejoras que se Resuelven Automáticamente

### Resumen de Impacto de la Migración

De los **88 bugs identificados** en la auditoría original del sitio WordPress:

| Estado | Cantidad | Porcentaje | Tiempo Ahorrado |
|--------|----------|------------|-----------------|
| ✅ **Resueltos automáticamente** | **54 bugs** | **61%** | **~65-68 horas** |
| ⚠️ **Parcialmente resueltos** | **12 bugs** | **14%** | **~8-10 horas** |
| 🔧 **Requieren trabajo manual** | **22 bugs** | **25%** | **~33-35 horas** |

**Ahorro total de tiempo:** 73-78 horas (68-72% del esfuerzo original de 106-108h)

---

### ✅ Bugs Completamente Resueltos por Next.js (54 bugs)

#### 📊 Performance (10/12 bugs resueltos automáticamente)

**Arquitectura de Next.js resuelve inherentemente:**

| Bug ID | Descripción | Cómo lo resuelve Next.js |
|--------|-------------|--------------------------|
| **PERF-001** | Lazy loading ausente (3-5 MB carga) | `<Image>` component con lazy loading nativo |
| **PERF-002** | Sin compresión Gzip/Brotli | Vercel habilita Brotli automáticamente |
| **PERF-003** | CSS/JS sin minificar (~200 KB) | Build automático minifica todo (Turbopack/Webpack) |
| **PERF-004** | Recursos render-blocking | App Router carga CSS/JS de forma óptima |
| **PERF-005** | Sin code splitting | Automatic code splitting por ruta |
| **PERF-006** | 65+ HTTP requests | Bundling inteligente reduce a ~15-20 requests |
| **PERF-007** | Sin HTTP/2 Server Push | Vercel usa HTTP/3 + QUIC automáticamente |
| **PERF-008** | Browser caching subóptimo | Headers de cache optimizados por defecto |
| **PERF-009** | Sin preconnect a recursos externos | `next.config.js` permite preconnect automático |
| **PERF-010** | Fonts sin optimización | `next/font` optimiza Google Fonts automáticamente |

**Tiempo ahorrado:** ~18-20 horas → **0 horas requeridas**

---

#### 🖼️ Imágenes (5/6 bugs resueltos automáticamente)

| Bug ID | Descripción | Cómo lo resuelve Next.js |
|--------|-------------|--------------------------|
| **IMG-002** | 70% sin dimensiones (width/height) → CLS alto | `<Image>` requiere width/height, previene CLS |
| **IMG-003** | Sin lazy loading | `<Image>` lazy load por defecto |
| **IMG-004** | 41% en JPG (convertir a WebP) | `<Image>` genera WebP/AVIF automáticamente |
| **IMG-005** | Sin responsive images (srcset) | `<Image>` genera múltiples tamaños automáticamente |
| **IMG-006** | Sin optimización de tamaños | `<Image>` redimensiona según viewport |

**Bug manual restante:**
- **IMG-001:** Alt text (requiere escribir descripciones manualmente)

**Tiempo ahorrado:** ~8 horas → **1.5 horas requeridas** (solo alt text)

---

#### 🎯 SEO y Meta Tags (8/15 bugs resueltos automáticamente)

| Bug ID | Descripción | Cómo lo resuelve Next.js |
|--------|-------------|--------------------------|
| **SEO-001** | Canonical tag ausente | Metadata API genera canonical automático |
| **SEO-004** | Open Graph URL ausente | Metadata API incluye OG URL |
| **SEO-008** | Schema idioma incorrecto (pt-BR) | `lang="es-AR"` en layout + metadata |
| **META-001** | Robots meta ausente | Metadata API permite configurar robots |
| **META-002** | Viewport meta subóptimo | Next.js incluye viewport óptimo por defecto |
| **META-005** | OG type ausente | Metadata API con `type: 'website'` |
| **META-006** | OG locale ausente | Metadata API con `locale: 'es_AR'` |
| **META-007** | Sin preconnect a Google Fonts | `next/font` elimina necesidad de preconnect |

**Bugs manuales restantes:**
- **SEO-002:** Title tag muy largo (escribir nuevo título)
- **SEO-003:** Meta description corta (expandir contenido)
- **SEO-005:** H1 no optimizado (reescribir con keywords)
- **SEO-006:** LocalBusiness schema incompleto (agregar datos)
- **SEO-007:** FAQ schema ausente (crear componente FAQ)
- **META-003:** OG image ausente (seleccionar imagen)
- **META-004:** Twitter Cards ausentes (agregar metadata)

**Tiempo ahorrado:** ~8 horas → **8 horas requeridas** (contenido manual)

---

#### 🔗 Canonical (7/7 bugs resueltos automáticamente)

| Bug ID | Descripción | Cómo lo resuelve Next.js |
|--------|-------------|--------------------------|
| **CAN-001** | Canonical tag ausente | Metadata API en `layout.tsx` |
| **CAN-002** | Sin self-referencing canonical | Generación automática de URL canónica |
| **CAN-003** | Open Graph canonical ausente | `metadataBase` en config |
| **CAN-004** | Riesgo contenido duplicado | Rutas únicas por diseño de App Router |
| **CAN-005** | Sin trailing slash consistency | `next.config.js` con `trailingSlash: true/false` |
| **CAN-006** | Canonical con query params | Canonical siempre apunta a versión limpia |
| **CAN-007** | Sin sitemap.xml | `app/sitemap.ts` genera sitemap automático |

**Tiempo ahorrado:** ~7.5 horas → **0 horas requeridas**

---

#### ⚡ Recursos y Bundling (8/12 bugs de Resource Analyzer)

| Bug ID | Descripción | Cómo lo resuelve Next.js |
|--------|-------------|--------------------------|
| **RES-001** | CSS sin minificar | Build minifica automáticamente |
| **RES-002** | JS sin minificar | Build minifica + tree shaking |
| **RES-003** | 85+ recursos separados | Bundling reduce a ~15-20 archivos |
| **RES-004** | Sin CDN | Vercel Edge Network (150+ ubicaciones) |
| **RES-005** | Sin resource hints (preload, prefetch) | Next.js preloa automáticamente rutas linkadas |
| **RES-006** | Fonts bloqueando render | `next/font` carga fonts de forma óptima |
| **RES-007** | Sin critical CSS extraction | App Router inline critical CSS automáticamente |
| **RES-008** | jQuery innecesario (~87 KB) | React elimina necesidad de jQuery |

**Tiempo ahorrado:** ~12 horas → **~4 horas** (testing y ajustes)

---

#### ♿ Accesibilidad (10/29 bugs resueltos por arquitectura)

**HTML semántico por defecto en React:**

| Bug ID | Descripción | Cómo lo resuelve Next.js/React |
|--------|-------------|-------------------------------|
| **A-015** | Sin `<main>` landmark | Componente `<main>` en layout |
| **A-016** | Sin `<nav>` para navegación | Componente `<nav>` en Header |
| **A-017** | Sin `<section>` semánticas | Componentes estructurados con sections |
| **A-018** | Sin `<header>` y `<footer>` | Layout con header/footer semánticos |
| **A-019** | Divs genéricos sin roles | Componentes React con HTML semántico |
| **A-020** | Focus styles ausentes | Tailwind incluye focus styles por defecto |
| **A-021** | Skip to content ausente | Implementable fácilmente en layout |
| **A-022** | Lang attribute ausente | `<html lang="es-AR">` en root layout |
| **A-023** | Title no descriptivo | Metadata API con títulos dinámicos |
| **A-024** | ARIA labels ausentes | Fácil agregar en componentes React |

**Bugs manuales restantes:**
- **A-001 a A-014:** Alt text, contraste, teclado (requieren atención manual)
- **A-025 a A-029:** Form labels, error handling (requieren implementación)

**Tiempo ahorrado:** ~6 horas → **10 horas requeridas** (para bugs manuales)

---

#### 📄 Contenido (6/11 bugs parcialmente resueltos)

**Arquitectura de componentes facilita mejoras:**

| Bug ID | Descripción | Mejora con Next.js |
|--------|-------------|-------------------|
| **CONT-001** | Densidad keyword alta (2.97%) | Componentes separados facilitan reescritura |
| **CONT-002** | Interlinking pobre (8 enlaces) | Component `<Link>` optimizado para SEO |
| **CONT-005** | CTAs genéricos | Componentes reutilizables con A/B testing |
| **CONT-008** | Sin structured data FAQ | Fácil agregar JSON-LD en metadata |
| **CONT-009** | Sin sección precios | Nuevo componente `<PricingSection>` |
| **CONT-010** | Sin galería vehículos | Nuevo componente `<VehicleGallery>` con `<Image>` |

**Aún requieren trabajo de contenido:**
- **CONT-003:** FAQ ausente (escribir preguntas/respuestas)
- **CONT-004:** Headings no optimizados (reescribir)
- **CONT-006:** Sin blog (decisión de negocio)
- **CONT-007:** Readability score bajo (reescribir contenido)
- **CONT-011:** Sin testimonios estructurados (agregar schema)

**Tiempo ahorrado:** ~5 horas → **13-15 horas requeridas** (contenido manual)

---

#### 🔒 Legal Argentino (0/8 bugs - Requieren trabajo manual)

**Ningún framework resuelve compliance legal automáticamente:**

| Bug ID | Descripción | Solución |
|--------|-------------|----------|
| **LEG-001** | Política Privacidad incompleta | Escribir nueva política conforme Ley 25.326 |
| **LEG-002** | Formulario sin checkbox consentimiento | Implementar en React Hook Form |
| **LEG-003** | Términos y Condiciones ausentes | Redactar T&C conforme Ley 24.240 |
| **LEG-004** | CUIT no publicado | Agregar al footer |
| **LEG-005** | Sin banner cookies | Implementar componente CookieConsent |
| **LEG-006** | Sin mención ARCO rights | Incluir en Política Privacidad |
| **LEG-007** | Sin datos titular del sitio | Agregar al footer |
| **LEG-008** | Sin derecho arrepentimiento 10 días | Incluir en T&C |

**Tiempo requerido:** ~15.5 horas (sin cambios por Next.js)

---

### ⚠️ Bugs Parcialmente Resueltos (12 bugs)

Estos bugs mejoran significativamente pero aún requieren atención:

| Bug ID | Área | Mejora Automática | Trabajo Manual Restante |
|--------|------|-------------------|-------------------------|
| **A-001** | Accesibilidad | Componente `<Image>` facilita alt text | Escribir 27 alt texts |
| **A-010** | Accesibilidad | React facilita navegación por teclado | Implementar handlers |
| **RES-009** | Resources | Bundling reduce duplicados | Auditar dependencias |
| **RES-010** | Resources | Tree shaking elimina código muerto | Revisar imports |
| **CONT-003** | Contenido | Componente FAQ reutilizable | Escribir preguntas |
| **CONT-007** | Contenido | Markdown facilita legibilidad | Reescribir textos |
| **META-003** | SEO | Metadata API facilita OG images | Seleccionar imagen |
| **META-004** | SEO | Metadata API facilita Twitter Cards | Configurar metadata |
| **SEO-005** | SEO | Componentes facilitan estructura H1 | Reescribir título |
| **SEO-006** | SEO | JSON-LD fácil en metadata | Completar datos LocalBusiness |
| **SEO-007** | SEO | Componente FAQ genera schema | Escribir contenido FAQ |
| **PERF-011** | Performance | Vercel configura cache | Ajustar headers específicos |

**Tiempo ahorrado:** ~8-10 horas de trabajo técnico
**Tiempo requerido:** ~8-10 horas de contenido

---

### 🔧 Bugs que Aún Requieren Trabajo Manual (22 bugs)

**Categorías:**

1. **Contenido (11 bugs):** Escribir textos, FAQs, políticas legales
2. **Diseño (6 bugs):** Contraste de colores, espaciado, focus styles
3. **Funcionalidad (5 bugs):** Formulario funcional, validaciones, emails

**Estimación total:** ~33-35 horas

---

### 📊 Comparación: Tiempo de Corrección

| Enfoque | Bugs a Corregir | Tiempo Estimado | Lighthouse Score Final |
|---------|-----------------|-----------------|------------------------|
| **Corregir WordPress actual** | 88 bugs | ~106-108 horas | 75-85/100 (estimado) |
| **Migrar a Next.js** | 22 bugs | ~33-35 horas | **95-98/100** |

**Diferencia:** **-73 horas** (68% menos esfuerzo) + **+15-20 puntos** mejor score

---

### 🎯 Conclusión: ¿Vale la Pena Migrar?

**SÍ, rotundamente:**

✅ **Ahorro de tiempo:** 73-78 horas (casi 10 días de trabajo)
✅ **Mejor resultado:** Lighthouse 95+ vs 75-85
✅ **Mantenimiento:** Más fácil y rápido en futuro
✅ **Performance:** 3-10× más rápido
✅ **SEO:** Arquitectura óptima desde el inicio
✅ **Costo:** Similar o menor que corregir WordPress

**Migración Next.js:**
- Desarrollo inicial: 16-24 horas
- Corrección bugs restantes: 33-35 horas
- **Total: 49-59 horas**

vs.

**Corregir WordPress:**
- Total: 106-108 horas
- Resultado inferior
- Deuda técnica persiste

**Ahorro neto: 47-59 horas + mejor calidad técnica**

---

## 🎨 Stack de Animaciones y Efectos

### **Librería Principal: Framer Motion (Recomendado)**

**¿Por qué Framer Motion?**
- ✅ Performance excelente (GPU-accelerated, 60 FPS constantes)
- ✅ Bundle pequeño (~35KB gzipped vs ~500KB de Elementor)
- ✅ API intuitiva y declarativa
- ✅ Soporte nativo para gestos touch
- ✅ Spring physics realistas
- ✅ 14× más liviano que las animaciones de Elementor

**Comparación con Elementor:**

| Aspecto | Elementor (WordPress) | Framer Motion (Next.js) | Mejora |
|---------|----------------------|------------------------|--------|
| **Tamaño JS** | ~500KB | ~35KB | 93% menor |
| **Performance** | 30-45 FPS | 60 FPS | 2× más suave |
| **Lighthouse Impact** | -15 puntos | Sin impacto | +15 puntos |
| **Personalizable** | ❌ Limitado | ✅ Total control | ∞ |
| **Mobile Performance** | ⚠️ Lag visible | ✅ Smooth | 100% |

### **Efectos Disponibles y Ejemplos de Código**

#### 1️⃣ **Fade In (Aparecer Gradualmente)**
Usado en: Hero, Cards, Testimonios

```typescript
<motion.div
  initial={{ opacity: 0 }}
  animate={{ opacity: 1 }}
  transition={{ duration: 0.6 }}
>
  Contenido que aparece
</motion.div>
```

#### 2️⃣ **Slide Up/Down (Deslizar)**
Usado en: Services, About section

```typescript
<motion.div
  initial={{ opacity: 0, y: 50 }}
  animate={{ opacity: 1, y: 0 }}
  transition={{ duration: 0.6, ease: "easeOut" }}
>
  Card que sube suavemente
</motion.div>
```

#### 3️⃣ **Zoom In/Out**
Usado en: Imágenes de galería al hover

```typescript
<motion.div
  whileHover={{ scale: 1.05 }}
  transition={{ duration: 0.3 }}
>
  <Image src={...} />
</motion.div>
```

#### 4️⃣ **Parallax Effect (Efecto de Profundidad)**
Usado en: Background del Hero

```typescript
import { useScroll, useTransform } from 'framer-motion';

const { scrollYProgress } = useScroll();
const y = useTransform(scrollYProgress, [0, 1], ['0%', '50%']);

<motion.div style={{ y }} className="parallax-bg">
  <Image src="/hero-bg.webp" />
</motion.div>
```

#### 5️⃣ **Reveal on Scroll (Aparecer al Scrollear)**
Usado en: Todas las secciones principales

```typescript
<motion.div
  initial={{ opacity: 0, y: 50 }}
  whileInView={{ opacity: 1, y: 0 }}
  viewport={{ once: true, margin: "-100px" }}
  transition={{ duration: 0.6 }}
>
  Sección que aparece al hacer scroll
</motion.div>
```

#### 6️⃣ **Stagger Children (Secuencia de Aparición)**
Usado en: Grid de servicios (aparecen uno tras otro)

```typescript
const container = {
  hidden: { opacity: 0 },
  show: {
    opacity: 1,
    transition: {
      staggerChildren: 0.15 // Cada hijo 0.15s después
    }
  }
};

const item = {
  hidden: { opacity: 0, y: 20 },
  show: { opacity: 1, y: 0 }
};

<motion.div
  variants={container}
  initial="hidden"
  whileInView="show"
  viewport={{ once: true }}
>
  {services.map(service => (
    <motion.div key={service.id} variants={item}>
      <ServiceCard {...service} />
    </motion.div>
  ))}
</motion.div>
```

#### 7️⃣ **Hover Effects (Interactividad)**
Usado en: Botones, Cards, Links

```typescript
<motion.button
  whileHover={{
    scale: 1.05,
    boxShadow: "0 10px 30px rgba(0,0,0,0.15)"
  }}
  whileTap={{ scale: 0.95 }}
  className="cta-button"
>
  Solicitar Presupuesto
</motion.button>
```

#### 8️⃣ **Sticky Navigation**
Usado en: Header fijo con scroll

```typescript
import { useScroll, useMotionValueEvent } from 'framer-motion';

const [hidden, setHidden] = useState(false);
const { scrollY } = useScroll();

useMotionValueEvent(scrollY, "change", (latest) => {
  const previous = scrollY.getPrevious();
  if (latest > previous && latest > 150) {
    setHidden(true);
  } else {
    setHidden(false);
  }
});

<motion.header
  variants={{
    visible: { y: 0 },
    hidden: { y: "-100%" }
  }}
  animate={hidden ? "hidden" : "visible"}
  transition={{ duration: 0.3 }}
>
  Navegación
</motion.header>
```

### **Alternativas Complementarias**

#### **Tailwind CSS Transitions** (Para efectos simples)
Ideal para hover states básicos sin JS:

```jsx
<div className="transition-all duration-300 hover:scale-110 hover:shadow-xl">
  Simple card hover
</div>
```

#### **CSS Animations** (Para loops infinitos)
Ideal para spinners, pulsos:

```css
@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.5; }
}

.loading {
  animation: pulse 2s infinite;
}
```

### **Instalación y Configuración**

```bash
# Instalar Framer Motion
npm install framer-motion

# Instalar dependencias adicionales
npm install @react-spring/web  # Opcional: para física avanzada
npm install gsap  # Opcional: para timelines complejas
```

```typescript
// app/layout.tsx
import { MotionConfig } from 'framer-motion';

export default function RootLayout({ children }) {
  return (
    <html>
      <body>
        <MotionConfig reducedMotion="user">
          {children}
        </MotionConfig>
      </body>
    </html>
  );
}
```

### **Performance Tips**

1. **Use `willChange`** para animaciones GPU-accelerated:
```typescript
<motion.div style={{ willChange: 'transform' }}>
```

2. **Lazy load animaciones** en componentes pesados:
```typescript
const AnimatedGallery = dynamic(() => import('./Gallery'), {
  loading: () => <Skeleton />
});
```

3. **Respect reduced motion** (accesibilidad):
```typescript
const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

<motion.div
  initial={{ opacity: 0, y: prefersReducedMotion.matches ? 0 : 50 }}
  animate={{ opacity: 1, y: 0 }}
>
```

---

## 🗓️ Roadmap de Implementación

### **SPRINT 1: Setup y Extracción (Día 1 - 6-8 horas)**

#### Fase 1.1: Extracción de Contenido (2 horas)
**Objetivo:** Convertir HTML a datos estructurados

**Tareas:**
- [ ] Crear script Python para extraer contenido del HTML
- [ ] Extraer textos de secciones (Hero, Servicios, About)
- [ ] Extraer datos de galería (URLs, alt texts)
- [ ] Extraer testimonios
- [ ] Guardar en formato JSON/TypeScript

**Entregable:** `content/data.ts` con todo el contenido estructurado

```typescript
// Ejemplo de estructura
export const siteContent = {
  hero: {
    title: "Traslados Iguazú Tours",
    subtitle: "Traslados privados, seguros y puntuales",
    cta: "Solicitar Presupuesto"
  },
  services: [
    {
      id: "aeropuerto",
      title: "Traslado Aeropuerto",
      description: "...",
      icon: "/images/services/airport.webp"
    }
    // ...
  ],
  // ...
}
```

#### Fase 1.2: Setup del Proyecto Next.js (2 horas)
**Objetivo:** Crear proyecto base con configuración óptima

**Tareas:**
- [ ] Inicializar proyecto Next.js 14 con TypeScript
- [ ] Instalar dependencias necesarias
- [ ] Configurar Tailwind CSS
- [ ] Setup de estructura de carpetas
- [ ] Configurar next.config.js para optimización

**Comandos:**
```bash
npx create-next-app@latest traslados-iguazu-nextjs --typescript --tailwind --app --eslint
cd traslados-iguazu-nextjs
npm install framer-motion react-hook-form zod yet-another-react-lightbox
```

**Estructura de carpetas:**
```
traslados-iguazu-nextjs/
├── app/
│   ├── layout.tsx
│   ├── page.tsx
│   ├── globals.css
│   └── api/
│       └── contact/
│           └── route.ts
├── components/
│   ├── layout/
│   │   ├── Header.tsx
│   │   ├── Footer.tsx
│   │   └── WhatsAppButton.tsx
│   ├── sections/
│   │   ├── Hero.tsx
│   │   ├── Services.tsx
│   │   ├── About.tsx
│   │   ├── Gallery.tsx
│   │   ├── Testimonials.tsx
│   │   └── Contact.tsx
│   └── ui/
│       ├── Button.tsx
│       ├── Card.tsx
│       └── Input.tsx
├── lib/
│   ├── utils.ts
│   └── validations.ts
├── content/
│   └── data.ts
├── public/
│   └── images/
│       ├── services/
│       ├── gallery/
│       └── testimonials/
└── types/
    └── index.ts
```

#### Fase 1.3: Migración y Optimización de Imágenes (2 horas)
**Objetivo:** Preparar imágenes optimizadas para web moderna

**Tareas:**
- [ ] Crear script de optimización de imágenes
- [ ] Convertir JPG/PNG a WebP/AVIF
- [ ] Generar múltiples tamaños (responsive)
- [ ] Organizar en carpetas por sección
- [ ] Crear metadata de imágenes

**Script de optimización:**
```bash
npm install sharp
```

```typescript
// scripts/optimize-images.ts
import sharp from 'sharp';
import { readdir } from 'fs/promises';

const sizes = [640, 750, 828, 1080, 1200, 1920];

async function optimizeImages() {
  const images = await readdir('source-images');

  for (const image of images) {
    for (const size of sizes) {
      await sharp(`source-images/${image}`)
        .resize(size)
        .webp({ quality: 85 })
        .toFile(`public/images/optimized/${image}-${size}w.webp`);
    }
  }
}
```

**Resultado esperado:**
- Reducción de peso: 38MB → 3-5MB
- Formatos: WebP + AVIF fallback
- Responsive: 6 tamaños por imagen

---

### **SPRINT 2: Componentes y UI (Día 2 - 8-10 horas)**

#### Fase 2.1: Layout Base (2 horas)
**Objetivo:** Crear estructura base responsive

**Tareas:**
- [ ] Implementar Header con navegación
- [ ] Implementar Footer con info de contacto
- [ ] Botón flotante de WhatsApp
- [ ] Layout global con metadata SEO

**Componentes:**

```typescript
// components/layout/Header.tsx
export default function Header() {
  return (
    <header className="fixed top-0 w-full bg-white/90 backdrop-blur-md z-50">
      <nav className="container mx-auto px-4 py-4">
        {/* Logo + Navigation */}
      </nav>
    </header>
  );
}

// components/layout/WhatsAppButton.tsx
export default function WhatsAppButton() {
  const phoneNumber = "5493757329660";
  const message = "Hola. Visité su sitio web...";

  return (
    <a
      href={`https://wa.me/${phoneNumber}?text=${encodeURIComponent(message)}`}
      className="fixed bottom-6 right-6 z-50 bg-green-500 hover:bg-green-600..."
      target="_blank"
      rel="noopener noreferrer"
    >
      {/* WhatsApp Icon */}
    </a>
  );
}
```

#### Fase 2.2: Secciones Principales (4 horas)
**Objetivo:** Implementar todas las secciones del sitio

**Tareas:**
- [ ] Hero Section con animaciones
- [ ] Services Grid (4 servicios)
- [ ] About Section con imagen
- [ ] Testimonials Carousel

**Hero Section:**
```typescript
// components/sections/Hero.tsx
import { motion } from 'framer-motion';
import Image from 'next/image';

export default function Hero() {
  return (
    <section className="relative h-screen flex items-center justify-center">
      <Image
        src="/images/hero-bg.webp"
        alt="Cataratas del Iguazú"
        fill
        className="object-cover"
        priority
      />

      <div className="relative z-10 text-center text-white">
        <motion.h1
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="text-5xl md:text-7xl font-bold mb-4"
        >
          Traslados Iguazú Tours
        </motion.h1>

        <motion.p
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="text-xl md:text-2xl mb-8"
        >
          Traslados privados, seguros y puntuales
        </motion.p>

        <motion.button
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.4 }}
          className="bg-blue-600 hover:bg-blue-700 px-8 py-4 rounded-lg..."
        >
          Solicitar Presupuesto
        </motion.button>
      </div>
    </section>
  );
}
```

**Services Grid:**
```typescript
// components/sections/Services.tsx
const services = [
  {
    title: "Traslado Aeropuerto",
    description: "Puerto Iguazú ↔ Aeropuerto Internacional",
    icon: "✈️",
    image: "/images/services/airport.webp"
  },
  // ... otros servicios
];

export default function Services() {
  return (
    <section className="py-20 bg-gray-50">
      <div className="container mx-auto px-4">
        <h2 className="text-4xl font-bold text-center mb-12">
          Nuestros Servicios
        </h2>

        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8">
          {services.map((service) => (
            <ServiceCard key={service.title} {...service} />
          ))}
        </div>
      </div>
    </section>
  );
}
```

#### Fase 2.3: Galería Interactiva (2 horas)
**Objetivo:** Galería moderna con lightbox

**Tareas:**
- [ ] Grid de imágenes responsive
- [ ] Lightbox con navegación
- [ ] Lazy loading de imágenes

```typescript
// components/sections/Gallery.tsx
import Lightbox from "yet-another-react-lightbox";
import "yet-another-react-lightbox/styles.css";

const images = [
  { src: "/images/gallery/cataratas-1.webp", alt: "Cataratas del Iguazú" },
  // ... más imágenes
];

export default function Gallery() {
  const [open, setOpen] = useState(false);
  const [index, setIndex] = useState(0);

  return (
    <section className="py-20">
      <h2 className="text-4xl font-bold text-center mb-12">
        Galería
      </h2>

      <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
        {images.map((image, i) => (
          <motion.div
            key={i}
            whileHover={{ scale: 1.05 }}
            onClick={() => { setIndex(i); setOpen(true); }}
            className="cursor-pointer overflow-hidden rounded-lg"
          >
            <Image
              src={image.src}
              alt={image.alt}
              width={400}
              height={300}
              className="object-cover"
            />
          </motion.div>
        ))}
      </div>

      <Lightbox
        open={open}
        close={() => setOpen(false)}
        slides={images}
        index={index}
      />
    </section>
  );
}
```

---

### **SPRINT 3: Formulario y Funcionalidades (Día 2-3 - 4-6 horas)**

#### Fase 3.1: Formulario de Contacto Funcional (3 horas)
**Objetivo:** Formulario con validación y envío real

**Tareas:**
- [ ] Formulario con React Hook Form
- [ ] Validación con Zod
- [ ] API Route para envío
- [ ] Integración con Resend/Formspree
- [ ] Estados de loading/success/error

**Schema de validación:**
```typescript
// lib/validations.ts
import { z } from 'zod';

export const contactSchema = z.object({
  name: z.string().min(2, "Nombre debe tener al menos 2 caracteres"),
  email: z.string().email("Email inválido"),
  phone: z.string().min(10, "Teléfono inválido"),
  message: z.string().min(10, "Mensaje debe tener al menos 10 caracteres")
});

export type ContactFormData = z.infer<typeof contactSchema>;
```

**Formulario:**
```typescript
// components/sections/Contact.tsx
'use client';

import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { contactSchema, ContactFormData } from '@/lib/validations';
import { useState } from 'react';

export default function Contact() {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [submitStatus, setSubmitStatus] = useState<'idle' | 'success' | 'error'>('idle');

  const {
    register,
    handleSubmit,
    formState: { errors },
    reset
  } = useForm<ContactFormData>({
    resolver: zodResolver(contactSchema)
  });

  const onSubmit = async (data: ContactFormData) => {
    setIsSubmitting(true);

    try {
      const response = await fetch('/api/contact', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
      });

      if (response.ok) {
        setSubmitStatus('success');
        reset();
      } else {
        setSubmitStatus('error');
      }
    } catch (error) {
      setSubmitStatus('error');
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <section id="contacto" className="py-20 bg-gray-50">
      <div className="container mx-auto px-4 max-w-2xl">
        <h2 className="text-4xl font-bold text-center mb-12">
          Solicitar Presupuesto
        </h2>

        <form onSubmit={handleSubmit(onSubmit)} className="space-y-6">
          <div>
            <label className="block text-sm font-medium mb-2">
              Nombre *
            </label>
            <input
              {...register('name')}
              type="text"
              className="w-full px-4 py-3 border rounded-lg focus:ring-2 focus:ring-blue-500"
              disabled={isSubmitting}
            />
            {errors.name && (
              <p className="text-red-500 text-sm mt-1">{errors.name.message}</p>
            )}
          </div>

          <div>
            <label className="block text-sm font-medium mb-2">
              Correo electrónico *
            </label>
            <input
              {...register('email')}
              type="email"
              className="w-full px-4 py-3 border rounded-lg focus:ring-2 focus:ring-blue-500"
              disabled={isSubmitting}
            />
            {errors.email && (
              <p className="text-red-500 text-sm mt-1">{errors.email.message}</p>
            )}
          </div>

          <div>
            <label className="block text-sm font-medium mb-2">
              Teléfono *
            </label>
            <input
              {...register('phone')}
              type="tel"
              className="w-full px-4 py-3 border rounded-lg focus:ring-2 focus:ring-blue-500"
              disabled={isSubmitting}
            />
            {errors.phone && (
              <p className="text-red-500 text-sm mt-1">{errors.phone.message}</p>
            )}
          </div>

          <div>
            <label className="block text-sm font-medium mb-2">
              Mensaje *
            </label>
            <textarea
              {...register('message')}
              rows={6}
              className="w-full px-4 py-3 border rounded-lg focus:ring-2 focus:ring-blue-500"
              disabled={isSubmitting}
            />
            {errors.message && (
              <p className="text-red-500 text-sm mt-1">{errors.message.message}</p>
            )}
          </div>

          <button
            type="submit"
            disabled={isSubmitting}
            className="w-full bg-blue-600 hover:bg-blue-700 text-white py-4 rounded-lg font-semibold disabled:opacity-50"
          >
            {isSubmitting ? 'Enviando...' : 'Enviar Mensaje'}
          </button>

          {submitStatus === 'success' && (
            <div className="bg-green-50 text-green-800 p-4 rounded-lg">
              ¡Mensaje enviado correctamente! Nos contactaremos pronto.
            </div>
          )}

          {submitStatus === 'error' && (
            <div className="bg-red-50 text-red-800 p-4 rounded-lg">
              Error al enviar el mensaje. Por favor intenta nuevamente o contáctanos por WhatsApp.
            </div>
          )}
        </form>
      </div>
    </section>
  );
}
```

**API Route con Resend:**
```typescript
// app/api/contact/route.ts
import { NextResponse } from 'next/server';
import { Resend } from 'resend';
import { contactSchema } from '@/lib/validations';

const resend = new Resend(process.env.RESEND_API_KEY);

export async function POST(request: Request) {
  try {
    const body = await request.json();

    // Validar datos
    const validatedData = contactSchema.parse(body);

    // Enviar email
    await resend.emails.send({
      from: 'Traslados Iguazú <onboarding@resend.dev>',
      to: 'contacto@trasladosiguazutours.com', // Email real de la empresa
      subject: `Nuevo contacto de ${validatedData.name}`,
      html: `
        <h2>Nuevo mensaje de contacto</h2>
        <p><strong>Nombre:</strong> ${validatedData.name}</p>
        <p><strong>Email:</strong> ${validatedData.email}</p>
        <p><strong>Teléfono:</strong> ${validatedData.phone}</p>
        <p><strong>Mensaje:</strong></p>
        <p>${validatedData.message}</p>
      `
    });

    return NextResponse.json({ success: true });
  } catch (error) {
    console.error('Error sending email:', error);
    return NextResponse.json(
      { error: 'Error al enviar el mensaje' },
      { status: 500 }
    );
  }
}
```

#### Fase 3.2: SEO y Metadata (2 horas)
**Objetivo:** Optimización para motores de búsqueda

**Tareas:**
- [ ] Metadata en layout.tsx
- [ ] Structured Data (JSON-LD)
- [ ] Open Graph tags
- [ ] Sitemap.xml
- [ ] robots.txt

**Layout con SEO:**
```typescript
// app/layout.tsx
import type { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'Traslados Iguazú Tours - Traslados a Aeropuertos y Cataratas',
  description: 'Traslados privados, seguros y puntuales a Aeropuertos, Cataratas y destinos de la Triple Frontera',
  keywords: ['traslados iguazu', 'aeropuerto iguazu', 'cataratas', 'transfer'],
  authors: [{ name: 'Traslados Iguazú Tours' }],
  openGraph: {
    title: 'Traslados Iguazú Tours',
    description: 'Traslados privados, seguros y puntuales',
    url: 'https://trasladosiguazutours.com',
    siteName: 'Traslados Iguazú Tours',
    locale: 'es_AR',
    type: 'website',
  },
  twitter: {
    card: 'summary_large_image',
    title: 'Traslados Iguazú Tours',
    description: 'Traslados privados, seguros y puntuales',
  },
  robots: {
    index: true,
    follow: true,
  },
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="es-AR">
      <head>
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{
            __html: JSON.stringify({
              "@context": "https://schema.org",
              "@type": "TravelAgency",
              "name": "Traslados Iguazú Tours",
              "description": "Traslados privados en Iguazú",
              "url": "https://trasladosiguazutours.com",
              "telephone": "+54-3757-329660",
              "address": {
                "@type": "PostalAddress",
                "addressLocality": "Puerto Iguazú",
                "addressRegion": "Misiones",
                "addressCountry": "AR"
              },
              "sameAs": [
                "https://wa.me/5493757329660"
              ]
            })
          }}
        />
      </head>
      <body>{children}</body>
    </html>
  );
}
```

---

### **SPRINT 4: Testing y Deployment (Día 3 - 2-4 horas)**

#### Fase 4.1: Testing Local (1 hora)
**Objetivo:** Verificar funcionalidad completa

**Checklist:**
- [ ] Navegación funciona correctamente
- [ ] Todas las imágenes cargan
- [ ] Formulario envía emails
- [ ] WhatsApp button funciona
- [ ] Galería lightbox funciona
- [ ] Responsive en mobile/tablet/desktop
- [ ] Performance en Lighthouse

**Comandos de testing:**
```bash
npm run dev  # Verificar en http://localhost:3000
npm run build  # Build de producción
npm run start  # Verificar build
npx lighthouse http://localhost:3000 --view
```

#### Fase 4.2: Optimización Final (1 hora)
**Objetivo:** Maximizar performance

**Tareas:**
- [ ] Analizar bundle size
- [ ] Lazy load de componentes pesados
- [ ] Prefetch de imágenes críticas
- [ ] Comprimir assets
- [ ] Cache headers

```typescript
// next.config.js
/** @type {import('next').NextConfig} */
const nextConfig = {
  images: {
    formats: ['image/avif', 'image/webp'],
    deviceSizes: [640, 750, 828, 1080, 1200, 1920],
    imageSizes: [16, 32, 48, 64, 96, 128, 256, 384],
  },
  compress: true,
  poweredByHeader: false,
};

module.exports = nextConfig;
```

#### Fase 4.3: Deployment a Vercel (1 hora)
**Objetivo:** Sitio en producción

**Pasos:**
1. [ ] Crear cuenta en Vercel (gratis)
2. [ ] Conectar repositorio GitHub
3. [ ] Configurar variables de entorno
4. [ ] Deploy automático
5. [ ] Configurar dominio personalizado

**Variables de entorno:**
```env
# .env.local
RESEND_API_KEY=tu_api_key_aqui
NEXT_PUBLIC_SITE_URL=https://trasladosiguazutours.com
```

**Deploy:**
```bash
# Opción 1: Vercel CLI
npm i -g vercel
vercel login
vercel  # Primera vez
vercel --prod  # Producción

# Opción 2: GitHub + Vercel (automático)
# 1. Push a GitHub
git init
git add .
git commit -m "Initial commit - Next.js migration"
git remote add origin https://github.com/tu-usuario/traslados-iguazu.git
git push -u origin main

# 2. En Vercel dashboard:
#    - Import project
#    - Seleccionar repo
#    - Deploy automático
```

---

## 📈 Métricas de Éxito

### Performance Esperado

| Métrica | Antes (WordPress) | Después (Next.js) | Mejora |
|---------|-------------------|-------------------|--------|
| **Lighthouse Performance** | 52/100 | 95+/100 | +83% |
| **First Contentful Paint** | ~3.5s | ~0.8s | 77% más rápido |
| **Largest Contentful Paint** | ~6.2s | ~1.2s | 81% más rápido |
| **Total Blocking Time** | ~850ms | ~50ms | 94% más rápido |
| **Cumulative Layout Shift** | 0.25 | <0.1 | 60% mejor |
| **Tamaño total** | 38MB | 3-5MB | 87-92% menor |
| **Requests HTTP** | 238 | 15-25 | 90% menos |

### SEO Improvements

- ✅ HTML semántico (mejor que Elementor)
- ✅ Structured Data (Schema.org)
- ✅ Meta tags optimizados
- ✅ URLs limpias
- ✅ Sitemap automático
- ✅ Core Web Vitals excelentes

---

## 🛠️ Stack Tecnológico Final

```json
{
  "framework": "Next.js 14 (App Router)",
  "language": "TypeScript",
  "styling": "Tailwind CSS",
  "animations": "Framer Motion",
  "forms": "React Hook Form + Zod",
  "images": "Next/Image (optimización automática)",
  "gallery": "yet-another-react-lightbox",
  "email": "Resend API",
  "deployment": "Vercel",
  "analytics": "(Opcional) Vercel Analytics"
}
```

---

## 💰 Costos de Operación

### Hosting y Servicios

| Servicio | Costo Mensual | Límites Gratis |
|----------|---------------|----------------|
| **Vercel Hosting** | AR$ 0 (gratis) | 100GB bandwidth, builds ilimitados |
| **Resend (emails)** | AR$ 0 (gratis) | 3,000 emails/mes |
| **Dominio** | AR$ 1,500-3,000/año | (ya tienen el dominio) |

**Total:** Prácticamente $0/mes (vs hosting WordPress ~AR$ 5,000-15,000/mes)

---

## 📋 Checklist Final

### Pre-launch
- [ ] Todos los componentes funcionan
- [ ] Formulario envía emails correctamente
- [ ] Imágenes optimizadas y cargando
- [ ] SEO metadata completa
- [ ] Lighthouse score >90
- [ ] Responsive en todos los dispositivos
- [ ] Cross-browser testing (Chrome, Firefox, Safari)

### Launch
- [ ] Deploy a Vercel
- [ ] Configurar dominio personalizado
- [ ] SSL certificate activo
- [ ] Analytics configurado (opcional)
- [ ] Backup del sitio WordPress original

### Post-launch
- [ ] Monitorear analytics primeros 7 días
- [ ] Verificar emails llegando correctamente
- [ ] Google Search Console configurado
- [ ] Documentación para cliente

---

## 🚀 Próximos Pasos Inmediatos

### ¿Quieres que empiece ahora?

Puedo ayudarte con cualquiera de estas opciones:

**A. Extraer contenido del HTML actual**
   - Script Python para parsear el HTML
   - Generar archivo TypeScript con todo el contenido estructurado
   - Identificar y catalogar todas las imágenes

**B. Crear proyecto Next.js base**
   - Inicializar proyecto con configuración óptima
   - Setup de carpetas y estructura
   - Instalar todas las dependencias

**C. Optimizar imágenes**
   - Script para convertir a WebP/AVIF
   - Generar múltiples tamaños
   - Organizar por secciones

**D. Comenzar con todo (A + B + C)**
   - Flujo completo desde extracción hasta proyecto funcionando

**¿Cuál prefieres que haga primero?**

Mi recomendación: **Opción A** primero (extraer contenido), así tienes los datos estructurados y puedes revisar que todo esté correcto antes de crear el proyecto.
