import cv2
import matplotlib.pyplot as plt
def mostrar_histograma(path: str):
    imagen = cv2.imread(path, 0)
    if imagen is None:
        print("No se pudo cargar la imagen")
        return
    plt.hist(imagen.flatten(), bins=50)
    plt.title("Histograma de Intensidad")
    plt.xlabel("Valor de píxel")
    plt.ylabel("Frecuencia")
    plt.show()
if __name__ == "__main__":
    ruta = input("Ingrese la ruta de la imagen: ")
    mostrar_histograma(ruta)