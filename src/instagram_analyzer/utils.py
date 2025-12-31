"""
Utilidades para el análisis de seguidores de Instagram
"""

import os
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


def validate_file_path(file_path: str) -> bool:
    """
    Valida que el directorio de salida existe.
    Si no existe, lo crea.
    
    Args:
        file_path (str): Ruta del archivo de salida
        
    Returns:
        bool: True si el directorio es válido/creado, False si no
    """
    try:
        directory = os.path.dirname(file_path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory, exist_ok=True)
            logger.info(f"Directorio creado: {directory}")
        return True
    except Exception as e:
        logger.error(f"Error validando ruta: {str(e)}")
        return False


def validate_url(url: str) -> bool:
    """
    Valida que la URL/ruta es accesible.
    
    Args:
        url (str): URL o ruta local al archivo
        
    Returns:
        bool: True si es accesible, False si no
    """
    try:
        if url.startswith('file://'):
            # Convertir file:// URL a ruta local
            file_path = url.replace('file:///', '').replace('file://', '')
            file_path = file_path.replace('%20', ' ')
            
            if not os.path.exists(file_path):
                logger.error(f"Archivo no encontrado: {file_path}")
                return False
                
            return True
        return True
    except Exception as e:
        logger.error(f"Error validando URL: {str(e)}")
        return False


def get_file_size(file_path: str) -> int:
    """
    Obtiene el tamaño de un archivo en bytes.
    
    Args:
        file_path (str): Ruta del archivo
        
    Returns:
        int: Tamaño en bytes, -1 si hay error
    """
    try:
        return os.path.getsize(file_path)
    except Exception as e:
        logger.error(f"Error obteniendo tamaño: {str(e)}")
        return -1
