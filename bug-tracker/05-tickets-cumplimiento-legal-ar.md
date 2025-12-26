# Bug Tracker - Cumplimiento Legal Argentino
**Sitio:** https://trasladosiguazutours.com
**Fuente:** 05-reporte-cumplimiento-legal-ar-trasladosiguazutours.md
**Fecha:** 2025-12-23
**Score:** 45/100

---

## Resumen Ejecutivo

| Métrica | Valor |
|---------|-------|
| Total de bugs | 8 |
| 🔴 Críticos | 3 |
| 🟡 Importantes | 3 |
| 🟢 Mejoras | 2 |
| Tiempo estimado total | ~12-15 horas |

**Leyes aplicables:**
- Ley 25.326 - Protección de Datos Personales
- Ley 24.240 - Defensa del Consumidor
- Ley 26.951 - Comercio Electrónico

---

## Bugs Críticos (🔴)

### LEG-001: Política de Privacidad Incompleta (No Menciona Ley 25.326)
**Categoría:** Protección de Datos Personales
**Prioridad:** 🔴 Crítica
**Subcategoría:** Ley 25.326
**Tiempo estimado:** 3 horas
**Dificultad:** Media

**Descripción:**
La Política de Privacidad existe pero no menciona la Ley 25.326, no detalla procedimientos ARCO (Acceso, Rectificación, Cancelación, Oposición), y carece de información sobre medidas de seguridad y retención de datos.

**Impacto:**
- Incumplimiento de Ley 25.326 de Protección de Datos Personales
- Riesgo de multas de la Agencia de Acceso a la Información Pública (AAIP)
- Usuarios no conocen sus derechos legales
- Vulnerabilidad legal ante reclamos de usuarios
- Posible sanción de hasta $100,000 ARS por infracciones

**Solución:**
Actualizar Política de Privacidad con todos los elementos legales requeridos.

**Código requerido (agregar a /politica-de-privacidad/):**

