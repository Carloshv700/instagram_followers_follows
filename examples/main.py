"""
Ejemplo de uso de instagram-followers-analysis

Este script muestra cómo usar la librería para exportar tus seguidores
y seguidos de Instagram a archivos Excel.

ANTES DE EJECUTAR:
1. Descarga tus datos de Instagram desde:
   https://accountscenter.instagram.com/info_and_permissions/dyi/
   
2. Extrae el archivo descargado

3. Busca la carpeta: connections/followers_and_following/
   
4. Actualiza las rutas FOLLOWERS_HTML y FOLLOWING_HTML con las rutas correctas
"""

import os
import sys

# Agregar la carpeta src al path para poder importar el módulo
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from instagram_analyzer import create_file

# ==================== CONFIGURACIÓN ====================

# Actualiza estas rutas con la ubicación de tus archivos HTML
FOLLOWERS_HTML = r'file:///C:/Users/Carlos/Downloads/Instagram Stats/connections/followers_and_following/followers_1.html'
FOLLOWING_HTML = r'file:///C:/Users/Carlos/Downloads/Instagram Stats/connections/followers_and_following/following.html'

# Directorio donde se guardarán los archivos Excel
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')

# =========================================================

def main():
    """Función principal"""
    
    # Crear directorio de salida si no existe
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    print("=" * 60)
    print("   Instagram Followers Analysis Tool")
    print("=" * 60)
    
    # Analizar seguidores
    print("\n[*] Procesando SEGUIDORES...")
    print("-" * 60)
    try:
        followers_output = os.path.join(OUTPUT_DIR, 'seguidores.xlsx')
        followers_df = create_file(followers_output, FOLLOWERS_HTML)
        print(f"[+] Seguidores exportados correctamente")
        print(f"    Guardado en: {followers_output}")
        print(f"    Total de registros: {len(followers_df)}")
    except Exception as e:
        print(f"[-] Error procesando seguidores:")
        print(f"    {str(e)}")
        print(f"    Verifica que la ruta sea correcta")
    
    # Analizar seguidos
    print("\n[*] Procesando SEGUIDOS...")
    print("-" * 60)
    try:
        following_output = os.path.join(OUTPUT_DIR, 'seguidos.xlsx')
        following_df = create_file(following_output, FOLLOWING_HTML)
        print(f"[+] Seguidos exportados correctamente")
        print(f"    Guardado en: {following_output}")
        print(f"    Total de registros: {len(following_df)}")
    except Exception as e:
        print(f"[-] Error procesando seguidos:")
        print(f"    {str(e)}")
        print(f"    Verifica que la ruta sea correcta")
    
    print("\n" + "=" * 60)
    print("[+] Analisis completado")
    print("=" * 60)


if __name__ == '__main__':
    main()
