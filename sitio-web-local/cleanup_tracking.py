#!/usr/bin/env python3
"""
Script para limpiar tracking scripts (Google Analytics, Google Ads, Google Tag Manager)
del sitio web descargado de trasladosiguazutours.com
"""

import re

def remove_tracking_scripts(html_content):
    """
    Elimina todos los scripts de tracking del HTML
    """
    # Remover comentarios de Google Tag Manager
    html_content = re.sub(
        r'<!--\s*Snippet.*?Google.*?Site Kit.*?-->.*?(?=<)',
        '',
        html_content,
        flags=re.DOTALL | re.IGNORECASE
    )

    # Remover script de gtag.js
    html_content = re.sub(
        r'<script[^>]*src=["\']https://www\.googletagmanager\.com/gtag/js[^>]*>.*?</script>',
        '<!-- Google Analytics removido -->',
        html_content,
        flags=re.DOTALL
    )

    # Remover script inline de gtag configuration
    html_content = re.sub(
        r'<script[^>]*id="google_gtagjs-js-after"[^>]*>.*?</script>',
        '<!-- Google Analytics config removido -->',
        html_content,
        flags=re.DOTALL
    )

    # Remover cualquier referencia a Google Tag Manager
    html_content = re.sub(
        r'<link[^>]*href=["\'][^"\']*googletagmanager[^"\']*["\'][^>]*>',
        '<!-- Google Tag Manager link removido -->',
        html_content
    )

    # Remover dns-prefetch de Google Tag Manager
    html_content = re.sub(
        r'<link rel=["\']dns-prefetch["\'] href=["\']//www\.googletagmanager\.com["\'] />',
        '<!-- Google Tag Manager DNS prefetch removido -->',
        html_content
    )

    # Remover meta tag de google-site-verification
    html_content = re.sub(
        r'<meta name="google-site-verification"[^>]*>',
        '<!-- Google Site Verification removido -->',
        html_content
    )

    # Remover Site Kit generator tag
    html_content = re.sub(
        r'<meta name="generator" content="Site Kit by Google[^"]*" />',
        '<!-- Site Kit generator tag removido -->',
        html_content
    )

    # Remover Google Tag Manager inline scripts
    html_content = re.sub(
        r'<script[^>]*>.*?googletagmanager\.com/gtm\.js.*?</script>',
        '<!-- Google Tag Manager inline script removido -->',
        html_content,
        flags=re.DOTALL
    )

    # Remover noscript iframe de Google Tag Manager
    html_content = re.sub(
        r'<noscript>.*?<iframe[^>]*googletagmanager\.com/ns\.html[^>]*>.*?</iframe>.*?</noscript>',
        '<!-- Google Tag Manager noscript removido -->',
        html_content,
        flags=re.DOTALL
    )

    # Limpiar referencias de Google Ads en atributos data
    html_content = re.sub(
        r'"gads":"AW-\d+/[^"]*"',
        '"gads":""',
        html_content
    )

    return html_content

if __name__ == "__main__":
    input_file = "trasladosiguazutours.com/index.html"
    output_file = "trasladosiguazutours.com/index.html.bak"

    print(f"Leyendo {input_file}...")
    with open(input_file, 'r', encoding='utf-8') as f:
        html = f.read()

    print("Creando backup...")
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html)

    print("Limpiando tracking scripts...")
    cleaned_html = remove_tracking_scripts(html)

    print(f"Escribiendo archivo limpio...")
    with open(input_file, 'w', encoding='utf-8') as f:
        f.write(cleaned_html)

    print("¡Listo! Tracking scripts eliminados.")
    print(f"Backup guardado en: {output_file}")
