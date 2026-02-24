import cv2
from pyzbar.pyzbar import decode
import numpy as np
import time
import winsound  # Librería nativa de Windows para sonidos
from database import init_db, save_barcode

# Inicializar la base de datos
init_db()

# Inicializar la captura de video desde la cámara
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: No se pudo abrir la cámara.")
    exit()

print("Lector mejorado iniciado.")
print("Zona de detección activa. Presiona 'q' para salir.")

# Configuración de tiempo para el retraso entre escaneos
last_scan_time = 0
SCAN_DELAY = 1.0  # 1 segundo de espera entre escaneos

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Obtener dimensiones del frame para calcular el ROI (Zona de Interés)
    height, width, _ = frame.shape
    
    # Definir un rectángulo central (el 40% del área central)
    roi_width, roi_height = int(width * 0.4), int(height * 0.4)
    x1 = (width - roi_width) // 2
    y1 = (height - roi_height) // 2
    x2 = x1 + roi_width
    y2 = y1 + roi_height

    # Dibujar la "Zona de Detección" en el frame original (Visual)
    # Rectángulo blanco con grosor 2
    cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 255, 255), 2)
    cv2.putText(frame, "ZONA DE DETECCION", (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

    # Extraer el ROI para procesar solo esa área (Recorte)
    roi_frame = frame[y1:y2, x1:x2]

    # Decodificar solo en el área del ROI
    barcodes = decode(roi_frame)

    current_time = time.time()

    for barcode in barcodes:
        barcode_data = barcode.data.decode('utf-8')
        barcode_type = barcode.type

        # Verificar si ha pasado suficiente tiempo desde el último escaneo
        if (current_time - last_scan_time) > SCAN_DELAY:
            # Intentar guardar en la base de datos
            if save_barcode(barcode_data):
                print(f"✅ Código detectado en zona: {barcode_data}")
                
                # Feedback Sonoro: Pitido de sistema (Frecuencia, Duración ms)
                winsound.Beep(1000, 200) 
                
                last_scan_time = current_time

        # Dibujar rectángulo en el frame original (ajustando coordenadas del ROI al frame)
        (rx, ry, rw, rh) = barcode.rect
        cv2.rectangle(frame, (x1 + rx, y1 + ry), (x1 + rx + rw, y1 + ry + rh), (0, 255, 0), 2)
        cv2.putText(frame, f"{barcode_type}: {barcode_data}", (x1 + rx, y1 + ry - 10), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    # Mostrar el video final
    cv2.imshow('Lector Preciso con Zona de Deteccion', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print("Lector finalizado.")
