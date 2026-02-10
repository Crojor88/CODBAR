# 🔍 Lector de Código de Barras 1D

![Python Version](https://img.shields.io/badge/python-3.x-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green.svg)
![License](https://img.shields.io/badge/license-MIT-lightgrey.svg)

Un lector de códigos de barras robusto y eficiente desarrollado en Python, que utiliza la potencia de **OpenCV** para el procesamiento de imágenes en tiempo real y **PyZbar** para la decodificación precisa de simbologías 1D.

## ⭐ Características

- 🎥 **Escaneo en tiempo real**: Procesa video directamente desde tu webcam.
- 🎯 **Detección Visual**: Dibuja rectángulos identificativos sobre los códigos detectados.
- ⌨️ **Interfaz Intuitiva**: Muestra el contenido del código directamente en el feed de video.
- ⚡ **Rápido y Ligero**: Optimizado para funcionar con baja latencia.

## 🛠️ Tecnologías

Este proyecto utiliza el siguiente stack tecnológico:

- **[Python](https://www.python.org/):** Lenguaje de programación principal.
- **[OpenCV (cv2)](https://opencv.org/):** Para la captura y manipulación de video.
- **[PyZbar](https://pypi.org/project/pyzbar/):** Para la decodificación de códigos de barras.
- **[NumPy](https://numpy.org/):** Para el procesamiento matemático de fotogramas.

## 🚀 Instalación y Uso

### Requisitos Previos

- Tener instalado Python 3.x.
- Una cámara/webcam conectada.

### Configuración

1. **Clona el repositorio:**
   ```bash
   git clone https://github.com/TU_USUARIO/TU_REPOSITORIO.git
   cd "Lector codigo de barras"
   ```

2. **Crea un entorno virtual (opcional pero recomendado):**
   ```bash
   python -m venv venv
   # En Windows
   source venv/Scripts/activate
   ```

3. **Instala las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

   > [!NOTE]
   > Dependiendo de tu sistema operativo, es posible que necesites instalar la librería compartida de `zbar`. Consulta la documentación de `pyzbar` para más detalles.

### Ejecución

Simplemente ejecuta el script principal:

```bash
python barcode_reader.py
```

Presiona la tecla **'q'** para cerrar la aplicación de forma segura.

---

Desarrollado con ❤️ para la comunidad de robótica e informática.
