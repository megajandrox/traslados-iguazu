---
name: legal-compliance-checker-ar
description: Analiza sitios web para verificar cumplimiento con regulaciones argentinas incluyendo Ley 25.326 de Protección de Datos Personales, Ley 24.240 de Defensa del Consumidor, y Ley 26.951 de Comercio Electrónico. Usa este skill cuando analices sitios argentinos para compliance legal, páginas legales faltantes, o requisitos regulatorios.
allowed-tools: [WebFetch, Grep, Read]
---

# Legal Compliance Checker - Argentina

## Propósito

Este skill analiza sitios web para verificar el cumplimiento con las principales regulaciones legales argentinas que afectan a sitios web y comercio electrónico. Genera un reporte detallado identificando elementos presentes y faltantes según cada ley aplicable.

## Instrucciones

### 1. Análisis Inicial del Sitio

Comienza fetching la página principal del sitio web y busca elementos legales comunes:

- Links en el footer a páginas legales (Política de Privacidad, Términos y Condiciones, Aviso Legal)
- Información de la empresa (razón social, CUIT, domicilio)
- Datos de contacto
- Banner de cookies o avisos de privacidad

### 2. Verificación Ley 25.326 - Protección de Datos Personales

Busca y valida los siguientes elementos:

**Política de Privacidad:**
- Debe existir una página dedicada (buscar links: "privacidad", "política de privacidad", "privacy policy", "/privacidad", "/politica-privacidad")
- Debe describir qué datos personales se recopilan
- Debe explicar cómo se usan los datos
- Debe informar sobre el derecho de acceso, rectificación y supresión (derechos ARCO)
- Debe mencionar la finalidad del tratamiento de datos

**Consentimiento:**
- Si hay formularios de contacto, registro, o suscripción, verificar:
  - Checkbox de consentimiento para tratamiento de datos
  - Información clara sobre el uso de los datos antes de recopilarlos

**Bases de Datos:**
- Mencionar si está inscrito en el Registro Nacional de Bases de Datos (si aplica)

### 3. Verificación Ley 24.240 - Defensa del Consumidor

Valida elementos para protección del consumidor:

**Términos y Condiciones:**
- Debe existir una página de T&C accesible
- Debe ser clara y no abusiva

**Derecho de Arrepentimiento:**
- Si es e-commerce, debe mencionar el derecho de arrepentimiento (10 días hábiles)
- Debe explicar el proceso para ejercer este derecho

**Información de Precios:**
- Los precios deben mostrarse completos (con impuestos incluidos)
- Debe indicar la moneda (ARS, USD, etc.)

**Datos de Contacto:**
- Debe haber información clara de contacto (email, teléfono, formulario)
- Debe ser accesible fácilmente

**Formas de Pago:**
- Si es e-commerce, debe indicar las formas de pago disponibles

### 4. Verificación Ley 26.951 - Comercio Electrónico

Para sitios de e-commerce, verificar:

**Identificación del Vendedor:**
- Razón social completa de la empresa
- CUIT o CUIL
- Domicilio físico real (no solo email)
- Datos de inscripción registral (si corresponde: IGJ, inspección de personas jurídicas, etc.)

**Condiciones de Venta:**
- Descripción clara de productos/servicios
- Condiciones de la oferta
- Plazo de entrega
- Costos de envío

**Garantías:**
- Información sobre garantías legales y comerciales
- Servicio técnico y post-venta

**Proceso de Compra:**
- Medios técnicos para identificar errores en la carga de datos
- Confirmación de compra antes de finalizar
- Recibo o confirmación por email

### 5. Elementos Adicionales a Verificar

**Banner de Cookies:**
- Aunque no es estrictamente obligatorio en Argentina como en Europa (GDPR), es una buena práctica
- Verificar si existe banner informativo sobre uso de cookies

**Botón/Página de Contacto:**
- Debe ser fácilmente accesible
- Debe funcionar correctamente

**Footer Legal:**
- Información consolidada en el footer (razón social, CUIT, domicilio)

## Output Format

Genera un reporte en formato Markdown con la siguiente estructura:

