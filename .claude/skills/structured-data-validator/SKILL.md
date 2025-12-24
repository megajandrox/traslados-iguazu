---
name: structured-data-validator
description: Valida implementación de datos estructurados incluyendo Schema.org markup, JSON-LD, microdata, y RDFa. Verifica schemas comunes como Organization, Product, Article, BreadcrumbList. Usa este skill cuando implementes o depures rich snippets y structured data.
allowed-tools: [WebFetch, Grep]
---

# Structured Data Validator

## Propósito

Este skill valida la implementación de datos estructurados (structured data) en sitios web, verificando el correcto uso de Schema.org vocabulary para mejorar rich snippets en resultados de búsqueda y ayudar a los motores de búsqueda a entender mejor el contenido.

## Instrucciones

### 1. Detección de JSON-LD

JSON-LD es el formato recomendado por Google. Buscar en el HTML:

**Localización:**
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "...",
  ...
}
</script>
```

**Verificaciones:**
- Presencia de scripts con `type="application/ld+json"`
- Ubicación (preferiblemente en `<head>`)
- Cantidad de bloques JSON-LD

**Para cada bloque:**
1. Extraer el contenido JSON
2. Validar sintaxis JSON (debe ser válido)
3. Verificar `@context` (debe ser "https://schema.org" o similar)
4. Identificar `@type` (tipo de schema)
5. Validar propiedades requeridas para ese tipo

### 2. Detección de Microdata

Microdata embebe structured data en elementos HTML:

**Atributos a buscar:**
- `itemscope` - Define el inicio de un item
- `itemtype` - Define el tipo de schema (URL a schema.org)
- `itemprop` - Define propiedades del item
- `itemid` - ID único del item (opcional)
- `itemref` - Referencia a propiedades fuera del scope (raro)

**Ejemplo:**
```html
<div itemscope itemtype="https://schema.org/Product">
  <span itemprop="name">Product Name</span>
  <span itemprop="price">$99.99</span>
</div>
```

**Verificaciones:**
- Contar elementos con `itemscope`
- Verificar que cada `itemscope` tenga `itemtype`
- Listar todos los `@type` encontrados
- Verificar jerarquía (items anidados)

### 3. Detección de RDFa

RDFa es menos común pero aún usado:

**Atributos a buscar:**
- `vocab` - Define el vocabulario
- `typeof` - Tipo de entidad
- `property` - Propiedades

**Ejemplo:**
```html
<div vocab="https://schema.org/" typeof="Product">
  <span property="name">Product Name</span>
