# Automatización de Facturas

Script en Python que automatiza la descarga de facturas de distintos servicios usando Playwright.

Actualmente soporta:

- EPEC
- Aguas Cordobesas

## ¿Qué hace?

El programa:

1. Consulta los portales de cada proveedor.
2. Descarga automáticamente las facturas disponibles.
3. Guarda los archivos por mes y año.

Ejemplos:

```txt
factura-epec-05-2026.pdf
factura-aguas-cordobesas-05-2026.pdf
```

## Requisitos

- Python 3.10+
- Ubuntu/Linux
- Playwright

> El proyecto fue probado únicamente en Ubuntu Linux.


## Estructura

```txt
.
├── main.py
├── utils.py
├── providers/
│   ├── epec.py
│   └── aguas_cordobesas.py
└── requirements.txt
```

## Instalación

### 1. Clonar el repositorio y entrar al directorio:

```bash
git clone <repo-url>
cd proyecto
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
CLIENTE=...
CONTRATO=...
UNIDAD_DE_FACTURACION=...
```

## Uso

```bash
python main.py
```