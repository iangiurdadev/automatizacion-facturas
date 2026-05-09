from playwright.sync_api import sync_playwright
from datetime import datetime

from os import getenv
from dotenv import load_dotenv
from utils import generar_nombre_factura,verificar_response


def descargar_epec():
    load_dotenv()

    cliente = getenv("CLIENTE")
    contrato = getenv("CONTRATO")

    if not cliente or not contrato:
        raise Exception("Faltan variables de entorno para EPEC")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)

        try:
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
                print("[WARN] EPEC: no se encontró la factura")
                return

            full_url = "https://www.epec.com.ar" + link
            response = context.request.get(full_url)

            if not verificar_response(response):
                return

            with open(generar_nombre_factura("epec"), "wb") as f:
                f.write(response.body())

            print("[OK] Factura de EPEC descargada")

        finally:
            browser.close()


if __name__ == "__main__":
    descargar_epec()