#!/usr/bin/env python3
"""
Script para deshabilitar el formulario de contacto (solo visual)
"""

import re

def disable_contact_form(html_content):
    """
    Deshabilita el formulario de contacto agregando atributos disabled
    y removiendo scripts de validación
    """
    # Deshabilitar inputs de texto
    html_content = re.sub(
        r'(<input[^>]*class="forminator-input[^"]*"[^>]*)(>)',
        r'\1 disabled\2',
        html_content
    )

    # Deshabilitar textarea
    html_content = re.sub(
        r'(<textarea[^>]*class="forminator-textarea"[^>]*)(>)',
        r'\1 disabled\2',
        html_content
    )

    # Deshabilitar botón de envío
    html_content = re.sub(
        r'(<button[^>]*class="forminator-button forminator-button-submit"[^>]*)(>)',
        r'\1 disabled style="opacity: 0.5; cursor: not-allowed;"\2',
        html_content
    )

    # Remover action del formulario
    html_content = re.sub(
        r'(<form[^>]*id="forminator-module-236"[^>]*)(method="post")',
        r'\1',
        html_content
    )

    # Remover script de validación de forminator
    html_content = re.sub(
        r'<script[^>]*src="[^"]*forminator[^"]*jquery\.validate[^"]*"[^>]*>.*?</script>',
        '<!-- Forminator validation script removido -->',
        html_content,
        flags=re.DOTALL
    )

    # Remover scripts de forminator frontend
    html_content = re.sub(
        r'<script[^>]*id="forminator-form-js"[^>]*>.*?</script>',
        '<!-- Forminator form script removido -->',
        html_content,
        flags=re.DOTALL
    )

    html_content = re.sub(
        r'<script[^>]*src="[^"]*forminator[^"]*forminator-form\.min\.js[^"]*"[^>]*>.*?</script>',
        '<!-- Forminator form min script removido -->',
        html_content,
        flags=re.DOTALL
    )

    # Remover script de front scripts
    html_content = re.sub(
        r'<script[^>]*src="[^"]*forminator[^"]*front\.multi\.min\.js[^"]*"[^>]*>.*?</script>',
        '<!-- Forminator front scripts removido -->',
        html_content,
        flags=re.DOTALL
    )

    # Remover script de intlTelInput
    html_content = re.sub(
        r'<script[^>]*src="[^"]*forminator[^"]*intlTelInput[^"]*"[^>]*>.*?</script>',
        '<!-- Forminator intlTelInput removido -->',
        html_content,
        flags=re.DOTALL
    )

    # Remover script inline de ajax de forminator
    html_content = re.sub(
        r'<script[^>]*>jQuery\(function\(\) \{jQuery\.ajax\(\{url: [^}]*forminator_get_nonce[^}]*\}\);\}\)</script>',
        '<!-- Forminator AJAX nonce script removido -->',
        html_content
    )

    # Remover variable ForminatorFront
    html_content = re.sub(
        r'<script[^>]*id="forminator-front-scripts-js-extra"[^>]*>.*?var ForminatorFront = .*?</script>',
        '<!-- Forminator front config removido -->',
        html_content,
        flags=re.DOTALL
    )

    return html_content

if __name__ == "__main__":
    input_file = "trasladosiguazutours.com/index.html"

    print(f"Leyendo {input_file}...")
    with open(input_file, 'r', encoding='utf-8') as f:
        html = f.read()

    print("Deshabilitando formulario de contacto...")
    modified_html = disable_contact_form(html)

    print(f"Escribiendo archivo actualizado...")
    with open(input_file, 'w', encoding='utf-8') as f:
        f.write(modified_html)

    print("¡Listo! Formulario deshabilitado (solo visual).")