</div>
```

### 4. Validación de Schema Types Comunes

Para cada schema detectado, validar propiedades según el tipo:

#### Organization

**Propiedades requeridas:**
- `name` (requerido)
- `url` (recomendado)

**Propiedades opcionales importantes:**
- `logo` (recomendado para knowledge panel)
- `address` (PostalAddress)
- `contactPoint` (ContactPoint)
- `sameAs` (social media profiles)

**Ejemplo completo:**
```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Company Name",
  "url": "https://example.com",
  "logo": "https://example.com/logo.png",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "123 Main St",
    "addressLocality": "City",
    "addressRegion": "State",
    "postalCode": "12345",
    "addressCountry": "US"
  },
  "contactPoint": {
    "@type": "ContactPoint",
    "telephone": "+1-555-555-5555",
    "contactType": "customer service"
  },
  "sameAs": [
    "https://facebook.com/page",
    "https://twitter.com/handle"
  ]
}
```

#### Product

**Propiedades requeridas:**
- `name`
- `image`
- `description`
- `offers` (con price, priceCurrency, availability)

**Propiedades opcionales:**
- `brand`
- `aggregateRating`
- `review`
- `sku`, `gtin`, `mpn`

#### Article / NewsArticle / BlogPosting

**Propiedades requeridas:**
- `headline`
- `author`
- `datePublished`
- `image`

**Propiedades recomendadas:**
- `dateModified`
- `publisher` (con logo)
- `mainEntityOfPage`

#### LocalBusiness

**Propiedades requeridas:**
- `name`
- `address` (PostalAddress completa)

**Propiedades importantes:**
- `geo` (GeoCoordinates)
- `telephone`
- `openingHours`
- `priceRange`

#### BreadcrumbList

**Propiedades requeridas:**
- `itemListElement` (array de ListItem)
- Cada ListItem debe tener: `position`, `name`, `item` (URL)

**Ejemplo:**
```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{
    "@type": "ListItem",
    "position": 1,
    "name": "Home",
    "item": "https://example.com"
  }, {
    "@type": "ListItem",
    "position": 2,
    "name": "Category",
    "item": "https://example.com/category"
  }]
}
```

#### Review / AggregateRating

**Propiedades requeridas para Review:**
- `reviewRating` (Rating object)
- `author`
- `reviewBody` o `name`

**Para AggregateRating:**
- `ratingValue`
- `reviewCount` o `ratingCount`

#### FAQ Page

**Propiedades requeridas:**
- `mainEntity` (array de Question)
- Cada Question debe tener: `name`, `acceptedAnswer`

#### Website

**Para sitelinks searchbox:**
- `potentialAction` (SearchAction con target template)

### 5. Validación de Propiedades Anidadas

Schemas complejos tienen objetos anidados:

**Verificar:**
- PostalAddress tiene propiedades completas
- Person/Organization como author tiene info suficiente
- ImageObject tiene url
- Offer tiene precio y disponibilidad

### 6. Detección de Errores Comunes

**Errores de sintaxis:**
- JSON-LD con JSON inválido
- Comillas faltantes
- Comas extras o faltantes

**Errores semánticos:**
- Propiedades requeridas faltantes
- Valores inválidos (ej: price como string sin moneda)
- URLs mal formadas
- Fechas en formato incorrecto (debe ser ISO 8601)

**Warnings:**
- Propiedades recomendadas faltantes
- Schemas incompletos
- Uso de tipos deprecados

### 7. Detección de Schema Múltiples

Una página puede tener múltiples schemas:

**Verificar:**
- No hay conflictos entre schemas
- Schemas están correctamente relacionados (ej: Article con author Organization)
- No hay duplicación innecesaria

### 8. Validación de Valores

**URLs:**
- Deben ser absolutas
- Deben usar HTTPS cuando posible

**Fechas:**
- Formato ISO 8601 (YYYY-MM-DD o YYYY-MM-DDTHH:MM:SS)

**Números:**
- Price debe ser número o string numérico
- Ratings deben estar en el rango válido (ej: 1-5)

**Enumeraciones:**
- Valores deben ser de la lista válida (ej: availability: "InStock", "OutOfStock", etc.)

## Output Format

```markdown
# Validación de Datos Estructurados
**URL:** [URL]
**Fecha:** [Fecha]

## Resumen

**Formatos detectados:**
- JSON-LD: ✅ [N] bloques
- Microdata: ✅ / ❌
- RDFa: ✅ / ❌

**Schemas encontrados:** [N]
**Errores:** [N]
**Warnings:** [N]

**Score General:** [X]/100

---

## 1. JSON-LD Blocks

### Block 1: Organization
```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Example Company",
  ...
}
```

**Validación:**
- ✅ Sintaxis JSON válida
- ✅ @context correcto
- ✅ @type: Organization
- ✅ Propiedades requeridas presentes
- ⚠️ Falta logo (recomendado)
- ❌ Falta address

**Propiedades:**
| Propiedad | Estado | Valor |
|-----------|--------|-------|
| name | ✅ Requerido | "Example Company" |
| url | ✅ Recomendado | "https://..." |
| logo | ⚠️ Falta | - |
| address | ❌ Falta | - |

**Score:** 75/100

---

### Block 2: [Tipo]
[Similar format para cada bloque]

---

## 2. Microdata

**Elementos encontrados:** [N]

### Item 1: Product
**HTML:**
```html
<div itemscope itemtype="https://schema.org/Product">
  <span itemprop="name">Product Name</span>
  ...
</div>
```