```markdown
# Política de Privacidad

**Última actualización:** [Fecha]

---

## Marco Legal

Esta Política de Privacidad se elabora en cumplimiento de la **Ley 25.326 de Protección de Datos Personales de Argentina** y el Decreto Reglamentario 1558/2001.

Traslados Iguazú Tours se compromete a proteger la privacidad y seguridad de los datos personales de sus clientes y usuarios.

---

## Datos que Recopilamos

Recopilamos únicamente la información que usted nos proporciona voluntariamente a través de nuestros formularios de contacto o reserva:

- **Nombre completo**
- **Teléfono**
- **Correo electrónico**
- **Mensaje/consulta**

**Datos de navegación automáticos:**
- Dirección IP
- Tipo de navegador
- Páginas visitadas
- Fecha y hora de acceso

Estos datos se recopilan mediante cookies y herramientas de análisis (Google Analytics).

---

## Finalidad del Tratamiento

Utilizamos sus datos personales exclusivamente para:

1. **Gestionar reservas** y confirmaciones de traslados
2. **Contactarlo** para coordinar logística (horarios, puntos de encuentro, vuelos)
3. **Responder consultas** sobre nuestros servicios
4. **Enviar confirmaciones** por email o WhatsApp
5. **Mejorar nuestro servicio** mediante análisis de uso del sitio

**No utilizamos sus datos para:**
- Marketing masivo sin su consentimiento
- Venta o alquiler a terceros
- Fines distintos a los mencionados

---

## Sus Derechos (ARCO)

De acuerdo al **Artículo 14 de la Ley 25.326**, usted tiene los siguientes derechos:

### 🔓 Derecho de Acceso
Solicitar información sobre qué datos personales tenemos almacenados sobre usted.

### ✏️ Derecho de Rectificación
Corregir datos inexactos, incompletos o desactualizados.

### 🗑️ Derecho de Cancelación (Supresión)
Solicitar la eliminación definitiva de sus datos personales de nuestra base de datos.

### 🚫 Derecho de Oposición
Oponerse al tratamiento de sus datos para ciertos fines específicos.

### Cómo Ejercer sus Derechos

Para ejercer cualquiera de estos derechos, puede contactarnos mediante:

- **Email:** privacidad@trasladosiguazutours.com
- **Teléfono:** +54 3757-32 9660
- **Correo postal:** Perito Moreno 210, N3370 Puerto Iguazú, Misiones, Argentina

**Plazo de respuesta:** Responderemos su solicitud en un plazo máximo de **10 días hábiles** desde la recepción.

**Documentación requerida:** Para verificar su identidad, puede solicitársele copia de DNI u otro documento.

---

## Medidas de Seguridad

Implementamos las siguientes medidas técnicas y organizativas para proteger sus datos:

✅ **Conexión HTTPS cifrada** en todo el sitio web
✅ **Almacenamiento seguro** en servidores con protección de acceso
✅ **Acceso restringido** solo a personal autorizado
✅ **Copias de seguridad** periódicas
✅ **Contraseñas seguras** y autenticación de dos factores para acceso administrativo
✅ **Actualización constante** de software y parches de seguridad
✅ **Eliminación segura** de datos cuando ya no son necesarios

---

## Compartir Información con Terceros

**No vendemos, alquilamos ni cedemos** su información personal a terceros con fines comerciales.

**Excepciones:**

1. **Autoridades legales:** Cuando sea requerido por ley, orden judicial o solicitud de autoridad gubernamental competente.

2. **Proveedores de servicios:** Compartimos datos mínimos con proveedores tecnológicos necesarios para operar el sitio:
   - Google Analytics (análisis de tráfico web)
   - WhatsApp Business (comunicación con clientes)
   - Proveedor de hosting web

Estos proveedores están obligados contractualmente a proteger sus datos y no usarlos para otros fines.

---

## Transferencias Internacionales de Datos

Algunas herramientas que utilizamos (Google Analytics, WhatsApp) pueden implicar transferencias de datos fuera de Argentina, principalmente a Estados Unidos.

Estas transferencias se realizan con empresas que cumplen con estándares internacionales de protección de datos.

Al usar nuestro sitio, usted consiente estas transferencias necesarias para el funcionamiento del servicio.

---

## Retención de Datos

**Plazo de conservación:**

- **Clientes activos:** Durante la relación comercial y hasta 5 años después del último contacto.
- **Consultas no convertidas:** Hasta 2 años desde la consulta inicial.
- **Obligaciones legales:** Datos de facturación se conservan 10 años según normativa fiscal argentina.

**Eliminación:** Transcurrido el plazo, eliminamos sus datos de forma segura e irreversible.

Usted puede solicitar la eliminación anticipada ejerciendo su Derecho de Cancelación.

---

## Menores de Edad

Este sitio **no está dirigido a menores de 18 años**.

No recopilamos intencionalmente datos de menores. Si toma conocimiento de que un menor nos proporcionó datos, contáctenos para eliminarlos inmediatamente.

Para servicios a menores de edad, requerimos el consentimiento expreso de padres o tutores legales.

---

## Cookies

Este sitio utiliza cookies para:
- Recordar preferencias de usuario
- Analizar tráfico del sitio (Google Analytics)
- Mejorar funcionalidad

Puede configurar su navegador para rechazar cookies, pero esto puede afectar funcionalidades del sitio.

Para más información, consulte nuestra [Política de Cookies] (si existe).

---

## Base de Datos Registrada

Nuestra base de datos de clientes se encuentra inscrita (o en proceso de inscripción) en el **Registro Nacional de Bases de Datos** de la Dirección Nacional de Protección de Datos Personales bajo el número [COMPLETAR AL INSCRIBIR].

---

## Modificaciones a esta Política

Nos reservamos el derecho de modificar esta Política de Privacidad en cualquier momento.

Las modificaciones entrarán en vigor al publicarse en el sitio web. Le notificaremos cambios significativos por email si dispone de uno registrado.

**Fecha de última actualización:** [Fecha]

---

## Contacto - Protección de Datos

Para consultas, reclamos o ejercicio de derechos relacionados con protección de datos:

📧 **Email:** privacidad@trasladosiguazutours.com
📞 **Teléfono:** +54 3757-32 9660
📍 **Dirección:** Perito Moreno 210, N3370 Puerto Iguazú, Misiones, Argentina

**Autoridad de Aplicación:**
Agencia de Acceso a la Información Pública (AAIP)
https://www.argentina.gob.ar/aaip
Reclamos: datospersonales@aaip.gob.ar
```

**Dependencias:**
- Crear email privacidad@trasladosiguazutours.com
- Registrar base de datos en AAIP (si aplica)

**Testing:**
- [ ] Política actualizada y publicada
- [ ] Link accesible desde footer
- [ ] Todos los elementos legales presentes
- [ ] Email de privacidad funcional
- [ ] Procedimiento ARCO claramente explicado

---

### LEG-002: Formulario Sin Checkbox de Consentimiento Explícito
**Categoría:** Protección de Datos Personales
**Prioridad:** 🔴 Crítica
**Subcategoría:** Consentimiento - Ley 25.326
**Tiempo estimado:** 1.5 horas
**Dificultad:** Fácil

**Descripción:**
El formulario de contacto no tiene checkbox de consentimiento para aceptar la Política de Privacidad, violando el requisito de consentimiento explícito de la Ley 25.326.

**Impacto:**
- Violación de Ley 25.326 (consentimiento debe ser explícito, no tácito)
- Datos recopilados sin consentimiento válido
- Riesgo legal si un usuario reclama
- Vulnerabilidad ante fiscalizaciones de AAIP

**Solución:**
Agregar checkbox obligatorio de consentimiento antes del botón de envío.

**Código requerido:**

