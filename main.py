from playwright.sync_api import sync_playwright
from datetime import datetime
from dotenv import load_dotenv
import os


def obtener_nombre_factura():
    ahora = datetime.now()

    mes = ahora.strftime("%m")
    anio = ahora.strftime("%Y")

    return f"factura-epec-{mes}-{anio}.pdf"

def verificar_response(response):
    if response.status != 200:
        print("Error HTTP:", response.status)
        return False

    content_type = response.headers.get("content-type", "")
    if "pdf" not in content_type:
        print("Respuesta no es PDF:", content_type)
        return False

    return True


def main():
    load_dotenv()

    cliente = os.getenv("CLIENTE")
    contrato = os.getenv("CONTRATO")

    if not cliente or not contrato:
        raise Exception("Faltan variables de entorno")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://www.epec.com.ar/tramites/pagos")
        page.wait_for_selector("#numero_cliente")

        page.fill("#numero_cliente", cliente)
        page.fill("#numero_contrato", contrato)

        page.click("button[type='submit']")

        page.wait_for_selector("a[href*='/api/reportes/']")
        link = page.locator("a[href*='/api/reportes/']").get_attribute("href")

        if not link:
            print("No se encontró la factura")
            return

        full_url = "https://www.epec.com.ar" + link
        response = context.request.get(full_url)

        if not verificar_response(response):
            return

        with open(obtener_nombre_factura(), "wb") as f:
            f.write(response.body())

        browser.close()


if __name__ == "__main__":
    main()