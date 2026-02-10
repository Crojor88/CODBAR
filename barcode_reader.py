import cv2
from pyzbar.pyzbar import decode
import numpy as np

# Inicializar la captura de video desde la cámara (usualmente el índice 0)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: No se pudo abrir la cámara.")
    exit()

print("Cámara iniciada. Presiona 'q' en la ventana de video para salir.")

while True:
    # Capturar un fotograma de la cámara
    ret, frame = cap.read()
    if not ret:
        print("No se pudo recibir el fotograma. Saliendo...")
        break

    # Decodificar los códigos de barras en el fotograma
    # La función 'decode' de pyzbar devuelve una lista de objetos de código de barras
    barcodes = decode(frame)

    # Iterar sobre todos los códigos de barras detectados
    for barcode in barcodes:
        # Extraer los datos y el tipo de código de barras
        barcode_data = barcode.data.decode('utf-8')
        barcode_type = barcode.type

        # Imprimir la información en la consola
        print(f"Tipo: {barcode_type}, Datos: {barcode_data}")

        # Extraer las coordenadas del polígono que rodea el código de barras
        # y dibujar un rectángulo alrededor
        (x, y, w, h) = barcode.rect
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # Preparar el texto para mostrarlo en el video
        text = f"{barcode_type}: {barcode_data}"
        
        # Poner el texto encima del rectángulo
        cv2.putText(frame, text, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)


    # Mostrar el fotograma resultante en una ventana
    cv2.imshow('Lector de Código de Barras', frame)

    # Esperar 1 ms y verificar si se presionó la tecla 'q' para salir
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Liberar la captura de video y cerrar todas las ventanas de OpenCV
cap.release()
cv2.destroyAllWindows()
print("Recursos liberados y programa finalizado.")