```html
<form id="forminator-module-236" method="post">
  <!-- Campos existentes -->
  <div class="forminator-field">
    <input type="text"
           name="name-1"
           id="name-1"
           placeholder="Nombre:"
           required
           aria-required="true">
  </div>

  <div class="forminator-field">
    <input type="email"
           name="email-1"
           id="email-1"
           placeholder="Correo electrónico:"
           required
           aria-required="true">
  </div>

  <div class="forminator-field">
    <input type="tel"
           name="phone-1"
           id="phone-1"
           placeholder="Teléfono:"
           required
           aria-required="true">
  </div>

  <div class="forminator-field">
    <textarea name="textarea-1"
              id="textarea-1"
              placeholder="Mensaje (máximo 180 caracteres):"
              maxlength="180"
              required
              aria-required="true"></textarea>
  </div>

  <!-- ✅ AGREGAR ESTE BLOQUE DE CONSENTIMIENTO -->
  <div class="forminator-field privacy-consent-field">
    <label for="privacy-consent" class="privacy-consent-label">
      <input type="checkbox"
             name="privacy-consent"
             id="privacy-consent"
             required
             aria-required="true">
      <span class="consent-text">
        He leído y acepto la
        <a href="/politica-de-privacidad/" target="_blank" rel="noopener">
          Política de Privacidad
        </a>
        y autorizo el tratamiento de mis datos personales conforme a la
        Ley 25.326 para los fines indicados.
      </span>
    </label>
  </div>

  <div class="forminator-field">
    <button type="submit" class="forminator-button">
      Enviar Mensaje
    </button>
  </div>
</form>
```

**Texto informativo ANTES del formulario:**

```html
<div class="privacy-notice-banner">
  <p>
    <small>
      🔒 Los datos personales que proporcione serán utilizados únicamente
      para responder su consulta y gestionar su reserva de traslado.
      No compartimos su información con terceros. Para más información,
      consulte nuestra
      <a href="/politica-de-privacidad/">Política de Privacidad</a>.
    </small>
  </p>
</div>
```

**CSS recomendado:**

```css
.privacy-consent-field {
  margin: 20px 0;
  padding: 15px;
  background: #f8f9fa;
  border-left: 3px solid #007bff;
}

.privacy-consent-label {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  cursor: pointer;
  font-size: 14px;
}

.privacy-consent-label input[type="checkbox"] {
  margin-top: 3px;
  flex-shrink: 0;
}

.consent-text a {
  color: #007bff;
  text-decoration: underline;
}

.privacy-notice-banner {
  margin-bottom: 20px;
  padding: 15px;
  background: #e7f3ff;
  border-radius: 5px;
}
```

**Validación JavaScript adicional:**

```javascript
document.getElementById('forminator-module-236').addEventListener('submit', function(e) {
  const consentCheckbox = document.getElementById('privacy-consent');

  if (!consentCheckbox.checked) {
    e.preventDefault();
    alert('Debe aceptar la Política de Privacidad para enviar el formulario.');
    consentCheckbox.focus();
    return false;
  }
});
```

**Dependencias:**
- Requiere LEG-001 (Política de Privacidad completa)

**Testing:**
- [ ] Checkbox presente y requerido
- [ ] No se puede enviar formulario sin marcar checkbox
- [ ] Link a Política abre en nueva pestaña
- [ ] Texto legalmente compliant
- [ ] Validación funciona correctamente

---

### LEG-003: Términos y Condiciones Ausentes
**Categoría:** Protección Legal del Sitio
**Prioridad:** 🔴 Crítica
**Subcategoría:** Ley 24.240 / Buenas Prácticas
**Tiempo estimado:** 3 horas
**Dificultad:** Media

**Descripción:**
No existe página de Términos y Condiciones, dejando al sitio sin protección legal en caso de disputas, uso indebido o reclamos.

**Impacto:**
- Falta de limitación de responsabilidad
- No hay reglas claras de uso del sitio
- Vulnerabilidad ante litigios
- No se protege propiedad intelectual
- Falta definición de jurisdicción aplicable

**Solución:**
Crear página de Términos y Condiciones con contenido legal apropiado.

**Código requerido (crear /terminos-y-condiciones/):**

