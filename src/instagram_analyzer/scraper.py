"""
Módulo para extraer y procesar datos de seguidores de Instagram
"""

import urllib.request as urllib2
from bs4 import BeautifulSoup
from datetime import datetime
import pandas as pd
from typing import Optional
import logging

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def create_file(file_path: str, url: str) -> Optional[pd.DataFrame]:
    """
    Extrae datos de seguidores/seguidos desde un archivo HTML de Instagram
    y los exporta a un archivo Excel.
    
    Args:
        file_path (str): Ruta del archivo Excel de salida
        url (str): URL o ruta al archivo HTML de Instagram
        
    Returns:
        pd.DataFrame: DataFrame con los datos extraídos
        
    Raises:
        Exception: Si hay error al descargar o procesar el archivo
        
    Example:
        >>> df = create_file('seguidores.xlsx', 'file:///C:/datos/followers_1.html')
        >>> print(f"Se exportaron {len(df)} registros")
    """
    try:
        logger.info(f"Descargando datos desde: {url}")
        response = urllib2.urlopen(url)
        html_doc = response.read()
        soup = BeautifulSoup(html_doc, 'html.parser')
        
        logger.info("Buscando elementos en HTML...")
        mydivs = soup.find_all("div", {"class": "_a6-p"})
        logger.info(f"Encontrados {len(mydivs)} registros")
        
        columns = [
            'user_name',
            'link',
            'fecha_desde_que_me_sigue_sin_formato',
            'fecha_desde_que_me_sigue_con_formato'
        ]
        
        df = pd.DataFrame(columns=columns)
        
        for idx, x in enumerate(mydivs):
            try:
                row = extract_user_data(x)
                df.loc[len(df)] = row
            except Exception as e:
                logger.warning(f"Error procesando registro {idx}: {str(e)}")
                continue
        
        df.to_excel(file_path, index=False)
        logger.info(f"✓ Datos exportados a: {file_path}")
        logger.info(f"✓ Total de registros: {len(df)}")
        
        return df
        
    except Exception as e:
        logger.error(f"Error al procesar archivo: {str(e)}")
        raise


def extract_user_data(element) -> list:
    """
    Extrae datos de usuario de un elemento HTML.
    
    Args:
        element: Elemento BeautifulSoup con datos del usuario
        
    Returns:
        list: Lista con [user_name, link, fecha_sin_formato, fecha_con_formato]
        
    Raises:
        AttributeError: Si no se encuentra algún elemento esperado
    """
    user_name = element.find('div').find('a').string
    link = element.find('div').find('a', href=True)['href']
    date_str = element.find('div').find_all('div')[1].string
    
    formatted_date = format_instagram_date(date_str)
    
    return [user_name, link, date_str, formatted_date]


def format_instagram_date(date_string: str) -> datetime:
    """
    Convierte formato de fecha de Instagram a datetime.
    
    Soporta múltiples idiomas (español, inglés, etc.)
    
    Args:
        date_string (str): Fecha en formato Instagram
        
    Returns:
        datetime: Objeto datetime formateado
        
    Example:
        >>> fecha = format_instagram_date('ene 15, 2023, 10:30 PM')
        >>> print(fecha)
        2023-01-15 22:30:00
    """
    # Diccionario de reemplazos para múltiples idiomas
    replacements = {
        'ago': 'aug',  # Agosto (inglés)
        'ene': 'jan',  # Enero
        'dic': 'dec',  # Diciembre
        'abr': 'apr',  # Abril
        'may': 'may',  # Mayo
        'jun': 'jun',  # Junio
        'jul': 'jul',  # Julio
        'sep': 'sep',  # Septiembre
        'oct': 'oct',  # Octubre
        'nov': 'nov',  # Noviembre
    }
    
    processed_date = date_string.lower()
    for es, en in replacements.items():
        processed_date = processed_date.replace(es, en)
    
    try:
        return datetime.strptime(processed_date, '%b %d, %Y, %I:%M %p')
    except ValueError as e:
        logger.error(f"Error al formatear fecha '{date_string}': {str(e)}")
        raise
