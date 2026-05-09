from datetime import datetime

def generar_nombre_factura(servicio):
    ahora = datetime.now()

    mes = ahora.strftime("%m")
    anio = ahora.strftime("%Y")

    return f"factura-{servicio}-{mes}-{anio}.pdf"