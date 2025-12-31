# Guía de Desarrollo

## Configuración del Entorno Local

### Requisitos Previos

- Python 3.7 o superior
- Git
- pip

### Instalación para Desarrollo

1. **Clona el repositorio**

```bash
git clone https://github.com/tuusuario/instagram-followers-analysis.git
cd instagram-followers-analysis
```

2. **Crea un entorno virtual**

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python -m venv venv
source venv/bin/activate
```

3. **Instala en modo desarrollo**

```bash
pip install -e .
pip install -r requirements.txt
```

## Estructura de Carpetas

```
instagram-followers-analysis/
├── src/instagram_analyzer/      # Código fuente principal
│   ├── __init__.py             # Inicialización del paquete
│   ├── scraper.py              # Lógica de extracción
│   └── utils.py                # Funciones auxiliares
├── examples/                    # Ejemplos de uso
│   └── main.py                 # Script de ejemplo
├── tests/                       # Tests unitarios
│   ├── __init__.py
│   └── test_scraper.py
├── data/                        # Archivos de salida (Excel)
├── .github/workflows/           # CI/CD con GitHub Actions
├── requirements.txt             # Dependencias
├── setup.py                     # Configuración del paquete
├── README.md                    # Documentación principal
├── CONTRIBUTING.md              # Guía de contribución
└── LICENSE                      # Licencia MIT
```

## Ejecutar Tests

```bash
# Todos los tests
python -m pytest tests/

# Tests con verbose
python -m pytest tests/ -v

# Con cobertura
pytest tests/ --cov=src
```

## Ejecutar la Herramienta

```bash
# Opción 1: Con el script de ejemplo
python examples/main.py

# Opción 2: Importar y usar en tu código
from instagram_analyzer import create_file

df = create_file('salida.xlsx', 'file:///ruta/archivo.html')
```

## Convenciones de Código

- **Nombre de variables**: snake_case
- **Nombre de clases**: PascalCase
- **Nombre de constantes**: UPPER_SNAKE_CASE
- **Docstrings**: Google style
- **Línea máxima**: 100 caracteres

## Hacer un Pull Request

1. Fork el repositorio
2. Crea una rama: `git checkout -b feature/tu-feature`
3. Haz commit: `git commit -am 'Agrega tu feature'`
4. Push: `git push origin feature/tu-feature`
5. Abre un Pull Request en GitHub

## Problemas Comunes

### Error: ModuleNotFoundError: No module named 'instagram_analyzer'

**Solución:** Instala en modo desarrollo:
```bash
pip install -e .
```

### Error: FileNotFoundError al ejecutar main.py

**Solución:** Actualiza las rutas en `examples/main.py`:
```python
FOLLOWERS_HTML = r'file:///C:/tu/ruta/followers_1.html'
FOLLOWING_HTML = r'file:///C:/tu/ruta/following.html'
```

### Las fechas no se formatean correctamente

**Solución:** Verifica que el formato de fecha sea similar a:
```
ene 15, 2023, 10:30 PM
```

## Contacto y Soporte

Para reportar bugs o pedir features, abre un issue en GitHub.
