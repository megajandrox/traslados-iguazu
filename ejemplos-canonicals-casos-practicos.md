# Ejemplos Prácticos de Canonical URLs
## Casos Correctos, Incorrectos y Cómo Corregirlos

**Guía completa con ejemplos del mundo real**

---

## Índice

1. [Canonical Ausente (Caso más común)](#1-canonical-ausente)
2. [URL Relativa vs Absoluta](#2-url-relativa-vs-absoluta)
3. [Protocolo HTTP vs HTTPS](#3-protocolo-http-vs-https)
4. [WWW vs Non-WWW](#4-www-vs-non-www)
5. [Trailing Slash Inconsistente](#5-trailing-slash-inconsistente)
6. [Parámetros de Tracking](#6-parámetros-de-tracking)
7. [Múltiples Canonical Tags](#7-múltiples-canonical-tags)
8. [Canonical Fuera del Head](#8-canonical-fuera-del-head)
9. [Canonical Chain (Cadena)](#9-canonical-chain-cadena)
10. [Canonical Loop (Bucle)](#10-canonical-loop-bucle)
11. [Canonical vs og:url Inconsistentes](#11-canonical-vs-ogurl-inconsistentes)
12. [Paginación Incorrecta](#12-paginación-incorrecta)
13. [Productos con Variantes](#13-productos-con-variantes)
14. [Páginas de Filtros/Búsqueda](#14-páginas-de-filtrosbúsqueda)
15. [Cross-domain Canonical](#15-cross-domain-canonical)

---

## 1. Canonical Ausente

### ❌ Caso Incorrecto

**Situación:** Página sin canonical tag

```html
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Traslados Iguazú Tours</title>
  <!-- NO HAY CANONICAL TAG -->
</head>
<body>
  <h1>Bienvenido a Traslados Iguazú</h1>
</body>
</html>
```

**Problema:**
- La página está accesible en múltiples URLs:
  ```
  https://trasladosiguazutours.com/
  https://www.trasladosiguazutours.com/
  http://trasladosiguazutours.com/
  https://trasladosiguazutours.com
  https://trasladosiguazutours.com/?ref=facebook
  https://trasladosiguazutours.com/?utm_source=google
  ```

**Consecuencias:**
- Google puede indexar TODAS estas versiones como páginas separadas
- El PageRank se fragmenta entre las 6+ versiones
- Métricas de Analytics muestran 6 páginas diferentes
- Backlinks se distribuyen entre diferentes URLs
- Posible penalización por contenido duplicado

### ✅ Caso Correcto

```html
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Traslados Iguazú Tours</title>

  <!-- ✅ CANONICAL TAG PRESENTE -->
  <link rel="canonical" href="https://trasladosiguazutours.com/">

  <!-- ✅ CONSISTENTE CON OG:URL -->
  <meta property="og:url" content="https://trasladosiguazutours.com/">
</head>
<body>
  <h1>Bienvenido a Traslados Iguazú</h1>
</body>
</html>
```

**Beneficios:**
- Todas las variantes apuntan a la misma URL canónica
- Google consolida señales de ranking
- Métricas unificadas
- Control sobre qué URL aparece en SERPs

**Por qué funciona:**
El canonical tag indica a Google: "No importa cómo el usuario llegó a esta página (con/sin www, con/sin parámetros), la versión oficial es `https://trasladosiguazutours.com/`"

---

## 2. URL Relativa vs Absoluta

### ❌ Caso Incorrecto

```html
<!-- ❌ URL RELATIVA -->
<link rel="canonical" href="/">
```

**Problemas:**
1. **Resolución incorrecta en subdominios:**
   ```
   En: https://blog.trasladosiguazutours.com/articulo
   Canonical relativo "/" resuelve a: https://blog.trasladosiguazutours.com/
   Cuando probablemente querías: https://trasladosiguazutours.com/
   ```

2. **Problemas con protocolos:**
   ```
   Si la página se sirve via HTTP y HTTPS,
   "/" no especifica cuál protocolo usar
   ```

3. **Problemas con RSS/AMP/Sindicación:**
   ```
   Contenido sindicado en otro sitio resuelve
   la URL relativa al dominio del sindicador
   ```

### ✅ Caso Correcto

```html
<!-- ✅ URL ABSOLUTA -->
<link rel="canonical" href="https://trasladosiguazutours.com/">
```

**Por qué es correcto:**
- **No ambiguo:** Especifica protocolo, dominio y path completo
- **Funciona en cualquier contexto:** RSS, AMP, sindicación
- **Recomendación oficial de Google:** Siempre usar URLs absolutas

### Otros ejemplos INCORRECTOS:

```html
<!-- ❌ Path relativo -->
<link rel="canonical" href="servicios/traslados-aeropuerto">

<!-- ❌ Path relativo con ./ -->
<link rel="canonical" href="./contacto">

<!-- ❌ Path relativo con ../ -->
<link rel="canonical" href="../index.html">

<!-- ❌ Solo dominio sin protocolo -->
<link rel="canonical" href="//trasladosiguazutours.com/">

<!-- ❌ Protocolo relativo -->
<link rel="canonical" href="//www.trasladosiguazutours.com/servicios">
```

### ✅ Todas deberían ser:

```html
<!-- ✅ ABSOLUTA - Protocolo + Dominio + Path -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios/traslados-aeropuerto">

<!-- ✅ ABSOLUTA -->
<link rel="canonical" href="https://trasladosiguazutours.com/contacto">

<!-- ✅ ABSOLUTA -->
<link rel="canonical" href="https://trasladosiguazutours.com/">

<!-- ✅ ABSOLUTA con HTTPS explícito -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios">
```

---

## 3. Protocolo HTTP vs HTTPS

### ❌ Caso Incorrecto #1: Página HTTPS → Canonical HTTP

```html
<!-- Página servida en HTTPS -->
<!-- URL del navegador: https://trasladosiguazutours.com/servicios -->

<!DOCTYPE html>
<html>
<head>
  <!-- ❌ CANONICAL APUNTA A HTTP -->
  <link rel="canonical" href="http://trasladosiguazutours.com/servicios">
</head>
```

**Problema CRÍTICO:**
- Estás diciendo a Google que la versión HTTP es la canónica
- Contradice el uso de HTTPS en la página actual
- Google puede desindexar la versión HTTPS
- Pérdida del beneficio de ranking de HTTPS
- Advertencias de seguridad en navegadores

**Cómo se ve en Google Search Console:**
```
URL inspeccionada: https://trasladosiguazutours.com/servicios
Canonical declarado por el usuario: http://trasladosiguazutours.com/servicios
Canonical seleccionado por Google: http://trasladosiguazutours.com/servicios

⚠️ Advertencia: Canonical HTTP desde página HTTPS
```

### ✅ Corrección:

```html
<!-- Página servida en HTTPS -->
<!DOCTYPE html>
<html>
<head>
  <!-- ✅ CANONICAL TAMBIÉN HTTPS -->
  <link rel="canonical" href="https://trasladosiguazutours.com/servicios">
</head>
```

**Además, implementar redirección 301:**

```apache
# .htaccess - Forzar HTTPS
RewriteEngine On
RewriteCond %{HTTPS} off
RewriteRule ^(.*)$ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
```

**Por qué funciona:**
- Consistencia entre protocolo de la página y canonical
- Aprovecha beneficios de ranking de HTTPS
- Evita advertencias de seguridad

---

### ❌ Caso Incorrecto #2: Página HTTP → Canonical HTTPS (sin redirección)

```html
<!-- Página servida en HTTP -->
<!-- URL: http://trasladosiguazutours.com/ -->

<!DOCTYPE html>
<html>
<head>
  <!-- ⚠️ Canonical apunta a HTTPS pero página es HTTP -->
  <link rel="canonical" href="https://trasladosiguazutours.com/">
</head>
```

**Problema:**
- La página es accesible en HTTP (insegura)
- Canonical apunta a HTTPS
- **Solución parcial pero incompleta**
- Usuarios en HTTP no son redirigidos a HTTPS
- Doble indexación posible

### ✅ Corrección Completa:

**1. Implementar redirección 301 HTTP → HTTPS:**

```apache
# .htaccess
RewriteEngine On
RewriteCond %{HTTPS} off
RewriteRule ^(.*)$ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
```

**2. Canonical en versión HTTPS:**

```html
<!-- Página ahora SOLO accesible en HTTPS -->
<!DOCTYPE html>
<html>
<head>
  <!-- ✅ Canonical HTTPS -->
  <link rel="canonical" href="https://trasladosiguazutours.com/">
</head>
```

**Resultado:**
```
Usuario visita: http://trasladosiguazutours.com/
     ↓ (301 redirect)
Redirigido a: https://trasladosiguazutours.com/
     ↓
Canonical tag: https://trasladosiguazutours.com/ ✅
```

---

## 4. WWW vs Non-WWW

### ❌ Caso Incorrecto: Inconsistencia

**Escenario 1: Página sin WWW → Canonical con WWW**

```html
<!-- URL del navegador: https://trasladosiguazutours.com/contacto -->

<!DOCTYPE html>
<html>
<head>
  <!-- ❌ Canonical apunta a versión con WWW -->
  <link rel="canonical" href="https://www.trasladosiguazutours.com/contacto">
</head>
```

**Escenario 2: Página con WWW → Canonical sin WWW**

```html
<!-- URL del navegador: https://www.trasladosiguazutours.com/contacto -->

<!DOCTYPE html>
<html>
<head>
  <!-- ❌ Canonical apunta a versión sin WWW -->
  <link rel="canonical" href="https://trasladosiguazutours.com/contacto">
</head>
```

**Problemas con ambos escenarios:**
- Confusión para Google sobre cuál es la versión preferida
- Si ambas versiones son accesibles → contenido duplicado
- Backlinks fragmentados entre www y non-www
- Brand inconsistency (usuarios ven diferentes URLs)

### ✅ Corrección: Elegir UNA versión y mantenerla

**Opción A: Sin WWW (Recomendado - más moderno)**

**1. Configurar redirección 301:**

```apache
# .htaccess - Force non-www
RewriteEngine On
RewriteCond %{HTTP_HOST} ^www\.trasladosiguazutours\.com [NC]
RewriteRule ^(.*)$ https://trasladosiguazutours.com/$1 [L,R=301]
```

**2. Canonical en todas las páginas:**

```html
<!-- Homepage -->
<link rel="canonical" href="https://trasladosiguazutours.com/">

<!-- Página de servicios -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios">

<!-- Página de contacto -->
<link rel="canonical" href="https://trasladosiguazutours.com/contacto">
```

**Resultado:**
```
Usuario visita: https://www.trasladosiguazutours.com/servicios
     ↓ (301 redirect)
Redirigido a: https://trasladosiguazutours.com/servicios
     ↓
Canonical tag: https://trasladosiguazutours.com/servicios ✅
```

---

**Opción B: Con WWW (Tradicional)**

**1. Configurar redirección 301:**

```apache
# .htaccess - Force www
RewriteEngine On
RewriteCond %{HTTP_HOST} ^trasladosiguazutours\.com [NC]
RewriteRule ^(.*)$ https://www.trasladosiguazutours.com/$1 [L,R=301]
```

**2. Canonical en todas las páginas:**

```html
<!-- Homepage -->
<link rel="canonical" href="https://www.trasladosiguazutours.com/">

<!-- Página de servicios -->
<link rel="canonical" href="https://www.trasladosiguazutours.com/servicios">

<!-- Página de contacto -->
<link rel="canonical" href="https://www.trasladosiguazutours.com/contacto">
```

**Regla de oro:**
> **Elige WWW o non-WWW y sé 100% consistente en TODO el sitio**

---

## 5. Trailing Slash Inconsistente

### ❌ Caso Incorrecto: Inconsistencia

**Escenario 1: URL con slash → Canonical sin slash**

```html
<!-- URL del navegador: https://trasladosiguazutours.com/servicios/ -->

<!DOCTYPE html>
<html>
<head>
  <!-- ❌ Canonical SIN trailing slash -->
  <link rel="canonical" href="https://trasladosiguazutours.com/servicios">
</head>
```

**Escenario 2: URL sin slash → Canonical con slash**

```html
<!-- URL del navegador: https://trasladosiguazutours.com/servicios -->

<!DOCTYPE html>
<html>
<head>
  <!-- ❌ Canonical CON trailing slash -->
  <link rel="canonical" href="https://trasladosiguazutours.com/servicios/">
</head>
```

**Problema:**
Google puede tratar estas como 2 URLs diferentes:
```
https://trasladosiguazutours.com/servicios   (sin slash)
https://trasladosiguazutours.com/servicios/  (con slash)
```

**Consecuencias:**
- Contenido duplicado
- PageRank dividido
- Métricas fragmentadas en Analytics

### ✅ Corrección: Consistencia Total

**Decisión a tomar:**
```
Opción A: SIEMPRE con trailing slash
Opción B: SIEMPRE sin trailing slash
```

**Opción A: Con Trailing Slash (Recomendado)**

```apache
# .htaccess - Agregar trailing slash
RewriteEngine On

# Agregar trailing slash a URLs que no lo tienen
# Excepto archivos con extensión (.html, .php, etc)
RewriteCond %{REQUEST_URI} /+[^\.]+$
RewriteRule ^(.+[^/])$ %{REQUEST_URI}/ [R=301,L]
```

```html
<!-- TODAS las páginas con slash -->
<link rel="canonical" href="https://trasladosiguazutours.com/">
<link rel="canonical" href="https://trasladosiguazutours.com/servicios/">
<link rel="canonical" href="https://trasladosiguazutours.com/contacto/">
<link rel="canonical" href="https://trasladosiguazutours.com/traslados-aeropuerto/">
```

---

**Opción B: Sin Trailing Slash**

```apache
# .htaccess - Remover trailing slash
RewriteEngine On

# Remover trailing slash (excepto de la homepage)
RewriteCond %{REQUEST_URI} !^/$
RewriteCond %{REQUEST_URI} (.*)/$
RewriteRule ^(.+)/$ /$1 [R=301,L]
```

```html
<!-- TODAS las páginas sin slash (excepto homepage) -->
<link rel="canonical" href="https://trasladosiguazutours.com/">  <!-- Homepage CON slash -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios">
<link rel="canonical" href="https://trasladosiguazutours.com/contacto">
<link rel="canonical" href="https://trasladosiguazutours.com/traslados-aeropuerto">
```

**Excepción: Homepage**
```html
<!-- ✅ Homepage SIEMPRE con trailing slash -->
<link rel="canonical" href="https://trasladosiguazutours.com/">

<!-- ❌ NUNCA así -->
<link rel="canonical" href="https://trasladosiguazutours.com">
```

**Por qué:** El estándar web especifica que la raíz de un dominio debe tener trailing slash.

---

## 6. Parámetros de Tracking

### ❌ Caso Incorrecto: Canonical con parámetros de tracking

```html
<!-- URL del navegador con tracking:
     https://trasladosiguazutours.com/?utm_source=facebook&utm_campaign=verano -->

<!DOCTYPE html>
<html>
<head>
  <!-- ❌ Canonical INCLUYE los parámetros de tracking -->
  <link rel="canonical" href="https://trasladosiguazutours.com/?utm_source=facebook&utm_campaign=verano">
</head>
```

**Problema GRAVE:**
Cada campaña de marketing crea una URL canónica diferente:
```
/?utm_source=facebook&utm_campaign=verano
/?utm_source=google&utm_campaign=verano
/?utm_source=instagram&utm_campaign=invierno
/?ref=newsletter
/?gclid=ABC123
/?fbclid=XYZ789
```

**Consecuencias:**
- Cientos de versiones "canónicas" de la misma página
- Google indexa todas las variantes
- Fragmentación extrema de PageRank
- Analytics inutilizable (100s de URLs para la misma página)

### ✅ Corrección: Canonical SIEMPRE sin parámetros de tracking

```html
<!-- URL del navegador:
     https://trasladosiguazutours.com/?utm_source=facebook&utm_campaign=verano -->

<!DOCTYPE html>
<html>
<head>
  <!-- ✅ Canonical SIN parámetros de tracking -->
  <link rel="canonical" href="https://trasladosiguazutours.com/">
</head>
```

**Resultado:**
```
Usuario desde Facebook: /?utm_source=facebook → Canonical: /
Usuario desde Google:   /?utm_source=google   → Canonical: /
Usuario desde Email:    /?ref=newsletter      → Canonical: /
```

**Todas apuntan a la misma canonical limpia: `https://trasladosiguazutours.com/`**

---

### Parámetros de Tracking Comunes a REMOVER del Canonical:

```
Parámetros de Google Analytics:
  utm_source
  utm_medium
  utm_campaign
  utm_term
  utm_content

Parámetros de Google Ads:
  gclid
  gclsrc

Parámetros de Facebook:
  fbclid
  fb_action_ids
  fb_source

Parámetros de Referral:
  ref
  source
  referrer

Parámetros de Email:
  mc_cid (Mailchimp)
  mc_eid (Mailchimp)
```

### ⚠️ EXCEPCIÓN: Parámetros que SÍ afectan el contenido

```html
<!-- Parámetro que CAMBIA el contenido mostrado -->
<!-- URL: https://trasladosiguazutours.com/servicios?destino=cataratas -->

<!-- ✅ SI el contenido es diferente según el destino -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios?destino=cataratas">

<!-- ⚠️ PERO mejor solución: URL limpia -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios/cataratas">
```

**Regla:**
```
Parámetro de TRACKING (solo seguimiento) → REMOVER del canonical
Parámetro de CONTENIDO (cambia lo mostrado) → MANTENER en canonical
                                               (o mejor: URL limpia)
```

---

## 7. Múltiples Canonical Tags

### ❌ Caso Incorrecto: Más de un canonical tag

```html
<!DOCTYPE html>
<html>
<head>
  <!-- ❌ DOS canonical tags -->
  <link rel="canonical" href="https://trasladosiguazutours.com/servicios">
  <link rel="canonical" href="https://trasladosiguazutours.com/">
</head>
```

**Problema CRÍTICO:**
- **Google ignora TODOS los canonical tags** cuando hay múltiples
- Es como no tener canonical
- Comportamiento impredecible

**Cómo sucede esto:**
1. **Plugin + Código manual:**
   ```
   Plugin SEO agrega: <link rel="canonical" href="...">
   Desarrollador agrega manualmente: <link rel="canonical" href="...">
   ```

2. **Tema + Plugin:**
   ```
   WordPress theme agrega canonical
   Plugin Yoast también agrega canonical
   ```

3. **Header + Footer:**
   ```
   Canonical en header.php
   Canonical en footer.php (error)
   ```

### ✅ Corrección: UN SOLO canonical tag

```html
<!DOCTYPE html>
<html>
<head>
  <!-- ✅ UN SOLO canonical -->
  <link rel="canonical" href="https://trasladosiguazutours.com/servicios">
</head>
```

**Cómo evitarlo:**

**En WordPress:**
```php
// Verificar si ya existe canonical antes de agregar uno
if ( ! has_action('wp_head', 'rel_canonical') ) {
    // Solo agregar si no existe
}
```

**Auditar con View Source:**
```
1. Ctrl+U (view source)
2. Buscar "canonical" (Ctrl+F)
3. Verificar que solo aparece UNA vez
```

---

## 8. Canonical Fuera del Head

### ❌ Caso Incorrecto: Canonical en el body

```html
<!DOCTYPE html>
<html>
<head>
  <title>Traslados Iguazú</title>
</head>
<body>
  <h1>Servicios</h1>

  <!-- ❌ Canonical en el BODY -->
  <link rel="canonical" href="https://trasladosiguazutours.com/servicios">

  <p>Contenido...</p>
</body>
</html>
```

**Problema:**
- **Google puede ignorarlo**
- Especificación HTML dice que `<link>` debe estar en `<head>`
- Comportamiento impredecible entre navegadores

### ✅ Corrección: Canonical en el head

```html
<!DOCTYPE html>
<html>
<head>
  <title>Traslados Iguazú</title>

  <!-- ✅ Canonical en el HEAD -->
  <link rel="canonical" href="https://trasladosiguazutours.com/servicios">
</head>
<body>
  <h1>Servicios</h1>
  <p>Contenido...</p>
</body>
</html>
```

**Posición recomendada en el head:**
```html
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">

  <!-- 1. Canonical - Temprano en el head -->
  <link rel="canonical" href="https://trasladosiguazutours.com/">

  <!-- 2. Title -->
  <title>Traslados Iguazú Tours</title>

  <!-- 3. Meta description -->
  <meta name="description" content="...">

  <!-- 4. Open Graph -->
  <meta property="og:url" content="https://trasladosiguazutours.com/">

  <!-- 5. Resto de head... -->
</head>
```

---

## 9. Canonical Chain (Cadena)

### ❌ Caso Incorrecto: Cadena de canonicals

**Página A:**
```html
<!-- URL: https://trasladosiguazutours.com/servicios-v1 -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios-v2">
```

**Página B:**
```html
<!-- URL: https://trasladosiguazutours.com/servicios-v2 -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios">
```

**Página C:**
```html
<!-- URL: https://trasladosiguazutours.com/servicios -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios">
```

**Problema:**
```
Página A → Canonical a B
         Página B → Canonical a C
                   Página C → Self-reference ✅
```

**Consecuencias:**
- Google puede seguir la cadena, pero no es garantizado
- Señales de ranking diluidas
- Tiempo de crawl desperdiciado
- Google puede elegir URL diferente de la esperada

### ✅ Corrección: Canonical DIRECTO

**Todas las páginas apuntan directamente a la final:**

**Página A:**
```html
<!-- URL: https://trasladosiguazutours.com/servicios-v1 -->
<!-- ✅ Canonical DIRECTO a la página final -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios">
```

**Página B:**
```html
<!-- URL: https://trasladosiguazutours.com/servicios-v2 -->
<!-- ✅ Canonical DIRECTO a la página final -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios">
```

**Página C:**
```html
<!-- URL: https://trasladosiguazutours.com/servicios -->
<!-- ✅ Self-reference -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios">
```

**Resultado:**
```
Página A → Canonical directo a C ✅
Página B → Canonical directo a C ✅
Página C → Self-reference ✅
```

**Mejor aún: Redirección 301**
```apache
# Si las páginas A y B son obsoletas, mejor redirigir
Redirect 301 /servicios-v1 /servicios
Redirect 301 /servicios-v2 /servicios
```

---

## 10. Canonical Loop (Bucle)

### ❌ Caso Incorrecto: Bucle infinito

**Página A:**
```html
<!-- URL: https://trasladosiguazutours.com/traslados -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios">
```

**Página B:**
```html
<!-- URL: https://trasladosiguazutours.com/servicios -->
<link rel="canonical" href="https://trasladosiguazutours.com/traslados">
```

**Problema CRÍTICO:**
```
Página A → Canonical a B
         Página B → Canonical a A
                  Página A → Canonical a B
                           (infinito...)
```

**Consecuencias:**
- **Google ignora ambos canonicals**
- Ambas páginas pueden indexarse
- Comportamiento impredecible
- Señal de error técnico grave al crawler

**Cómo detectar en Google Search Console:**
```
Coverage → Excluded → Duplicate, submitted URL not selected as canonical

URL enviada: https://trasladosiguazutours.com/traslados
Canonical seleccionado por Google: (ninguno o aleatorio)
Problema: Loop detectado
```

### ✅ Corrección: Decidir la canónica y mantenerla

**Opción 1: "Traslados" es duplicado de "Servicios"**

**Página A (variante):**
```html
<!-- URL: https://trasladosiguazutours.com/traslados -->
<!-- ✅ Canonical a la página principal -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios">
```

**Página B (principal):**
```html
<!-- URL: https://trasladosiguazutours.com/servicios -->
<!-- ✅ Self-reference -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios">
```

**Mejor: Redirección 301**
```apache
Redirect 301 /traslados /servicios
```

---

**Opción 2: Son páginas diferentes (contenido único)**

**Página A:**
```html
<!-- URL: https://trasladosiguazutours.com/traslados -->
<!-- ✅ Self-reference (contenido único) -->
<link rel="canonical" href="https://trasladosiguazutours.com/traslados">
```

**Página B:**
```html
<!-- URL: https://trasladosiguazutours.com/servicios -->
<!-- ✅ Self-reference (contenido único) -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios">
```

**Regla de decisión:**
```
SI contenido es duplicado → Una apunta a la otra
SI contenido es único     → Ambas self-reference
```

---

## 11. Canonical vs og:url Inconsistentes

### ❌ Caso Incorrecto: URLs diferentes

```html
<!DOCTYPE html>
<html>
<head>
  <!-- ❌ Canonical apunta a una URL -->
  <link rel="canonical" href="https://trasladosiguazutours.com/servicios">

  <!-- ❌ og:url apunta a otra URL -->
  <meta property="og:url" content="https://www.trasladosiguazutours.com/servicios/">
</head>
```

**Problemas:**
```
Canonical:   https://trasladosiguazutours.com/servicios    (sin www, sin slash)
og:url:      https://www.trasladosiguazutours.com/servicios/  (con www, con slash)
```

**Consecuencias:**
- Señal confusa a Google
- URLs diferentes al compartir en redes sociales
- Métricas fragmentadas
- Backlinks sociales van a URL diferente

**Escenario real:**
```
Usuario comparte en Facebook → og:url usado
Facebook post apunta a: https://www.trasladosiguazutours.com/servicios/

Google indexa como canónica: https://trasladosiguazutours.com/servicios

Resultado: 2 URLs diferentes para la misma página
```

### ✅ Corrección: URLs IDÉNTICAS

```html
<!DOCTYPE html>
<html>
<head>
  <!-- ✅ Canonical -->
  <link rel="canonical" href="https://trasladosiguazutours.com/servicios">

  <!-- ✅ og:url IDÉNTICO -->
  <meta property="og:url" content="https://trasladosiguazutours.com/servicios">

  <!-- ✅ BONUS: twitter:url también idéntico -->
  <meta name="twitter:url" content="https://trasladosiguazutours.com/servicios">
</head>
```

**Implementación PHP (WordPress):**
```php
<?php
// Obtener canonical URL
$canonical_url = get_permalink();

// Limpiar parámetros de tracking
$canonical_url = strtok($canonical_url, '?');
?>

<!-- Usar la MISMA variable para todos -->
<link rel="canonical" href="<?php echo esc_url($canonical_url); ?>">
<meta property="og:url" content="<?php echo esc_url($canonical_url); ?>">
<meta name="twitter:url" content="<?php echo esc_url($canonical_url); ?>">
```

**Regla de oro:**
```
canonical === og:url === twitter:url
(SIEMPRE iguales, mismo formato exacto)
```

---

## 12. Paginación Incorrecta

### ❌ Caso Incorrecto: Todas las páginas apuntan a página 1

**Página 1:**
```html
<!-- URL: https://trasladosiguazutours.com/blog -->
<link rel="canonical" href="https://trasladosiguazutours.com/blog">
```

**Página 2:**
```html
<!-- URL: https://trasladosiguazutours.com/blog/page/2 -->
<!-- ❌ Canonical apunta a página 1 -->
<link rel="canonical" href="https://trasladosiguazutours.com/blog">
```

**Página 3:**
```html
<!-- URL: https://trasladosiguazutours.com/blog/page/3 -->
<!-- ❌ Canonical apunta a página 1 -->
<link rel="canonical" href="https://trasladosiguazutours.com/blog">
```

**Problema:**
- Páginas 2, 3, 4... no se indexan
- Contenido de las demás páginas invisible para Google
- Usuarios solo encuentran página 1 en búsqueda

### ✅ Corrección: Self-reference + rel=prev/next

**Página 1:**
```html
<!-- URL: https://trasladosiguazutours.com/blog -->
<link rel="canonical" href="https://trasladosiguazutours.com/blog">
<link rel="next" href="https://trasladosiguazutours.com/blog/page/2">
```

**Página 2:**
```html
<!-- URL: https://trasladosiguazutours.com/blog/page/2 -->
<!-- ✅ Self-reference -->
<link rel="canonical" href="https://trasladosiguazutours.com/blog/page/2">
<link rel="prev" href="https://trasladosiguazutours.com/blog">
<link rel="next" href="https://trasladosiguazutours.com/blog/page/3">
```

**Página 3:**
```html
<!-- URL: https://trasladosiguazutours.com/blog/page/3 -->
<!-- ✅ Self-reference -->
<link rel="canonical" href="https://trasladosiguazutours.com/blog/page/3">
<link rel="prev" href="https://trasladosiguazutours.com/blog/page/2">
<link rel="next" href="https://trasladosiguazutours.com/blog/page/4">
```

**Última página:**
```html
<!-- URL: https://trasladosiguazutours.com/blog/page/10 -->
<link rel="canonical" href="https://trasladosiguazutours.com/blog/page/10">
<link rel="prev" href="https://trasladosiguazutours.com/blog/page/9">
<!-- No hay rel="next" en última página -->
```

**Nota:** Google deprecó rel=prev/next en 2019, pero mantener self-reference es correcto.

---

## 13. Productos con Variantes

### ❌ Caso Incorrecto: Cada color/talla como página separada

**Producto - Color Rojo:**
```html
<!-- URL: https://shop.com/camiseta?color=rojo -->
<link rel="canonical" href="https://shop.com/camiseta?color=rojo">
```

**Producto - Color Azul:**
```html
<!-- URL: https://shop.com/camiseta?color=azul -->
<link rel="canonical" href="https://shop.com/camiseta?color=azul">
```

**Producto - Color Verde:**
```html
<!-- URL: https://shop.com/camiseta?color=verde -->
<link rel="canonical" href="https://shop.com/camiseta?color=verde">
```

**Problema:**
- 3 URLs indexadas para el mismo producto
- Fragmentación de señales de ranking
- Confusión en SERPs (Google puede mostrar variante aleatoria)

### ✅ Corrección: Canonical a la URL principal del producto

**Todas las variantes apuntan a la URL principal:**

**Color Rojo:**
```html
<!-- URL: https://shop.com/camiseta?color=rojo -->
<!-- ✅ Canonical a URL principal sin parámetro -->
<link rel="canonical" href="https://shop.com/camiseta">
```

**Color Azul:**
```html
<!-- URL: https://shop.com/camiseta?color=azul -->
<!-- ✅ Canonical a URL principal -->
<link rel="canonical" href="https://shop.com/camiseta">
```

**Color Verde:**
```html
<!-- URL: https://shop.com/camiseta?color=verde -->
<!-- ✅ Canonical a URL principal -->
<link rel="canonical" href="https://shop.com/camiseta">
```

**Página principal:**
```html
<!-- URL: https://shop.com/camiseta -->
<!-- ✅ Self-reference -->
<link rel="canonical" href="https://shop.com/camiseta">

<!-- Mostrar todas las variantes en la página -->
<select name="color">
  <option value="rojo">Rojo</option>
  <option value="azul">Azul</option>
  <option value="verde">Verde</option>
</select>
```

**Resultado:**
- 1 sola URL indexada: `https://shop.com/camiseta`
- Todas las señales consolidadas
- Google muestra la página principal en SERPs

---

## 14. Páginas de Filtros/Búsqueda

### ❌ Caso Incorrecto: Cada combinación de filtros indexada

**Filtro: Precio bajo:**
```html
<!-- URL: https://trasladosiguazutours.com/servicios?precio=bajo -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios?precio=bajo">
```

**Filtro: Precio alto:**
```html
<!-- URL: https://trasladosiguazutours.com/servicios?precio=alto -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios?precio=alto">
```

**Filtro: Ordenar por popularidad:**
```html
<!-- URL: https://trasladosiguazutours.com/servicios?sort=popular -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios?sort=popular">
```

**Problema:**
- Cientos/miles de combinaciones posibles
- Google indexa todas las variantes
- Crawl budget desperdiciado
- Thin content (páginas muy similares)

### ✅ Corrección: Canonical a la URL sin filtros

**Todas las páginas filtradas apuntan a la URL base:**

```html
<!-- URL: https://trasladosiguazutours.com/servicios?precio=bajo&sort=popular -->
<!-- ✅ Canonical a URL sin filtros -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios">
```

```html
<!-- URL: https://trasladosiguazutours.com/servicios?categoria=aeropuerto&precio=alto -->
<!-- ✅ Canonical a URL sin filtros -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios">
```

**Página principal:**
```html
<!-- URL: https://trasladosiguazutours.com/servicios -->
<!-- ✅ Self-reference -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios">
```

**EXCEPCIÓN: Filtros de categoría importantes**

Si "aeropuerto" es una categoría importante con contenido único:

```html
<!-- URL: https://trasladosiguazutours.com/servicios/aeropuerto -->
<!-- ✅ Self-reference (contenido único) -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios/aeropuerto">
```

Pero los filtros adicionales apuntan a ella:
```html
<!-- URL: https://trasladosiguazutours.com/servicios/aeropuerto?precio=bajo -->
<!-- ✅ Canonical a categoría sin filtros adicionales -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios/aeropuerto">
```

---

## 15. Cross-domain Canonical

### ⚠️ Caso Especial: Sindicación de contenido

**Escenario:** Tu artículo se republica en otro sitio

**Tu sitio (original):**
```html
<!-- URL: https://trasladosiguazutours.com/blog/guia-cataratas -->
<!-- ✅ Self-reference -->
<link rel="canonical" href="https://trasladosiguazutours.com/blog/guia-cataratas">
```

**Sitio que sindica (republica tu contenido):**
```html
<!-- URL: https://sitioturismo.com/articulos/guia-cataratas -->
<!-- ✅ Canonical apunta a TU sitio (original) -->
<link rel="canonical" href="https://trasladosiguazutours.com/blog/guia-cataratas">
```

**Por qué funciona:**
- Indica a Google que el contenido original está en TU sitio
- El sitio que sindica NO compite contigo en rankings
- Todo el crédito va a tu sitio original

---

### ❌ Caso INCORRECTO: Canonical a competidor

```html
<!-- Tu sitio -->
<!-- URL: https://trasladosiguazutours.com/servicios -->

<!-- ❌ ERROR GRAVE: Canonical apunta a competidor -->
<link rel="canonical" href="https://competidor.com/servicios">
```

**Consecuencias DESASTROSAS:**
- Le das todo el crédito de ranking a tu competidor
- Tu página no se indexa
- Google muestra el sitio del competidor en lugar del tuyo
- Suicidio SEO

**Cómo puede suceder:**
- Copy-paste de código de otro sitio sin cambiar canonical
- Desarrollador usa template y olvida cambiar dominio
- Hack/malware que agrega canonicals externos

### ✅ Corrección: NUNCA canonical a otros dominios (excepto sindicación intencional)

```html
<!-- ✅ Canonical siempre a tu propio dominio -->
<link rel="canonical" href="https://trasladosiguazutours.com/servicios">
```

---

## Checklist de Verificación

Usa este checklist para auditar tus canonicals:

```
[ ] Canonical tag presente en TODAS las páginas
[ ] Canonical en el <head>, no en <body>
[ ] Solo UN canonical tag por página
[ ] URL es ABSOLUTA (incluye https://)
[ ] Protocolo es HTTPS
[ ] Dominio consistente (www o non-www, no ambos)
[ ] Trailing slash consistente
[ ] Sin parámetros de tracking en canonical
[ ] og:url coincide con canonical
[ ] twitter:url coincide con canonical
[ ] No hay canonical chains (cadenas)
[ ] No hay canonical loops (bucles)
[ ] Páginas paginadas usan self-reference
[ ] Variantes de productos apuntan a URL principal
[ ] Filtros/búsqueda apuntan a URL base
[ ] No hay canonicals a dominios externos (excepto sindicación)
```

---

## Herramientas de Validación

### 1. View Source Manual
```
1. Ctrl+U en navegador
2. Buscar "canonical"
3. Verificar formato y URL
```

### 2. Google Search Console
```
Coverage → Inspecionar URL
→ Ver "Canonical declarado por usuario"
→ Ver "Canonical seleccionado por Google"
→ ¿Coinciden? ✅ / ❌
```

### 3. Screaming Frog
```
Crawl del sitio
→ Ver columna "Canonical Link Element 1"
→ Filtrar por "Multiple Canonicals"
→ Detectar chains y loops
```

### 4. Browser DevTools
```
F12 → Elements → <head>
→ Buscar <link rel="canonical">
→ Verificar href
```

---

## Resumen de Reglas de Oro

1. **SIEMPRE tener canonical** en todas las páginas
2. **URL ABSOLUTA** (https://dominio.com/path)
3. **HTTPS** siempre
4. **UNA sola versión** de dominio (www o non-www)
5. **Trailing slash consistente**
6. **Sin parámetros de tracking** en canonical
7. **Self-reference por defecto** (página apunta a sí misma)
8. **canonical === og:url** (siempre idénticos)
9. **UN SOLO canonical tag** (nunca múltiples)
10. **En el <head>** (nunca en body)

---

## Conclusión

Los canonical tags son **críticos para SEO**. Errores en canonicals pueden:
- Fragmentar tu PageRank
- Causar contenido duplicado
- Hacer que Google indexe URLs incorrectas
- Desperdiciar crawl budget

**Implementación correcta:**
- Consolida señales de ranking
- Controla qué URLs aparecen en SERPs
- Previene problemas de duplicados
- Mejora rankings y tráfico

**Invierte tiempo en hacer los canonicals correctamente desde el inicio. Es más fácil que arreglarlos después.**