```markdown
# Términos y Condiciones de Uso

**Última actualización:** [Fecha]

---

## 1. Aceptación de los Términos

Al acceder y utilizar el sitio web **trasladosiguazutours.com** (en adelante, "el Sitio"), usted acepta estar sujeto a estos Términos y Condiciones de Uso (en adelante, "los Términos").

Si no está de acuerdo con estos Términos, por favor no utilice el Sitio.

---

## 2. Identificación del Titular

**Razón Social:** [Completar si es empresa constituida]
**Nombre comercial:** Traslados Iguazú Tours
**CUIT/CUIL:** [COMPLETAR]
**Domicilio legal:** Perito Moreno 210, N3370 Puerto Iguazú, Misiones, Argentina
**Email:** info@trasladosiguazutours.com
**Teléfono:** +54 3757-32 9660

---

## 3. Descripción del Servicio

Traslados Iguazú Tours ofrece **servicios de transporte turístico privado** en la región de Puerto Iguazú, Foz de Iguazú y Ciudad del Este (Triple Frontera).

Este sitio web tiene **fines informativos y de contacto**. No realiza transacciones de comercio electrónico. Todos los servicios se contratan mediante comunicación directa (WhatsApp, teléfono, email).

---

## 4. Uso del Sitio

### 4.1 Uso Permitido

Usted puede utilizar el Sitio para:
- Informarse sobre nuestros servicios
- Solicitar cotizaciones
- Contactarnos para contratar servicios
- Visualizar galería de destinos turísticos

### 4.2 Uso Prohibido

**Está expresamente prohibido:**

❌ Utilizar el Sitio para actividades ilícitas o fraudulentas
❌ Intentar acceder a áreas restringidas sin autorización
❌ Introducir virus, malware o código malicioso
❌ Copiar, reproducir o distribuir contenido del Sitio sin autorización
❌ Utilizar robots, scrapers o herramientas automatizadas para extraer contenido
❌ Hacerse pasar por otra persona o entidad
❌ Proporcionar información falsa en formularios de contacto
❌ Spam o envío masivo de mensajes

**Consecuencias:** El incumplimiento puede resultar en bloqueo de acceso y acciones legales.

---

## 5. Propiedad Intelectual

### 5.1 Derechos de Autor

Todo el contenido del Sitio, incluyendo pero no limitado a:
- Textos, artículos, descripciones
- Imágenes, fotografías, gráficos
- Logotipos, marcas comerciales
- Diseño y estructura del sitio
- Código fuente (HTML, CSS, JavaScript)

Es propiedad de **Traslados Iguazú Tours** o de sus licenciantes y está protegido por las leyes de propiedad intelectual de Argentina (Ley 11.723).

### 5.2 Uso del Contenido

Queda prohibida la reproducción, distribución, modificación o uso comercial del contenido sin autorización escrita previa.

**Uso permitido:** Visualización personal y privada del contenido en su navegador.

### 5.3 Marcas Registradas

"Traslados Iguazú Tours" y sus logotipos son marcas comerciales. Su uso no autorizado está prohibido.

---

## 6. Información y Exactitud

### 6.1 Información Proporcionada

Hacemos nuestro mejor esfuerzo para mantener la información del Sitio actualizada y precisa. Sin embargo:

- Los precios, horarios y disponibilidad están sujetos a cambios
- Las imágenes son ilustrativas
- Toda contratación se confirma mediante comunicación directa

### 6.2 Verificación

**Antes de contratar**, verifique con nosotros:
- Precios exactos
- Disponibilidad de fechas
- Condiciones específicas del servicio

---

## 7. Limitación de Responsabilidad

### 7.1 Disponibilidad del Sitio

Traslados Iguazú Tours no se responsabiliza por:

❌ Interrupciones temporales del Sitio (mantenimiento, fallas técnicas)
❌ Errores u omisiones en el contenido
❌ Pérdida de datos durante el uso del Sitio
❌ Incompatibilidad con ciertos navegadores o dispositivos
❌ Ataques cibernéticos de terceros

### 7.2 Enlaces Externos

El Sitio puede contener enlaces a sitios web de terceros (colaboradores, mapas, redes sociales).

**No nos responsabilizamos por:**
- Contenido de sitios externos
- Políticas de privacidad de terceros
- Disponibilidad de enlaces externos

**Recomendación:** Revise los términos de terceros antes de usarlos.

### 7.3 Exactitud de Información

No garantizamos que toda la información del Sitio esté libre de errores. Para información crítica (horarios, precios), confirme directamente con nosotros.

---

## 8. Enlaces y Contenido de Usuario

### 8.1 Contenido Enviado

Al enviar información mediante formularios o comunicaciones, usted garantiza que:
- Es información veraz
- No viola derechos de terceros
- No contiene material ofensivo, discriminatorio o ilegal

### 8.2 Uso de Información Enviada

Podemos usar testimonios o reseñas enviadas voluntariamente para fines de marketing, previa autorización.

---

## 9. Servicios de Terceros

Utilizamos servicios de terceros para operar el Sitio:

- **Google Analytics:** Análisis de tráfico web
- **WhatsApp Business:** Comunicación con clientes
- **Google Maps:** Ubicación y mapas

Estos servicios tienen sus propias políticas de privacidad y términos de uso.

---

## 10. Indemnización

Usted acepta indemnizar y eximir de responsabilidad a Traslados Iguazú Tours, sus empleados y colaboradores, de cualquier reclamo, daño, pérdida o gasto (incluyendo honorarios legales) derivados de:

- Su uso indebido del Sitio
- Violación de estos Términos
- Violación de derechos de terceros
- Información falsa proporcionada

---

## 11. Modificaciones

### 11.1 Modificaciones a los Términos

Nos reservamos el derecho de modificar estos Términos en cualquier momento.

**Notificación:** Las modificaciones entrarán en vigor al publicarse en el Sitio. Es su responsabilidad revisar periódicamente los Términos.

### 11.2 Modificaciones al Sitio

Podemos modificar, suspender o discontinuar cualquier aspecto del Sitio sin previo aviso.

---

## 12. Ley Aplicable y Jurisdicción

### 12.1 Ley Aplicable

Estos Términos se rigen e interpretan de acuerdo con las leyes de la **República Argentina**.

### 12.2 Jurisdicción

Para cualquier controversia derivada de estos Términos o del uso del Sitio, las partes se someten a la **jurisdicción exclusiva de los tribunales ordinarios competentes de Puerto Iguazú, Provincia de Misiones, Argentina**, renunciando expresamente a cualquier otro fuero o jurisdicción que pudiera corresponderles.

---

## 13. Divisibilidad

Si alguna disposición de estos Términos fuera declarada inválida o inaplicable, las restantes disposiciones permanecerán en pleno vigor y efecto.

---

## 14. Contacto

Para consultas, comentarios o reclamos sobre estos Términos:

📧 **Email:** info@trasladosiguazutours.com
📞 **Teléfono:** +54 3757-32 9660
📍 **Dirección:** Perito Moreno 210, N3370 Puerto Iguazú, Misiones, Argentina

**Horario de atención:** Lunes a Domingo, 24 horas (WhatsApp)

---

**Última actualización:** [Fecha]
```

