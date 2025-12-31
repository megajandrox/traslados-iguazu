#!/usr/bin/env python3
"""
Script para convertir URLs absolutas a rutas relativas en el HTML
"""

import re

def fix_absolute_urls(html_content):
    """
    Convierte URLs absolutas de trasladosiguazutours.com a rutas relativas
    """
    # Reemplazar URLs absolutas en atributos src
    html_content = re.sub(
        r'src=["\']https://trasladosiguazutours\.com/',
        'src="',
        html_content
    )

    # Reemplazar URLs absolutas en atributos href
    html_content = re.sub(
        r'href=["\']https://trasladosiguazutours\.com/',
        'href="',
        html_content
    )

    # Reemplazar URLs absolutas en srcset
    html_content = re.sub(
        r'srcset=["\']https://trasladosiguazutours\.com/',
        'srcset="',
        html_content
    )

    # Reemplazar URLs absolutas dentro de srcset con múltiples valores
    html_content = re.sub(
        r'https://trasladosiguazutours\.com/([^,\s"\']+)',
        r'\1',
        html_content
    )

    # Reemplazar URLs en data-attributes
    html_content = re.sub(
        r'data-[a-z-]+=["\']https://trasladosiguazutours\.com/',
        lambda m: m.group(0).replace('https://trasladosiguazutours.com/', ''),
        html_content
    )

    # Reemplazar URLs en estilos inline
    html_content = re.sub(
        r'url\(["\']?https://trasladosiguazutours\.com/',
        'url(',
        html_content
    )

    # Remover query parameters de src
    html_content = re.sub(
        r'src="([^"]+\.(js|css))\?ver=[^"]*"',
        r'src="\1"',
        html_content
    )

    # Remover query parameters de href para CSS
    html_content = re.sub(
        r'href="([^"]+\.css)\?ver=[^"]*"',
        r'href="\1"',
        html_content
    )

    return html_content

if __name__ == "__main__":
    input_file = "trasladosiguazutours.com/index.html"

    print(f"Leyendo {input_file}...")
    with open(input_file, 'r', encoding='utf-8') as f:
        html = f.read()

    print("Convirtiendo URLs absolutas a relativas...")
    fixed_html = fix_absolute_urls(html)

    print(f"Escribiendo archivo actualizado...")
    with open(input_file, 'w', encoding='utf-8') as f:
        f.write(fixed_html)

    print("¡Listo! URLs convertidas a relativas.")

    # Contar cambios
    original_count = html.count('https://trasladosiguazutours.com/')
    fixed_count = fixed_html.count('https://trasladosiguazutours.com/')
    print(f"URLs absolutas encontradas: {original_count}")
    print(f"URLs absolutas restantes: {fixed_count}")
    print(f"URLs convertidas: {original_count - fixed_count}")
