from playwright.sync_api import sync_playwright
from dotenv import load_dotenv
from os import getenv
from utils import generar_nombre_factura


def descargar_aguas():
    load_dotenv()
    
    UF = getenv("UNIDAD_DE_FACTURACION")
    if not UF:
        raise Exception("Faltan variable de entorno para AGUAS CORDOBESAS")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)

        try:
            context = browser.new_context()
            page = context.new_page()

            page.goto(f"https://www.aguascordobesas.com.ar/espacioClientes/seccion/gestionDeuda/consulta/{UF}")

            page.wait_for_selector("a.btn-down-comp")

            with page.expect_download() as download_info:
                page.locator("a.btn-down-comp").first.click()

            download = download_info.value
            download.save_as(generar_nombre_factura("aguas-cordobesas"))

            print("[OK] Factura de AGUAS CORDOBESAS descargada")

        finally:
            browser.close()


if __name__ == "__main__":
    descargar_aguas()
