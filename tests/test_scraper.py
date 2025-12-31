"""
Tests para las funciones de scraping de Instagram
"""

import unittest
import sys
import os
from datetime import datetime

# Agregar la carpeta src al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from instagram_analyzer.scraper import format_instagram_date


class TestFormatInstagramDate(unittest.TestCase):
    """Tests para la función de formateo de fechas"""
    
    def test_format_spanish_january(self):
        """Prueba conversión de enero en español"""
        result = format_instagram_date('ene 15, 2023, 10:30 PM')
        expected = datetime(2023, 1, 15, 22, 30)
        self.assertEqual(result, expected)
    
    def test_format_spanish_december(self):
        """Prueba conversión de diciembre en español"""
        result = format_instagram_date('dic 25, 2022, 3:45 AM')
        expected = datetime(2022, 12, 25, 3, 45)
        self.assertEqual(result, expected)
    
    def test_format_spanish_april(self):
        """Prueba conversión de abril en español"""
        result = format_instagram_date('abr 10, 2021, 5:20 PM')
        expected = datetime(2021, 4, 10, 17, 20)
        self.assertEqual(result, expected)
    
    def test_format_afternoon(self):
        """Prueba conversión de hora en la tarde"""
        result = format_instagram_date('may 01, 2023, 2:15 PM')
        expected = datetime(2023, 5, 1, 14, 15)
        self.assertEqual(result, expected)
    
    def test_format_morning(self):
        """Prueba conversión de hora en la mañana"""
        result = format_instagram_date('jun 20, 2023, 8:00 AM')
        expected = datetime(2023, 6, 20, 8, 0)
        self.assertEqual(result, expected)
    
    def test_format_midnight(self):
        """Prueba conversión de medianoche"""
        result = format_instagram_date('jul 01, 2023, 12:00 AM')
        expected = datetime(2023, 7, 1, 0, 0)
        self.assertEqual(result, expected)
    
    def test_format_noon(self):
        """Prueba conversión de mediodía"""
        result = format_instagram_date('aug 15, 2023, 12:00 PM')
        expected = datetime(2023, 8, 15, 12, 0)
        self.assertEqual(result, expected)
    
    def test_case_insensitive(self):
        """Prueba que la conversión es insensible a mayúsculas"""
        result = format_instagram_date('ENE 15, 2023, 10:30 PM')
        expected = datetime(2023, 1, 15, 22, 30)
        self.assertEqual(result, expected)


class TestInstagramAnalyzer(unittest.TestCase):
    """Tests generales para el analizador"""
    
    def test_imports(self):
        """Verifica que los imports funcionan correctamente"""
        try:
            from instagram_analyzer import create_file
            self.assertIsNotNone(create_file)
        except ImportError:
            self.fail("No se puede importar create_file")


if __name__ == '__main__':
    unittest.main()
