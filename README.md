# 🔍 Lector de Código de Barras

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Flask](https://img.shields.io/badge/Flask-Web-green)
![OpenCV](https://img.shields.io/badge/OpenCV-Visión%20computacional-green)

Aplicación completa para escanear códigos de barras 1D usando la cámara web y gestionarlos desde una interfaz web.

## 🚀 Abrir con un Clic

### Opción 1: GitHub Codespaces (Recomendado)
[![Abrir en GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://github.com/codespaces/new?repo=Crojor88/CODBAR)

> Con un clic puedes ejecutar el proyecto en la nube sin instalar nada.

### Opción 2: Ejecutar localmente

```bash
# 1. Clonar el repositorio
git clone https://github.com/Crojor88/CODBAR.git
cd CODBAR

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Ejecutar el lector de códigos de barras
python barcode_reader.py
```

---

## 📋 Funcionalidades

| Módulo | Descripción |
|--------|-------------|
| **Lector (barcode_reader.py)** | Escanea códigos de barras en tiempo real usando la webcam. Dibuja un recuadro de detección central. Emite un pitido al detectar un código y lo guarda en la base de datos. |
| **Web (app.py)** | Interfaz web para ver, editar y eliminar los productos escaneados. |

---

## 🛠️ Requisitos

- Python 3.8+
- Webcam
- Windows/Linux/Mac

### Dependencias
```
opencv-python
pyzbar
flask
```

---

## 📖 Cómo Usar

### 1. Ejecutar el Lector de Códigos

```bash
python barcode_reader.py
```

- Se abrirá una ventana con la cámara
- Coloca el código de barras en el recuadro central
- El sistema detectará el código, emitirá un pitido y lo guardará automáticamente
- Presiona **'q'** para salir

### 2. Ver los Productos Escaneados

```bash
python app.py
```

- Abre tu navegador en: `http://localhost:5000`
- Verás la lista de productos escaneados
- Puedes editar o eliminar cada producto

---

## 📁 Estructura del Proyecto

```
CODBAR/
├── app.py              # Servidor web Flask
├── barcode_reader.py   # Lector de códigos de barras
├── database.py         # Gestión de SQLite
├── requirements.txt    # Dependencias
├── index.html          # Interfaz (opcional)
├── style.css           # Estilos
├── templates/
│   └── manage.html     # Plantilla web
└── barcodes.db         # Base de datos (se crea automáticamente)
```

---

## 🖥️ Uso con GitHub Codespaces

1. Haz clic en el botón verde **"Abrir en GitHub Codespaces"**
2. Espera a que se cree el entorno
3. En la terminal ejecuta:
   ```bash
   pip install -r requirements.txt
   python barcode_reader.py
   ```

---

Desarrollado con ❤️
