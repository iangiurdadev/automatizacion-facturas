from datetime import datetime

def generar_nombre_factura(servicio):
    ahora = datetime.now()

    mes = ahora.strftime("%m")
    anio = ahora.strftime("%Y")

    return f"factura-{servicio}-{mes}-{anio}.pdf"

def verificar_response(response):
    if response.status != 200:
        print(f"[ERROR] HTTP {response.status}")
        return False

    content_type = response.headers.get("content-type", "")
    if "pdf" not in content_type:
        print(f"[ERROR] No es PDF: {content_type}")
        return False

    return True