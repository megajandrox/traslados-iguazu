#!/usr/bin/env python3
"""
Script para copiar archivos removiendo query parameters del nombre
"""

import os
import shutil
import re

def remove_query_params_from_filenames(root_dir):
    """
    Copia archivos que tienen ? en el nombre a versiones sin query params
    """
    count = 0
    for dirpath, dirnames, filenames in os.walk(root_dir):
        for filename in filenames:
            if '?' in filename:
                # Ruta completa del archivo original
                original_path = os.path.join(dirpath, filename)

                # Nuevo nombre sin query parameters
                new_filename = re.sub(r'\?.*$', '', filename)
                new_path = os.path.join(dirpath, new_filename)

                # Copiar si no existe
                if not os.path.exists(new_path):
                    shutil.copy2(original_path, new_path)
                    count += 1
                    print(f"Copiado: {filename} -> {new_filename}")

    return count

if __name__ == "__main__":
    root_directory = "trasladosiguazutours.com"

    print("Buscando archivos con query parameters en nombres...")
    total = remove_query_params_from_filenames(root_directory)

    print(f"\n¡Listo! {total} archivos copiados sin query parameters.")
