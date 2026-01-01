# 🚀 Guía Rápida - Instagram Followers Analysis

## Inicio en 5 minutos

### 1️⃣ Obtén tus datos de Instagram

1. Visita: https://accountscenter.instagram.com/info_and_permissions/dyi/
2. Descarga tu información de Instagram (formato JSON o HTML)
3. Extrae el archivo ZIP descargado
4. Busca la carpeta: `connections/followers_and_following/`
5. Deberías ver archivos como `followers_1.html`, `following.html`, etc.

### 2️⃣ Configura las rutas

Abre el archivo `examples/main.py` y actualiza estas líneas con tus rutas:

```python
FOLLOWERS_HTML = r'file:///C:/Users/TuUsuario/Downloads/Instagram_Data/connections/followers_and_following/followers_1.html'
FOLLOWING_HTML = r'file:///C:/Users/TuUsuario/Downloads/Instagram_Data/connections/followers_and_following/following.html'
```

💡 **Nota**: Usa barras diagonales `/` incluso en Windows, o duplica las barras invertidas: `C:\\Users\\...`

### 3️⃣ Ejecuta el script

```bash
python examples/main.py
```

### 4️⃣ Espera los resultados

Los archivos Excel se crearán en la carpeta `data/`:
- `seguidores.xlsx` - Lista de tus seguidores
- `seguidos.xlsx` - Lista de personas que sigues

## 📊 Contenido de los archivos Excel

Cada archivo contiene 4 columnas:

| Columna | Descripción |
|---------|-----------|
| `user_name` | Nombre de usuario de Instagram |
| `link` | Enlace al perfil del usuario |
| `fecha_desde_que_me_sigue_sin_formato` | Fecha original del HTML |
| `fecha_desde_que_me_sigue_con_formato` | Fecha convertida a formato estándar |

## ✅ Solución de problemas

### Error: "No such file or directory"
- Verifica que la ruta en `main.py` sea correcta
- Asegúrate de usar barras diagonales `/` o `\\` en Windows

### Error: "No se encontraron registros"
- El archivo HTML podría estar vacío o corrupto
- Descarga nuevamente tus datos desde Instagram

### Error de codificación o caracteres especiales
- Es normal, el script ignora los registros con errores
- Los datos válidos seguirán siendo exportados

## 🔧 Uso avanzado

### Importar como módulo Python

```python
from instagram_analyzer import create_file

# Exportar seguidores a Excel
df = create_file('mis_seguidores.xlsx', 'file:///path/to/followers.html')
print(f"Se exportaron {len(df)} registros")
```

### Ejecutar tests

```bash
python -m pytest tests/ -v
```

## 📝 Ejemplo completo

```python
import os
from instagram_analyzer import create_file

# Rutas
followers_html = 'file:///C:/mis_datos/followers_1.html'
output_file = 'seguidores_export.xlsx'

# Procesar
try:
    df = create_file(output_file, followers_html)
    print(f"✓ {len(df)} registros exportados a {output_file}")
except Exception as e:
    print(f"✗ Error: {e}")
```

## 🤝 Contribuir

¿Encontraste un bug o tienes una sugerencia?
- Abre un issue en GitHub
- Lee [CONTRIBUTING.md](CONTRIBUTING.md) para más detalles

## 📄 Licencia

MIT License - ver [LICENSE](LICENSE) para más detalles
