
from flask import Flask, request, jsonify

app = Flask(__name__)

# Saldo inicial simulado
saldo = 10000.0


@app.route('/pagar', methods=['GET'])
def pagar():

    global saldo

    numero_tarjeta = request.args.get('numero_tarjeta')
    monto = request.args.get('monto', type=float)
    nombre = request.args.get('nombre')
    codigo_CVV = request.args.get('codigo_CVV')

    # Validar que todos los campos existan
    if not all([numero_tarjeta, nombre, codigo_CVV]) or monto is None:
        return jsonify({
            "resultado": False,
            "saldo_actual": saldo,
            "mensaje": "FALTAN DATOS PARA PROCESAR EL PAGO"
        })

    # Validar los datos recibidos
    if (not numero_tarjeta.isdigit() or
        len(numero_tarjeta) < 9 or
        not codigo_CVV.isdigit() or
        len(codigo_CVV) not in (3, 4) or
        monto <= 0):

        return jsonify({
            "resultado": False,
            "saldo_actual": saldo,
            "mensaje": "DATOS INVALIDOS"
        })

    # Comprobar si existe saldo suficiente
    if monto <= saldo:

        saldo -= monto

        print("\n===== PAGO PROCESADO =====")
        print("Titular:", nombre)
        print("Monto:", monto)
        print("Saldo restante:", saldo)

        return jsonify({
            "resultado": True,
            "saldo_actual": saldo,
            "mensaje": "TRANSACCIÓN EXITOSA"
        })

    else:

        print("\n===== PAGO RECHAZADO =====")
        print("Saldo insuficiente")

        return jsonify({
            "resultado": False,
            "saldo_actual": saldo,
            "mensaje": "FALLÓ LA TRANSACCIÓN"
        })

##############################################

@app.route('/comprar', methods=['GET'])
def comprar():

    global saldo

    id_producto = request.args.get('id_producto', type=int)
    precio = request.args.get('precio', type=float)
    numero_productos = request.args.get(
        'numero_productos', type=int
    )
    total = request.args.get('total', type=float)

    # Validar los parámetros
    if (id_producto is None or
        precio is None or
        numero_productos is None or
        total is None or
        id_producto <= 0 or
        precio <= 0 or
        numero_productos <= 0 or
        total <= 0):

        return jsonify({
            "resultado": False,
            "saldo_actual": saldo,
            "mensaje": "DATOS INVALIDOS"
        })

    # Comprobar que el total sea correcto
    if round(precio * numero_productos, 2) != round(total, 2):

        return jsonify({
            "resultado": False,
            "saldo_actual": saldo,
            "mensaje": "EL TOTAL DE LA COMPRA ES INCORRECTO"
        })

    # Comprobar si existe saldo suficiente
    if total > saldo:

        return jsonify({
            "resultado": False,
            "saldo_actual": saldo,
            "mensaje": "SALDO INSUFICIENTE PARA REALIZAR LA COMPRA"
        })

    # Descontar el importe de la compra
    saldo -= total

    print("\n===== COMPRA PROCESADA =====")
    print("ID producto:", id_producto)
    print("Precio:", precio)
    print("Cantidad:", numero_productos)
    print("Total:", total)
    print("Saldo restante:", saldo)

    return jsonify({
        "resultado": True,
        "saldo_actual": saldo,
        "mensaje": "COMPRA EXITOSA"
    })
##################################


if __name__ == '__main__':

    app.run(host='0.0.0.0', port=5000, debug=True)