**Agregar link en footer:**

```html
<footer class="site-footer">
  <div class="footer-links">
    <a href="/politica-de-privacidad/">Política de Privacidad</a> |
    <a href="/terminos-y-condiciones/">Términos y Condiciones</a> |
    <a href="/politica-de-cookies/">Política de Cookies</a>
  </div>
  <p>&copy; 2025 Traslados Iguazú Tours. Todos los derechos reservados.</p>
</footer>
```

**Dependencias:**
- Completar CUIT/CUIL de la empresa
- Revisar con asesor legal si es necesario

**Testing:**
- [ ] Página creada y accesible
- [ ] Link en footer funciona
- [ ] CUIT completado
- [ ] Domicilio legal correcto
- [ ] Revisión legal completada

---

## Bugs Importantes (🟡)

### LEG-004: CUIT/CUIL No Publicado
**Categoría:** Transparencia Comercial
**Prioridad:** 🟡 Importante
**Subcategoría:** Ley 24.240 Art. 4
**Tiempo estimado:** 0.5 horas
**Dificultad:** Muy fácil

**Descripción:**
El sitio no publica el CUIT/CUIL de la empresa, información que debería estar visible según buenas prácticas y transparencia comercial.

**Impacto:**
- Falta de transparencia comercial
- Menor confianza del usuario
- Dificulta verificación de legitimidad del negocio
- No cumple con mejores prácticas de Ley 24.240

**Solución:**
Agregar CUIT en footer y página de contacto.

**Código requerido:**

```html
<!-- Footer -->
<footer class="site-footer">
  <div class="business-info">
    <p><strong>Traslados Iguazú Tours</strong></p>
    <p>CUIT: [XX-XXXXXXXX-X]</p>
    <p>Perito Moreno 210, N3370 Puerto Iguazú, Misiones, Argentina</p>
    <p>Tel: +54 3757-32 9660</p>
  </div>

  <div class="footer-links">
    <a href="/politica-de-privacidad/">Política de Privacidad</a> |
    <a href="/terminos-y-condiciones/">Términos y Condiciones</a>
  </div>
</footer>

<!-- Sección Contacto -->
<section id="contacto">
  <h2>Datos de la Empresa</h2>
  <ul>
    <li><strong>Razón Social:</strong> [Nombre legal de la empresa]</li>
    <li><strong>CUIT:</strong> [XX-XXXXXXXX-X]</li>
    <li><strong>Domicilio Legal:</strong> Perito Moreno 210, N3370 Puerto Iguazú, Misiones</li>
    <li><strong>Teléfono:</strong> +54 3757-32 9660</li>
    <li><strong>Email:</strong> info@trasladosiguazutours.com</li>
  </ul>
</section>
```

**Dependencias:**
- Obtener CUIT de la empresa

**Testing:**
- [ ] CUIT visible en footer
- [ ] CUIT visible en página de contacto
- [ ] Formato correcto (XX-XXXXXXXX-X)

---

### LEG-005: Banner de Cookies Ausente
**Categoría:** Protección de Datos / UX
**Prioridad:** 🟡 Importante
**Subcategoría:** Buenas Prácticas - Ley 25.326
**Tiempo estimado:** 2 horas
**Dificultad:** Media

**Descripción:**
No hay banner informando sobre el uso de cookies (Google Analytics u otras), aunque no es obligatorio en Argentina, es buena práctica.

**Impacto:**
- Usuarios no conocen el uso de cookies
- Menor transparencia
- No cumple con mejores prácticas internacionales (GDPR en Europa)
- Google Analytics puede estar recopilando datos sin informar

**Solución:**
Implementar banner de cookies y crear Política de Cookies.

**Código requerido:**