**Propiedades detectadas:**
- name: ✅
- image: ❌ Falta
- description: ✅
- offers: ⚠️ Incompleto

**Problemas:**
- Falta imagen (requerida para rich snippets)
- Offer sin precio

---

## 3. RDFa

**Estado:** ❌ No se encontró RDFa

---

## 4. Validación por Schema Type

### Organization Schemas: [N]

| ID | Nombre | Score | Problemas |
|----|--------|-------|-----------|
| 1 | Company | 75/100 | Falta logo, address |

### Product Schemas: [N]

| ID | Nombre | Score | Problemas |
|----|--------|-------|-----------|
| 1 | Product A | 60/100 | Sin imagen, precio incompleto |

### Article Schemas: [N]

[Similar table]

---

## 5. Errores Críticos

### 🔴 Errores que impiden rich snippets

1. **Product sin imagen**
   - Ubicación: Block 3 (JSON-LD)
   - Problema: Propiedad requerida "image" faltante
   - Solución:
   ```json
   "image": "https://example.com/product.jpg"
   ```

2. **Article sin publisher.logo**
   - Ubicación: Block 1 (JSON-LD)
   - Problema: Google requiere logo del publisher
   - Solución:
   ```json
   "publisher": {
     "@type": "Organization",
     "name": "Publisher Name",
     "logo": {
       "@type": "ImageObject",
       "url": "https://example.com/logo.png"
     }
   }
   ```

---

## 6. Warnings

### ⚠️ Propiedades recomendadas faltantes

1. **Organization sin sameAs**
   - Beneficio: Mejora knowledge panel
   - Solución: Agregar links a redes sociales

2. **Product sin brand**
   - Beneficio: Mejor presentación en resultados
   - Solución:
   ```json
   "brand": {
     "@type": "Brand",
     "name": "Brand Name"
   }
   ```

---

## 7. Oportunidades de Mejora

### Schemas no implementados (recomendados)

- [ ] **BreadcrumbList** - Mejora navegación en SERPs
- [ ] **Website con SearchAction** - Habilita sitelinks searchbox
- [ ] **FAQPage** - Rich results para preguntas frecuentes
- [ ] **HowTo** - Rich results para tutoriales
- [ ] **VideoObject** - Rich results para videos

### Schemas parciales que pueden completarse

1. **Organization** - Agregar:
   - Dirección completa (PostalAddress)
   - Punto de contacto (ContactPoint)
   - Logo de alta calidad
   - Links a redes sociales (sameAs)

2. **Product** - Agregar:
   - Reseñas (Review)
   - Rating agregado (AggregateRating)
   - Disponibilidad exacta
   - SKU/GTIN

---

## 8. Validación de Valores

### URLs

- ✅ Todas las URLs son absolutas
- ⚠️ [N] URLs usan HTTP en lugar de HTTPS
- ❌ [N] URLs mal formadas

### Fechas

- ✅ Formato ISO 8601 correcto
- ❌ Fecha en formato incorrecto: "12/31/2024" (debe ser "2024-12-31")

### Precios

- ✅ Precios con moneda especificada
- ❌ Precio como string: "$99.99" (debe ser número: 99.99)

---

## 9. Testing Tools Recommendations

Para validación adicional, usar:

1. **Google Rich Results Test**
   - URL: https://search.google.com/test/rich-results
   - Verifica elegibilidad para rich snippets de Google

2. **Schema Markup Validator**
   - URL: https://validator.schema.org/
   - Validación oficial de Schema.org

3. **Google Search Console**
   - Monitoreo de rich results en producción
   - Reportes de errores

---

## 10. Checklist de Implementación

### Básico
- [ ] JSON-LD implementado (formato recomendado)
- [ ] @context apunta a schema.org
- [ ] @type correcto para el contenido
- [ ] Propiedades requeridas presentes

### Intermedio
- [ ] Organization schema para la empresa
- [ ] BreadcrumbList para navegación
- [ ] WebSite schema con SearchAction
- [ ] Schemas específicos por tipo de página (Product, Article, etc.)

