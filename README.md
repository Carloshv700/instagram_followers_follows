# Instagram Followers Analysis 📊

Una herramienta simple y poderosa para analizar y exportar tus seguidores y seguidos de Instagram a un archivo Excel.

## ✨ Características

- ✅ Extrae datos de seguidores desde archivo HTML de Instagram
- ✅ Extrae datos de seguidos desde archivo HTML de Instagram
- ✅ Convierte fechas de múltiples formatos automáticamente
- ✅ Exporta datos a Excel (.xlsx) con formato
- ✅ Interfaz simple y fácil de usar
- ✅ Manejo robusto de errores

## 📋 Requisitos

- Python 3.7+
- pip

## 🚀 Instalación

### 1. Clona o descarga el repositorio

```bash
git clone https://github.com/tuusuario/instagram-followers-analysis.git
cd instagram-followers-analysis
```

### 2. Crea un entorno virtual (recomendado)

**En Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**En macOS/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Instala las dependencias

```bash
pip install -r requirements.txt
```

## 📥 Cómo obtener tus datos de Instagram

1. Ve a https://accountscenter.instagram.com/info_and_permissions/dyi/
2. Haz clic en "Descargar información"
3. Selecciona "Descargar" y espera a que se procese
4. Descarga el archivo ZIP
5. Extrae el contenido
6. Localiza la carpeta: `connections/followers_and_following/`
7. Ahí encontrarás: `followers_1.html` y `following.html`

## 💻 Uso

### Método 1: Usar el archivo de ejemplo

```bash
cd examples
python main.py
```

### Método 2: Usar en tu código

```python
from instagram_analyzer import create_file

# Exportar seguidores
followers_df = create_file(
    'seguidores.xlsx',
    r'file:///C:/ruta/a/followers_1.html'
)

# Exportar seguidos
following_df = create_file(
    'seguidos.xlsx',
    r'file:///C:/ruta/a/following.html'
)
```

## 📊 Estructura de salida

El archivo Excel tendrá las siguientes columnas:

| Columna | Descripción |
|---------|-------------|
| `user_name` | Nombre de usuario |
| `link` | Enlace al perfil de Instagram |
| `fecha_desde_que_me_sigue_sin_formato` | Fecha sin formato (original) |
| `fecha_desde_que_me_sigue_con_formato` | Fecha formateada como datetime |

## 🧪 Tests

Para ejecutar los tests:

```bash
python -m pytest tests/
```

## 📦 Estructura del Proyecto

```
instagram-followers-analysis/
├── .gitignore
├── README.md
├── requirements.txt
├── setup.py
├── src/
│   └── instagram_analyzer/
│       ├── __init__.py
│       ├── scraper.py
│       └── utils.py
├── examples/
│   └── main.py
├── tests/
│   ├── __init__.py
│   └── test_scraper.py
└── data/
    └── .gitkeep
```

## 🔧 Configuración personalizada

Edita `examples/main.py` para cambiar:

- Rutas de los archivos HTML de entrada
- Rutas de los archivos Excel de salida
- Procesar solo seguidores o solo seguidos

## ⚠️ Notas importantes

- Los archivos HTML deben estar en las rutas correctas
- Usa rutas con `r''` (raw strings) para evitar problemas de caracteres
- Las fechas se convierten a formato estándar Python `datetime`
- Si hay errores en algunos registros, se mostrarán en los logs pero el proceso continuará

## 🐛 Troubleshooting

**Error: "FileNotFoundError"**
- Verifica que la ruta al archivo HTML sea correcta
- Usa `file:///` al inicio de la ruta

**Error: "No se encuentran elementos"**
- Descarga nuevamente los datos de Instagram
- Verifica que el archivo HTML no esté corrupto

## 📝 Licencia

MIT License - puedes usar este código libremente

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el repositorio
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 💬 Contacto

Si tienes preguntas o sugerencias, abre un issue en el repositorio.

---

**Creado con ❤️ para la comunidad de Python**
