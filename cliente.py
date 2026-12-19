
import requests

URL = "http://localhost:5000"

def pagar():

    print("\n========== PROCESAR PAGO ==========")

    numero_tarjeta = input("Número de tarjeta: ")
    monto = input("Monto a pagar: ")
    nombre = input("Nombre del titular: ")
    codigo_CVV = input("Código CVV: ")

    datos = {
        "numero_tarjeta": numero_tarjeta,
        "monto": monto,
        "nombre": nombre,
        "codigo_CVV": codigo_CVV
    }

    try:

        respuesta = requests.get(
            URL + "/pagar",
            params=datos,
            timeout=5
        )

        if respuesta.status_code == 200:

            datos_respuesta = respuesta.json()

            resultado = datos_respuesta["resultado"]
            saldo_actual = datos_respuesta["saldo_actual"]
            mensaje = datos_respuesta["mensaje"]

            print("\n" + mensaje)
            print(f"Saldo actual disponible: ${saldo_actual:.2f}")

        else:

            print("Error del servidor:", respuesta.status_code)

    except requests.exceptions.RequestException as error:

        print("Error de conexión:", error)


#######################################################

def comprar():

    print("\n========== REALIZAR COMPRA ==========")

    id_producto = input("ID del producto: ")
    precio = input("Precio unitario: ")
    numero_productos = input("Cantidad de productos: ")
    total = input("Total de la compra: ")

    datos = {
        "id_producto": id_producto,
        "precio": precio,
        "numero_productos": numero_productos,
        "total": total
    }

    try:

        respuesta = requests.get(
            URL + "/comprar",
            params=datos,
            timeout=5
        )

        if respuesta.status_code == 200:

            datos_respuesta = respuesta.json()

            resultado = datos_respuesta["resultado"]
            saldo_actual = datos_respuesta["saldo_actual"]
            mensaje = datos_respuesta["mensaje"]

            print("\n" + mensaje)
            print(f"Saldo actual disponible: ${saldo_actual:.2f}")

        else:

            print("Error del servidor:", respuesta.status_code)

    except requests.exceptions.RequestException as error:

        print("Error de conexión:", error)


# ==========================================

while True:

    print("\n================================")
    print("       CLIENTE WEB SERVICES")
    print("================================")
    print("1. Realizar pago")
    print("2. Realizar compra")
    print("3. Salir")
    print("================================")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":

        pagar()

    elif opcion == "2":

        comprar()

    elif opcion == "3":

        print("\nFinalizando cliente...")
        break

    else:

        print("\nOpción incorrecta. Intenta nuevamente.")

