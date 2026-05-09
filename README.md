# Descargador de Factura EPEC

Script en Python que automatiza la descarga de la factura de EPEC usando Playwright.

## ¿Qué hace?

El programa:

1. Ingresa al portal de pagos de EPEC.
2. Completa el número de cliente y contrato.
3. Busca el enlace de la factura.
4. Descarga el PDF automáticamente.
5. Guarda el archivo con el formato:

```txt
factura-epec-MM-YYYY.pdf
```

Ejemplo:

```txt
factura-epec-05-2026.pdf
```

## Requisitos

- Python 3.10+
- Playwright
- Variables de entorno para las credenciales

## Instalación

### 1. Clonar el repositorio

```bash
git clone TU_REPO
cd TU_REPO
```

### 2. Crear entorno virtual

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Instalar navegadores de Playwright

```bash
playwright install
```

## Configuración

Crear un archivo `.env` en la raíz del proyecto:

```env
CLIENTE=tu_numero_cliente
CONTRATO=tu_numero_contrato
```

## Uso

Ejecutar:

```bash
python main.py
```

La factura se descargará automáticamente en la carpeta del proyecto.