### Avanzado
- [ ] AggregateRating para productos/servicios
- [ ] FAQPage para páginas de preguntas
- [ ] HowTo para tutoriales
- [ ] VideoObject para contenido multimedia
- [ ] Schemas anidados correctamente estructurados

---

## Schemas por Tipo de Sitio

### E-commerce
- ✅ Organization
- ✅ Product (con Offer, AggregateRating)
- ✅ BreadcrumbList
- [ ] Review
- [ ] WebSite

### Blog/Noticias
- ✅ Organization
- ✅ Article/BlogPosting
- ✅ BreadcrumbList
- [ ] Author (Person)
- [ ] WebSite

### Local Business
- ✅ LocalBusiness
- [ ] PostalAddress completa
- [ ] GeoCoordinates
- [ ] OpeningHoursSpecification
- [ ] AggregateRating

### Corporativo
- ✅ Organization
- [ ] ContactPoint
- [ ] PostalAddress
- [ ] WebSite
- [ ] BreadcrumbList

---

## Score Detallado

| Criterio | Score | Peso |
|----------|-------|------|
| Implementación correcta | [X]/30 | 30% |
| Propiedades requeridas | [X]/25 | 25% |
| Propiedades recomendadas | [X]/20 | 20% |
| Validación de valores | [X]/15 | 15% |
| Schemas avanzados | [X]/10 | 10% |

**Score Total:** [X]/100

---

## Impacto en Rich Snippets

**Schemas listos para rich snippets:** [N]/[Total]

**Tipos de rich results habilitados:**
- ✅ Organization knowledge panel
- ❌ Product rich snippets (requiere correcciones)
- ⚠️ Article snippets (parcialmente listo)
- ❌ FAQ accordion (no implementado)

**Potencial de mejora en CTR:** [Estimación basada en schemas]
```

## Ejemplos de Uso

### Ejemplo 1: Validación Completa
```
Usuario: Valida los datos estructurados de https://www.ejemplo.com
```

### Ejemplo 2: Verificación de Producto
```
Usuario: Verifica si los schemas de productos están correctos para rich snippets
```

### Ejemplo 3: Implementación Nueva
```
Usuario: Voy a implementar Schema.org en mi sitio, ¿qué schemas debería usar?
```

## Consideraciones Importantes

### Priorización de Schemas

1. **Esenciales (implementar primero):**
   - Organization (todo sitio)
   - BreadcrumbList (navegación)
   - Tipo específico de contenido (Product, Article, etc.)

2. **Recomendados (alto impacto):**
   - WebSite con SearchAction
   - AggregateRating (si aplica)
   - FAQPage (si tienes FAQ)

3. **Opcionales (valor agregado):**
   - HowTo
   - VideoObject
   - Event
   - Recipe

### JSON-LD vs Microdata vs RDFa

**JSON-LD (Recomendado):**
- ✅ Formato preferido por Google
- ✅ Más fácil de mantener
- ✅ No interfiere con HTML
- ✅ Más fácil de generar dinámicamente

**Microdata:**
- ⚠️ Más verboso
- ⚠️ Mezclado con HTML
- ✅ Soportado por Google
- ⚠️ Más difícil de mantener

**RDFa:**
- ⚠️ Menos común
- ⚠️ Curva de aprendizaje mayor
- ✅ Soportado
- ❌ No recomendado para nuevas implementaciones

### Limitaciones

Este skill puede:
- Detectar presencia de structured data
- Validar sintaxis básica
- Verificar propiedades comunes
- Sugerir mejoras

Este skill NO puede:
- Testear con el crawler real de Google
- Verificar si los snippets aparecerán en producción
- Validar datos dinámicos (requiere ejecución JS)
- Acceder a Search Console data

### Recursos Adicionales

- Schema.org documentation: https://schema.org/
- Google Search Central: https://developers.google.com/search/docs/appearance/structured-data
- JSON-LD Playground: https://json-ld.org/playground/