```html
<!-- Banner de Cookies (agregar antes de </body>) -->
<div id="cookie-banner" class="cookie-banner" style="display: none;">
  <div class="cookie-content">
    <p>
      🍪 Este sitio utiliza cookies para mejorar su experiencia de navegación y analizar el tráfico del sitio.
      Al continuar navegando, acepta nuestro uso de cookies.
      <a href="/politica-de-cookies/" target="_blank">Más información</a>
    </p>
    <div class="cookie-actions">
      <button id="accept-cookies" class="btn-accept">Aceptar</button>
      <button id="reject-cookies" class="btn-reject">Rechazar</button>
    </div>
  </div>
</div>

<script>
// Mostrar banner si el usuario no ha decidido
window.addEventListener('load', function() {
  if (!localStorage.getItem('cookiesAccepted')) {
    document.getElementById('cookie-banner').style.display = 'block';
  }
});

// Aceptar cookies
document.getElementById('accept-cookies').addEventListener('click', function() {
  localStorage.setItem('cookiesAccepted', 'true');
  document.getElementById('cookie-banner').style.display = 'none';
  // Activar Google Analytics aquí si está desactivado por defecto
});

// Rechazar cookies
document.getElementById('reject-cookies').addEventListener('click', function() {
  localStorage.setItem('cookiesAccepted', 'false');
  document.getElementById('cookie-banner').style.display = 'none';
  // Desactivar Google Analytics
  window['ga-disable-UA-XXXXXX-X'] = true;
});
</script>

<style>
.cookie-banner {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  background: #2c3e50;
  color: white;
  padding: 20px;
  z-index: 9999;
  box-shadow: 0 -2px 10px rgba(0,0,0,0.3);
}

.cookie-content {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
}

.cookie-content p {
  margin: 0;
  flex: 1;
}

.cookie-content a {
  color: #3498db;
  text-decoration: underline;
}

.cookie-actions {
  display: flex;
  gap: 10px;
}

.btn-accept, .btn-reject {
  padding: 10px 20px;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-weight: bold;
}

.btn-accept {
  background: #27ae60;
  color: white;
}

.btn-reject {
  background: #95a5a6;
  color: white;
}

@media (max-width: 768px) {
  .cookie-content {
    flex-direction: column;
    text-align: center;
  }
}
</style>
```

**Crear Política de Cookies (/politica-de-cookies/):**

```markdown
# Política de Cookies

**Última actualización:** [Fecha]

## ¿Qué son las cookies?

Las cookies son pequeños archivos de texto que se almacenan en su dispositivo (ordenador, tablet, smartphone) cuando visita un sitio web.

## Cookies que utilizamos

### Cookies esenciales (necesarias)
Estas cookies son necesarias para el funcionamiento básico del sitio.

| Cookie | Propósito | Duración |
|--------|-----------|----------|
| cookiesAccepted | Recordar su preferencia de cookies | 1 año |

### Cookies de análisis (Google Analytics)
Utilizamos Google Analytics para comprender cómo los visitantes utilizan nuestro sitio.

| Cookie | Propósito | Duración |
|--------|-----------|----------|
| _ga | Distinguir usuarios | 2 años |
| _gid | Distinguir usuarios | 24 horas |
| _gat | Limitar solicitudes | 1 minuto |

**Información recopilada:**
- Páginas visitadas
- Tiempo en el sitio
- Fuente de tráfico (Google, redes sociales, directo)
- Dispositivo y navegador utilizado

**No recopilamos:** Información personal identificable mediante cookies de análisis.

## Gestionar cookies

Puede controlar y eliminar cookies mediante la configuración de su navegador:

- **Chrome:** Configuración → Privacidad y seguridad → Cookies
- **Firefox:** Opciones → Privacidad y seguridad → Cookies
- **Safari:** Preferencias → Privacidad → Cookies
- **Edge:** Configuración → Privacidad → Cookies

**Advertencia:** Desactivar cookies puede afectar la funcionalidad del sitio.

## Contacto

Para consultas sobre cookies: info@trasladosiguazutours.com
```

**Dependencias:**
- Identificar todas las cookies utilizadas
- Configurar Google Analytics para respetar preferencias

**Testing:**
- [ ] Banner aparece en primera visita
- [ ] Botones funcionan correctamente
- [ ] Preferencia se guarda en localStorage
- [ ] Google Analytics se activa/desactiva según elección
- [ ] Política de Cookies accesible

---

### LEG-006: Registro en Base de Datos Nacional No Verificable
**Categoría:** Protección de Datos
**Prioridad:** 🟡 Importante
**Subcategoría:** Ley 25.326 Art. 21
**Tiempo estimado:** 3 horas (trámite administrativo)
**Dificultad:** Media

**Descripción:**
No se puede verificar si la base de datos de clientes está inscrita en el Registro Nacional de Bases de Datos de la DNPDP (Dirección Nacional de Protección de Datos Personales).

**Impacto:**
- Si tienen base de datos estructurada, es obligatorio inscribirla
- Multas de hasta $500,000 ARS por no inscripción
- Vulnerabilidad ante fiscalización de AAIP

**Solución:**
Verificar si aplica la obligación y, de ser así, inscribir la base de datos.

**¿Aplica la obligación de inscripción?**

✅ **SÍ aplica si:**
- Almacenan datos de clientes en base de datos (nombre, email, teléfono)
- Tienen sistema CRM o gestión de clientes
- Conservan datos para contactar clientes posteriormente

❌ **NO aplica si:**
- Solo reciben consultas por email sin almacenar sistemáticamente
- No tienen base de datos estructurada

**Pasos para inscribir:**

