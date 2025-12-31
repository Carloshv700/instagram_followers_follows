# Preguntas Frecuentes (FAQ)

## Instalación y Setup

### P: ¿Cómo instalo el proyecto?
**R:** Sigue estos pasos:
```bash
git clone https://github.com/tuusuario/instagram-followers-analysis.git
cd instagram-followers-analysis
python -m venv venv
venv\Scripts\activate  # En Windows
pip install -r requirements.txt
```

### P: ¿Qué versión de Python necesito?
**R:** Python 3.7 o superior. Recomendamos 3.9+

### P: ¿Cómo obtengo mis archivos HTML de Instagram?
**R:** 
1. Ve a https://accountscenter.instagram.com/info_and_permissions/dyi/
2. Haz clic en "Solicitar descarga"
3. Selecciona "Descargar" (puedes elegir el rango de fechas)
4. Espera a que se procese (puede tomar horas)
5. Descarga el ZIP
6. Busca en: `connections/followers_and_following/`

## Uso

### P: ¿Cómo uso la herramienta?
**R:** Opción 1 - Script de ejemplo:
```bash
python examples/main.py
```

Opción 2 - En tu código:
```python
from instagram_analyzer import create_file
df = create_file('seguidores.xlsx', r'file:///C:/ruta/followers_1.html')
```

### P: ¿Cómo configuro las rutas en main.py?
**R:** Edita estas líneas en `examples/main.py`:
```python
FOLLOWERS_HTML = r'file:///C:/tu/ruta/followers_1.html'
FOLLOWING_HTML = r'file:///C:/tu/ruta/following.html'
```

### P: ¿Qué columnas tiene el archivo de salida?
**R:** Cuatro columnas:
- `user_name`: Nombre del usuario
- `link`: Enlace al perfil
- `fecha_desde_que_me_sigue_sin_formato`: Fecha original
- `fecha_desde_que_me_sigue_con_formato`: Fecha como DateTime

## Problemas y Soluciones

### P: Obtengo error "FileNotFoundError"
**R:** 
- Verifica que la ruta al archivo HTML es correcta
- Usa `r''` para las rutas (raw string)
- Asegúrate que el archivo existe
- Usa `file:///` al principio

### P: No encuentra ningún elemento HTML
**R:**
- Descarga nuevamente los datos de Instagram
- Verifica que el archivo HTML no está corrupto
- Abre el HTML en navegador para verificar
- Asegúrate de usar el formato correcto del archivo

### P: Las fechas no se convierten correctamente
**R:**
- Verifica el formato de fecha en el HTML (debe ser similar a "ene 15, 2023, 10:30 PM")
- Asegúrate de que el idioma es español o inglés
- Reporta el problema si el formato es diferente

### P: El archivo Excel se crea pero vacío
**R:**
- El archivo HTML podría no tener datos
- Verifica que descargaste correctamente los datos
- Intenta en otro navegador
- Usa las herramientas de desarrollador (F12) para inspeccionar el HTML

### P: ¿Cómo veo los logs?
**R:** Los logs se muestran en la consola. Verás mensajes como:
```
INFO - Descargando datos desde: file:///...
INFO - Encontrados 250 registros
INFO - ✓ Datos exportados a: seguidores.xlsx
```

## Características y Limitaciones

### P: ¿Puedo exportar datos filtrados (solo 2023)?
**R:** Puedes:
1. Descargar datos con rango de fechas desde Instagram
2. O filtrar el Excel después con Pandas

### P: ¿Es seguro? ¿Se envían datos a internet?
**R:** Completamente seguro. Todo se procesa localmente:
- Solo se leen archivos locales
- No se envía nada a internet
- No hay conexión a APIs de Instagram
- Puedes ejecutar sin conexión (excepto descarga inicial)

### P: ¿Funciona con otros idiomas?
**R:** Soporta español e inglés. Para otros idiomas, puedes modificar la función `format_instagram_date()` en `scraper.py`

### P: ¿Puedo exportar a otros formatos (CSV, JSON)?
**R:** El código actual usa Excel, pero puedes:
```python
# CSV
df.to_csv('seguidores.csv', index=False)

# JSON
df.to_json('seguidores.json')
```

## Contribución y Desarrollo

### P: ¿Cómo ejecuto los tests?
**R:**
```bash
python -m pytest tests/ -v
```

### P: ¿Cómo hago un Pull Request?
**R:**
1. Fork el repositorio
2. Crea una rama: `git checkout -b feature/mi-feature`
3. Haz cambios y commit: `git commit -am "Agregar feature"`
4. Push: `git push origin feature/mi-feature`
5. Abre Pull Request en GitHub

### P: ¿Dónde reporto bugs?
**R:** Abre un issue en GitHub con:
- Descripción clara del problema
- Pasos para reproducir
- Versión de Python
- Sistema operativo
- Logs de error completos

## Desempeño

### P: ¿Qué tan rápido procesa archivos?
**R:** Depende del tamaño:
- 1,000 registros: < 1 segundo
- 10,000 registros: 2-3 segundos
- 100,000 registros: 20-30 segundos

### P: ¿Cuál es el límite de registros?
**R:** Teóricamente no hay límite, pero:
- Excel tiene límite de ~1M de filas
- Tu RAM debe ser suficiente
- Instagram limita la descarga a periodos

---

¿No encuentras respuesta? Abre un issue en GitHub: https://github.com/tuusuario/instagram-followers-analysis/issues
