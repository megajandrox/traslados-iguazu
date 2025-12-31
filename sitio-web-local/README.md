# Sitio Web Local - trasladosiguazutours.com

Copia local y funcional del sitio web de Traslados Iguazú Tours.

## 📋 Contenido

Este directorio contiene una extracción completa del sitio web https://trasladosiguazutours.com/ descargado el 27 de diciembre de 2025.

**Incluye:**
- ✅ HTML completo de la página principal
- ✅ Todos los archivos CSS (Elementor, plugins, tema)
- ✅ Todos los archivos JavaScript
- ✅ Imágenes y recursos (logos, galería, íconos)
- ✅ Fuentes (Google Fonts descargadas)
- ✅ Estructura completa de WordPress preservada

**Total:** 238 archivos (38 MB aproximadamente)

## 🔧 Modificaciones Realizadas

### 1. Scripts de Tracking Removidos
Se eliminaron todos los scripts de rastreo para privacidad:
- ❌ Google Analytics (GT-P8V2XBRC)
- ❌ Google Ads (AW-17829249468)
- ❌ Google Tag Manager (GTM-M4Z85V8S)
- ❌ Google Site Verification
- ❌ Site Kit by Google

**Script usado:** `cleanup_tracking.py`

### 2. Formulario de Contacto Deshabilitado
El formulario de contacto es solo visual (no funcional):
- 🔒 Todos los campos están deshabilitados
- 🔒 Botón de envío inactivo
- 🔒 Scripts de validación removidos
- 💡 Se mantiene WhatsApp como método de contacto: +54 3757-32 9660

**Script usado:** `disable_form.py`

### 3. URLs Convertidas a Rutas Relativas
Se convirtieron todas las URLs absolutas a relativas:
- ✅ 238 URLs convertidas de https://trasladosiguazutours.com/ a rutas relativas
- ✅ jQuery y bibliotecas cargándose localmente
- ✅ CSS, JS e imágenes con rutas relativas

**Script usado:** `fix_urls.py`

### 4. Query Parameters Removidos
Se crearon copias de archivos sin query parameters:
- ✅ 72 archivos copiados sin `?ver=X.X.X` en el nombre
- ✅ jQuery accesible como `jquery.min.js` en lugar de `jquery.min.js?ver=3.7.1`
- ✅ Referencias en HTML actualizadas para usar versiones sin query params

**Script usado:** `remove_query_params.py`

## 🚀 Cómo Usar

### Opción 1: Python HTTP Server (Recomendado)

```bash
cd trasladosiguazutours.com
python3 -m http.server 8000
```

Luego abre en tu navegador: http://localhost:8000

### Opción 2: Node.js HTTP Server

```bash
npm install -g http-server
cd trasladosiguazutours.com
http-server -p 8000
```

### Opción 3: PHP Built-in Server

```bash
cd trasladosiguazutours.com
php -S localhost:8000
```

### Opción 4: Visual Studio Code Live Server

1. Instala la extensión "Live Server" en VS Code
2. Abre la carpeta `trasladosiguazutours.com/`
3. Click derecho en `index.html` → "Open with Live Server"

## 📁 Estructura de Archivos

```
sitio-web-local/
├── trasladosiguazutours.com/      # Sitio web completo
│   ├── index.html                  # Página principal (modificada)
│   ├── index.html.bak              # Backup original
│   ├── wp-content/                 # Recursos de WordPress
│   │   ├── plugins/                # CSS/JS de plugins
│   │   ├── themes/                 # CSS/JS del tema
│   │   └── uploads/                # Imágenes y media
│   ├── wp-includes/                # Librerías de WordPress
│   └── wp-json/                    # API endpoints (no funcionales)
├── cleanup_tracking.py             # Script de limpieza
├── disable_form.py                 # Script para deshabilitar form
└── README.md                       # Este archivo
```

## 🎨 Stack Tecnológico Original

**CMS:** WordPress
**Page Builder:** Elementor
**Tema:** Hello Elementor / Royal Elementor Kit
**Plugins:**
- Forminator (formularios)
- WPR Addons (widgets)
- Happy Elementor Addons
- Lightgallery (galería de fotos)

**Fuentes:** Google Fonts (Poppins, Kanit)

## ⚠️ Limitaciones

### Funcionalidades No Disponibles

1. **Formulario de Contacto**
   - No puede enviar mensajes
   - Solo propósitos visuales
   - Alternativa: WhatsApp (+54 3757-32 9660)

2. **Panel de Administración**
   - No hay acceso a wp-admin
   - Cambios requieren editar HTML directamente

3. **Backend de WordPress**
   - No hay base de datos MySQL
   - No hay PHP dinámico funcionando
   - Sitio completamente estático

4. **API Endpoints**
   - wp-json/ no funcional
   - AJAX requests fallarán

## 🔄 Regenerar desde Original

Si necesitas volver a descargar el sitio original:

```bash
wget --mirror \
     --page-requisites \
     --adjust-extension \
     --convert-links \
     --backup-converted \
     --no-parent \
     --wait=1 \
     --random-wait \
     https://trasladosiguazutours.com/
```

Luego ejecuta los scripts de limpieza:

```bash
python3 cleanup_tracking.py
python3 disable_form.py
```

## 📝 Notas Importantes

- **Backup disponible:** El archivo original está guardado como `index.html.bak`
- **Rutas convertidas:** Todas las URLs fueron convertidas a rutas relativas
- **WhatsApp funcional:** El botón flotante de WhatsApp sigue operativo
- **Galería funcional:** Lightgallery debería funcionar si los scripts están cargados
- **Responsive:** El diseño es completamente responsive

## 🌐 Deployment

### Netlify / Vercel / GitHub Pages

Este sitio puede desplegarse directamente en servicios de hosting estático:

```bash
# Netlify CLI
netlify deploy --dir=trasladosiguazutours.com

# Vercel CLI
vercel --cwd=trasladosiguazutours.com

# GitHub Pages
# Copiar contenido de trasladosiguazutours.com/ a tu repo
```

### Consideraciones para Producción

1. **Formulario de Contacto:** Integrar Formspree, Netlify Forms o EmailJS
2. **Analytics:** Agregar tu propio Google Analytics si lo necesitas
3. **Performance:** Minificar CSS/JS para mejorar velocidad
4. **SEO:** Verificar meta tags y canonical URLs

## 📞 Información de Contacto

**Empresa:** Traslados Iguazú Tours
**WhatsApp:** +54 3757-32 9660
**Sitio Original:** https://trasladosiguazutours.com/

## 📅 Información de Extracción

**Fecha:** 27 de diciembre de 2025
**Método:** wget con página requisites
**Archivos descargados:** 238
**Tamaño total:** ~38 MB

---

**Nota:** Este es un sitio web estático extraído con fines de desarrollo local. No está conectado a los sistemas backend originales de WordPress.