1. **Registrarse en portal AAIP:**
   - https://www.argentina.gob.ar/aaip
   - Crear cuenta con CUIT de la empresa

2. **Completar formulario de inscripción:**
   - Datos del responsable de la base de datos
   - Descripción de datos almacenados
   - Finalidad del tratamiento
   - Medidas de seguridad implementadas
   - Cesiones a terceros (si las hay)

3. **Presentar documentación:**
   - CUIT de la empresa
   - Estatuto o acta constitutiva (si es empresa)
   - DNI del responsable legal
   - Descripción de medidas de seguridad

4. **Recibir número de inscripción:**
   - Tiempo estimado: 30-60 días

5. **Publicar en Política de Privacidad:**
   ```markdown
   La base de datos de clientes de Traslados Iguazú Tours se encuentra
   inscrita en el Registro Nacional de Bases de Datos de la Dirección
   Nacional de Protección de Datos Personales bajo el N° [NÚMERO].
   ```

**Costo:** Gratuito

**Dependencias:**
- Determinar si tienen base de datos estructurada
- CUIT de la empresa
- Documentación legal de la empresa

**Testing:**
- [ ] Verificado si aplica la obligación
- [ ] Si aplica: inscripción iniciada
- [ ] Número de inscripción obtenido
- [ ] Publicado en Política de Privacidad

---

## Mejoras Recomendadas (🟢)

### LEG-007: Crear Política de Cookies Independiente
**Categoría:** Transparencia
**Prioridad:** 🟢 Mejora
**Subcategoría:** Buenas Prácticas
**Tiempo estimado:** 1.5 horas
**Dificultad:** Fácil

**Descripción:**
Aunque incluido en LEG-005, tener una Política de Cookies separada es mejor práctica.

**Solución:**
Ver código en LEG-005.

---

### LEG-008: Implementar Derecho de Arrepentimiento (Futuro)
**Categoría:** Defensa del Consumidor
**Prioridad:** 🟢 Mejora
**Subcategoría:** Ley 24.240 Art. 34
**Tiempo estimado:** 1 hora
**Dificultad:** Fácil

**Descripción:**
Si en el futuro implementan sistema de pago online, deberán incluir cláusula de derecho de arrepentimiento (10 días).

**Solución:**

```markdown
## Derecho de Arrepentimiento

De acuerdo al Artículo 34 de la Ley 24.240 de Defensa del Consumidor,
usted tiene derecho a revocar la reserva realizada durante el plazo de
**DIEZ (10) días corridos** contados desde la confirmación de la reserva.

### Cómo ejercer el derecho

Para revocar su reserva, debe notificarnos a:
- **Email:** ventas@trasladosiguazutours.com
- **Teléfono:** +54 3757-32 9660

### Excepciones

El derecho de revocación **NO aplica** a:
- Servicios ya prestados con su conformidad expresa
- Reservas realizadas con menos de 72 horas de anticipación al servicio

### Reembolso

En caso de revocación válida, reembolsaremos el 100% del importe abonado
en un plazo máximo de 10 días hábiles.
```

**Dependencias:**
- Implementación de sistema de pago online

---

## Tabla Resumen de Bugs

| ID | Categoría | Descripción | Prioridad | Tiempo | Dificultad |
|----|-----------|-------------|-----------|--------|------------|
| LEG-001 | Ley 25.326 | Política de Privacidad incompleta | 🔴 Crítica | 3h | Media |
| LEG-002 | Ley 25.326 | Formulario sin checkbox consentimiento | 🔴 Crítica | 1.5h | Fácil |
| LEG-003 | Buenas Prácticas | Términos y Condiciones ausentes | 🔴 Crítica | 3h | Media |
| LEG-004 | Transparencia | CUIT no publicado | 🟡 Importante | 0.5h | Muy fácil |
| LEG-005 | Cookies | Banner de cookies ausente | 🟡 Importante | 2h | Media |
| LEG-006 | Ley 25.326 | Registro base de datos no verificable | 🟡 Importante | 3h | Media |
| LEG-007 | Buenas Prácticas | Política de Cookies independiente | 🟢 Mejora | 1.5h | Fácil |
| LEG-008 | Ley 24.240 | Derecho arrepentimiento (futuro) | 🟢 Mejora | 1h | Fácil |

---

## Plan de Implementación

### Sprint 1: Urgente - Cumplimiento Básico (1-2 semanas) - 7.5 horas
**Objetivo:** Resolver incumplimientos críticos de Ley 25.326
**Score esperado:** 45 → 70

**Tareas:**
1. **LEG-001:** Actualizar Política de Privacidad (3h)
   - Agregar referencia a Ley 25.326
   - Detallar procedimiento ARCO
   - Incluir medidas de seguridad
   - Agregar retención de datos

2. **LEG-002:** Implementar checkbox de consentimiento (1.5h)
   - Agregar checkbox al formulario
   - Validación JavaScript
   - Texto informativo previo

3. **LEG-003:** Crear Términos y Condiciones (3h)
   - Redactar T&C completos
   - Agregar link en footer
   - Completar CUIT y datos legales

