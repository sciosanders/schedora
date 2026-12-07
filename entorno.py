"""Detección del entorno de ejecución (local o producción en Render/Azure) y puerto de escucha."""
import os


def en_render() -> bool:
    """True dentro de Render (que define RENDER=true y RENDER_SERVICE_ID)."""
    return bool(os.environ.get("RENDER") or os.environ.get("RENDER_SERVICE_ID"))


def en_azure() -> bool:
    """True dentro de Azure App Service (define WEBSITE_SITE_NAME / WEBSITE_INSTANCE_ID)."""
    return bool(os.environ.get("WEBSITE_SITE_NAME") or os.environ.get("WEBSITE_INSTANCE_ID"))


def en_produccion() -> bool:
    """True en cualquier plataforma de hosting soportada (Render o Azure)."""
    return en_render() or en_azure()


def puerto() -> int:
    """Puerto donde escuchar.

    Render inyecta PORT (10000 por defecto) y espera que el servicio escuche en 0.0.0.0:$PORT.
    Azure usa WEBSITES_PORT. Local: 7860 (el de Gradio).
    """
    for nombre in ("PORT", "WEBSITES_PORT"):
        valor = os.environ.get(nombre, "").strip()
        if valor.isdigit():
            return int(valor)
    if en_render():
        return 10000
    return 8000 if en_azure() else 7860
