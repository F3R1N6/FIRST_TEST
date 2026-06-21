# GeoScan Ingeniería — Sitio web local (Flask)

Sitio web completo y funcional para una empresa de fotogrametría, BIM,
topografía, drones y gemelos digitales. Incluye navegación real entre
páginas, fichas de detalle por servicio y curso, y un **cotizador
funcional** que calcula precios con reglas de negocio reales.

---

## 1. Requisitos

- Python 3.9 o superior
- pip

## 2. Instalación

Abre una terminal dentro de esta carpeta (`geoscan/`) y ejecuta:

```bash
pip install -r requirements.txt
```

(Si usas Linux/Mac y tu sistema lo exige, puede que necesites:
`pip install -r requirements.txt --break-system-packages`)

## 3. Ejecutar el sitio

```bash
python app.py
```

Verás algo como:

```
 * Running on http://127.0.0.1:5000
```

Abre esa dirección (**http://127.0.0.1:5000**) en tu navegador. El sitio
queda corriendo en tu computador, no necesita internet para funcionar,
excepto para cargar las tipografías de Google Fonts (si no hay internet,
el sitio usa una tipografía de respaldo automáticamente, sin romperse).

Para detenerlo, vuelve a la terminal y presiona Ctrl + C.

---

## 4. Estructura del proyecto

```
geoscan/
├── app.py                  ← Rutas de Flask (todas las páginas del sitio)
├── data.py                 ← Servicios, cursos, precios y lógica del cotizador
├── generate_assets.py      ← Genera las imágenes SVG (ya ejecutado, no es necesario volver a correrlo)
├── requirements.txt
├── static/
│   ├── css/style.css       ← Todo el diseño visual del sitio
│   ├── js/main.js          ← Menú móvil + interacciones del cotizador
│   └── img/*.svg           ← Imágenes generadas (drone, BIM, gemelo digital, etc.)
└── templates/
    ├── base.html           ← Estructura común (nav + footer)
    ├── home.html           ← Página principal
    ├── servicios.html / servicio_detalle.html
    ├── cursos.html / curso_detalle.html
    ├── proyectos.html
    ├── tecnologia.html
    ├── contacto.html
    ├── cotizador.html / cotizador_enviado.html
    └── 404.html
```

---

## 5. Cómo personalizar el sitio con tu información real

### 5.1 Nombre de la empresa, teléfono, WhatsApp, correo
Edita el diccionario EMPRESA en data.py:

```python
EMPRESA = {
    "nombre": "GeoScan Ingeniería",      # <- cambia esto
    "telefono": "+57 300 000 0000",      # <- tu número real
    "whatsapp": "573000000000",          # <- formato sin "+", sin espacios
    "email": "contacto@geoscan-ingenieria.com",
    "ciudad": "Bogotá, Colombia",
    ...
}
```

### 5.2 Servicios (textos, precios, entregables)
Cada servicio vive en el diccionario SERVICES de data.py. Puedes
editar directamente:
- resumen / descripcion_larga: los textos que se muestran
- entregables: lista de checks que aparecen en la página de detalle
- aplicaciones: tags de sectores donde aplica
- precio_base, precio_por_unidad, min_unidades: estos tres valores
  alimentan el cotizador automáticamente, no necesitas tocar el cotizador
  para cambiar precios.

### 5.3 Cursos
Edita la lista COURSES en data.py, mismo patrón: nombre,
descripción, horas, modalidad, temario y precio.

### 5.4 Reemplazar las imágenes por fotos/videos reales
Las imágenes actuales son ilustraciones SVG generadas para que el sitio
se vea completo sin depender de internet. Cuando tengas tus propias fotos
o videos:

1. Coloca tus archivos en static/img/ (o static/video/ si agregas videos).
2. En las plantillas HTML (carpeta templates/), busca las líneas con
   url_for('static', filename='img/...') y cambia el nombre de archivo
   por el tuyo, por ejemplo:
   ```html
   <img src="{{ url_for('static', filename='img/mi-foto-real.jpg') }}" alt="...">
   ```
3. Para video de fondo en el hero, puedes reemplazar la etiqueta <img class="hero-bg">
   en templates/home.html por un <video> con autoplay, loop y muted.

### 5.5 Lógica de precios del cotizador
La función calcular_cotizacion() en data.py documenta las reglas:
costo base + (cantidad x precio por unidad), con recargos por urgencia
(estándar / prioritaria +25% / urgente +50%) y por entregables extra (+8%
cada uno). Puedes ajustar estos porcentajes directamente en esa función.

---

## 6. Conectar el formulario de contacto y el cotizador a tu correo real

Actualmente, al enviar el formulario de contacto o una cotización, el
sitio simula el envío (muestra un mensaje de confirmación) pero no
manda correos reales, esto evita que necesites credenciales SMTP para
poder probar el sitio de inmediato.

Para conectarlo a tu correo real, lo más simple es usar Flask-Mail
o una API como SendGrid o Resend. Si quieres, puedo ayudarte a integrarlo
cuando tengas decidido qué proveedor de correo usar.

---

## 7. Siguientes pasos sugeridos

- [ ] Reemplazar nombre, teléfono, WhatsApp y correo en data.py
- [ ] Revisar y ajustar los precios de cada servicio y curso
- [ ] Reemplazar las imágenes SVG por fotos/videos reales de tus proyectos
- [ ] Conectar el formulario de contacto a tu correo o CRM
- [ ] Cuando esté listo, desplegarlo en un hosting (Render, Railway,
      PythonAnywhere o un VPS) para que sea accesible desde internet
