Descrición:Interfaz gráfica de Lovelace para la categoría RMRC en la competencia de TMR 2025
Desarrollado por: Kujo Askenaz
Fecha de creación:12/01/25
Última modificación:04/03/25
PLataforma:Raspberry Pi
Notas: Compuesto por una interfaz de detección de Qrs y color, co swticheo a modos según se requiera.
        Pronta actualización corresponde a realizar la integración del arduino para el movimiento del robot,
        además del control del brazo robótico.

'''

#librerías
import tkinter as tk
from tkinter import *
from PIL import Image, ImageTk
import cv2
# Configuración de la cámara
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
#Modo normal para cámara sin visión
modo = "normal"  # Modo inicial
#Actualización de cámara en innterfaz
def actualizar_frame():
    global cap, modo
    ret, frame = cap.read()
    if not ret:
        print("Sin recepción. Verifica el puerto de la cámara.")
        return
    
    #Aplicación de la función
    if modo == "qr":
        frame = detectar_qr(frame)
    elif modo == "color":
        frame = detectar_color(frame)
    
 #compatibilidad tkinter y cv2 con la cámara
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    imagen_pil = Image.fromarray(frame_rgb)
    imagen_tk = ImageTk.PhotoImage(image=imagen_pil)
    
    # Actualizar el label con la nueva imagen
    lbl_video.config(image=imagen_tk)
    lbl_video.image = imagen_tk
    
    # Llamar a esta función nuevamente después de 10 ms
    ventana.after(10, actualizar_frame)

# Función para detectar QR
def detectar_qr(frame):
    qrCode = cv2.QRCodeDetector()
    ret_qr, decoded_info, points, _ = qrCode.detectAndDecodeMulti(frame)
    if ret_qr:
        for info, point in zip(decoded_info, points):
            if info:
                print("QR Detectado:", info)
                color = (0, 255, 0)
            else:
                color = (0, 0, 255)
            frame = cv2.polylines(frame, [point.astype(int)], True, color, 2)
    return frame

def detectar_color(frame):#Color de prueba en rojo porque no sé todavía que se debe hacer
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    rojo_bajos = (0, 100, 100)
    rojo_altos = (10, 255, 255)
    mascara = cv2.inRange(hsv, rojo_bajos, rojo_altos)
    frame = cv2.bitwise_and(frame, frame, mask=mascara)
    return frame
def QrDetector():
    global modo
    modo = "qr"
    print("Modo QR activado")
def Color():#cambio
    global modo
    modo = "color"
    print("Modo Color activado")
def ModoNormal():#Modo normal
    global modo
    modo = "normal"
    print("Modo Normal activado")
################################################3
ventana = tk.Tk()#ventana
ventana.title("TREXI")
ventana.geometry("1000x600+200+50")
ventana.resizable(width=False, height=False)

##### WIDGETS
rotulo = tk.Label(ventana, text="CRUSADERS TEAM")
rotulo.pack()

# Label para mostrar el video
lbl_video = tk.Label(ventana)
lbl_video.pack()

# Botones para cambiar de modo
qr_button = tk.Button(ventana, text="QR", command=QrDetector, width=7, height=2)
qr_button.place(x=900, y=200)
color_button = tk.Button(ventana, text="Color", command=Color, width=7, height=2)
color_button.place(x=900, y=250)
normal_button = tk.Button(ventana, text="Normal", command=ModoNormal, width=7, height=2)
normal_button.place(x=900, y=300)
# Iniciar la actualización de frames
actualizar_frame()
# Mostrar ventana
ventana.mainloop()
# Liberar recursos cuando se cierre la ventana
cap.release()
cv2.destroyAllWindows()