```markdown
# Reporte de Cumplimiento Legal - Argentina
**Sitio analizado:** [URL]
**Fecha:** [Fecha actual]

## Resumen Ejecutivo
[Breve resumen del estado general de cumplimiento]

## Ley 25.326 - Protección de Datos Personales

| Requisito | Estado | Hallazgos |
|-----------|--------|-----------|
| Política de Privacidad | ✅ Cumple / ⚠️ Parcial / ❌ Falta | [Detalles] |
| Derechos ARCO documentados | ✅ / ⚠️ / ❌ | [Detalles] |
| Consentimiento en formularios | ✅ / ⚠️ / ❌ | [Detalles] |
| Información sobre tratamiento | ✅ / ⚠️ / ❌ | [Detalles] |

## Ley 24.240 - Defensa del Consumidor

| Requisito | Estado | Hallazgos |
|-----------|--------|-----------|
| Términos y Condiciones | ✅ / ⚠️ / ❌ | [Detalles] |
| Derecho de arrepentimiento | ✅ / ⚠️ / ❌ / N/A | [Detalles] |
| Precios completos | ✅ / ⚠️ / ❌ / N/A | [Detalles] |
| Datos de contacto | ✅ / ⚠️ / ❌ | [Detalles] |
| Formas de pago | ✅ / ⚠️ / ❌ / N/A | [Detalles] |

## Ley 26.951 - Comercio Electrónico

| Requisito | Estado | Hallazgos |
|-----------|--------|-----------|
| Razón social | ✅ / ⚠️ / ❌ / N/A | [Detalles] |
| CUIT/CUIL | ✅ / ⚠️ / ❌ / N/A | [Detalles] |
| Domicilio físico | ✅ / ⚠️ / ❌ / N/A | [Detalles] |
| Datos registrales | ✅ / ⚠️ / ❌ / N/A | [Detalles] |
| Condiciones de venta | ✅ / ⚠️ / ❌ / N/A | [Detalles] |
| Garantías | ✅ / ⚠️ / ❌ / N/A | [Detalles] |

## Elementos Adicionales

| Elemento | Estado | Notas |
|----------|--------|-------|
| Banner de cookies | ✅ / ❌ | [Detalles] |
| Página de contacto | ✅ / ⚠️ / ❌ | [Detalles] |
| Footer con info legal | ✅ / ⚠️ / ❌ | [Detalles] |

## Recomendaciones Prioritarias

1. [Acción más urgente]
2. [Segunda acción prioritaria]
3. [Tercera acción prioritaria]

## Notas
- ✅ Cumple: El requisito está presente y completo
- ⚠️ Parcial: El requisito está presente pero incompleto o poco claro
- ❌ Falta: El requisito no se encontró
- N/A: No aplica (ej: e-commerce requirements para un sitio informativo)
```

## Ejemplos de Uso

### Ejemplo 1: Análisis de E-commerce
```
Usuario: Analiza https://www.tienda-ejemplo.com.ar para cumplimiento legal argentino
```

### Ejemplo 2: Análisis de Sitio Informativo
```
Usuario: Verifica si este sitio corporativo cumple con las leyes argentinas de privacidad: https://www.empresa.com.ar
```

### Ejemplo 3: Verificación Específica
```
Usuario: Necesito saber si este sitio tiene todo lo necesario según la ley de protección de datos de Argentina
```

## Consideraciones Importantes

- **Contexto del sitio:** Distinguir entre sitios informativos y e-commerce, ya que algunos requisitos solo aplican al comercio electrónico
- **Interpretación razonable:** Buscar variaciones en los nombres de páginas legales (privacidad vs privacy policy, términos vs condiciones, etc.)
- **Ubicaciones comunes:** Verificar footer, header, páginas "legal", "sobre nosotros", y durante procesos de registro/compra
- **Falsos positivos:** Un link a una página legal no garantiza que el contenido sea completo; mencionar si la página existe pero parece incompleta
- **CUIT format:** CUIT argentino tiene formato XX-XXXXXXXX-X (11 dígitos con guiones)

## Limitaciones

Este skill analiza la presencia y accesibilidad de elementos legales basándose en el contenido HTML del sitio. No puede:
- Evaluar la calidad legal del texto (requiere revisión por abogado)
- Verificar si la empresa está realmente inscrita en registros
- Validar la veracidad de la información proporcionada
- Analizar aspectos legales que no sean visibles en el sitio web público