**Entregables:**
- ✅ Política de Privacidad completa y legal
- ✅ Formulario con consentimiento explícito
- ✅ Términos y Condiciones publicados

### Sprint 2: Importante - Transparencia y Cookies (2-3 semanas) - 6 horas
**Objetivo:** Mejorar transparencia y gestión de cookies
**Score esperado:** 70 → 85

**Tareas:**
4. **LEG-004:** Publicar CUIT (0.5h)
5. **LEG-005:** Implementar banner de cookies (2h)
   - Banner funcional
   - Política de cookies
   - Integración con Google Analytics

6. **LEG-006:** Inscribir base de datos (3h)
   - Verificar si aplica
   - Tramitar inscripción en AAIP
   - Publicar número de registro

7. **LEG-007:** Política de Cookies separada (1.5h)

**Entregables:**
- ✅ CUIT visible en sitio
- ✅ Banner de cookies funcional
- ✅ Política de Cookies publicada
- ✅ Base de datos inscrita (si aplica)

### Sprint 3: Mejoras - Preparación Futura (Opcional) - 1 hora
**Objetivo:** Preparar para funcionalidades futuras
**Score esperado:** 85 → 95

**Tareas:**
8. **LEG-008:** Preparar cláusula de arrepentimiento (1h)
   - Para futura implementación de e-commerce

**Entregables:**
- ✅ Documentación preparada para futuro

---

## Impacto Estimado Post-Implementación

### Después de Sprint 1 (2 semanas):
- ✅ Score legal: 45 → 70
- ✅ Cumplimiento básico Ley 25.326
- ✅ Protección legal del sitio mejorada
- ✅ Riesgo de multas significativamente reducido

### Después de Sprint 2 (1 mes):
- ✅ Score legal: 70 → 85
- ✅ Transparencia total
- ✅ Gestión de cookies conforme
- ✅ Base de datos inscrita (si aplica)

### Después de Sprint 3:
- ✅ Score legal: 85 → 95
- ✅ Preparado para expansión futura

---

## Checklist de Validación

```
Sprint 1 - Urgente:
[ ] LEG-001: Política de Privacidad menciona Ley 25.326
[ ] LEG-001: Procedimiento ARCO detallado
[ ] LEG-001: Medidas de seguridad descritas
[ ] LEG-001: Tiempo de retención especificado
[ ] LEG-001: Email privacidad@ creado y funcional
[ ] LEG-002: Checkbox de consentimiento presente
[ ] LEG-002: Checkbox es obligatorio (required)
[ ] LEG-002: Link a Política funciona
[ ] LEG-002: Validación JavaScript funciona
[ ] LEG-003: Términos y Condiciones publicados
[ ] LEG-003: CUIT completado en T&C
[ ] LEG-003: Link en footer funciona

Sprint 2 - Importante:
[ ] LEG-004: CUIT visible en footer
[ ] LEG-004: CUIT visible en página contacto
[ ] LEG-005: Banner de cookies aparece
[ ] LEG-005: Botones aceptar/rechazar funcionan
[ ] LEG-005: Preferencia se guarda
[ ] LEG-005: Google Analytics respeta preferencia
[ ] LEG-006: Verificado si aplica inscripción
[ ] LEG-006: Si aplica: inscripción completada
[ ] LEG-006: Número publicado en Política
[ ] LEG-007: Política de Cookies independiente publicada

Sprint 3 - Mejoras:
[ ] LEG-008: Cláusula de arrepentimiento preparada
```

---

## Template GitHub Issue

```markdown
### [LEG-001] Política de Privacidad Incompleta

**Prioridad:** 🔴 Crítica
**Categoría:** Ley 25.326 - Protección de Datos
**Tiempo estimado:** 3 horas

**Descripción:**
La Política de Privacidad no menciona Ley 25.326 ni detalla procedimiento ARCO.

**Impacto:**
- Incumplimiento Ley 25.326
- Riesgo de multas de AAIP
- Usuarios desconocen sus derechos legales

**Tareas:**
- [ ] Agregar referencia a Ley 25.326
- [ ] Detallar derechos ARCO (Acceso, Rectificación, Cancelación, Oposición)
- [ ] Especificar procedimiento para ejercer derechos
- [ ] Crear email privacidad@trasladosiguazutours.com
- [ ] Agregar medidas de seguridad
- [ ] Especificar tiempo de retención de datos
- [ ] Publicar cambios

**Solución:**
Ver código completo en bug-tracker/05-tickets-cumplimiento-legal-ar.md

**Referencias:**
- Ley 25.326: http://servicios.infoleg.gob.ar/infolegInternet/anexos/60000-64999/64790/norma.htm
- AAIP: https://www.argentina.gob.ar/aaip

**Labels:** `legal`, `critical`, `privacy`, `ley-25326`, `sprint-1`
```

---

**Reporte generado:** 2025-12-25
**Basado en:** 05-reporte-cumplimiento-legal-ar-trasladosiguazutours.md
**Total tiempo estimado:** ~15.5 horas (todos los sprints)
**Score mejora esperada:** 45 → 95
