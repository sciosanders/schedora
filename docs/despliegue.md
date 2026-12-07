# Despliegue en Render y plan v1.2

## Decisiones
- Pagos manuales; sin base de datos; acceso por código firmado (HMAC) con caducidad.
- Sin estado en disco: funciona igual si Render reinicia o reubica la instancia.
- La app escucha en `0.0.0.0:$PORT` (Render inyecta `PORT`, 10000 por defecto) y arranca con `python app.py`
  (Gradio incluye su servidor; los WebSockets funcionan sin configuración extra).
- **Plan gratuito:** la app se duerme tras ~15 min sin tráfico (el primer acceso tarda en despertar) y tiene poca
  RAM/CPU compartida. Sirve para pruebas; para clientes reales con el optimizador usa un plan de pago (Starter o superior).

## Pasos
1. Sube el repositorio a GitHub (el `.gitignore` ya excluye `.env` y `accesos.csv`).
2. En Render: **New → Blueprint**, elige el repositorio. Render lee `render.yaml` y crea el servicio `schedora`.
   (Alternativa manual: New → Web Service, Runtime Python, Build `pip install -r requirements.txt`, Start `python app.py`.)
3. Uso personal: el blueprint ya trae `SCHEDORA_ACCESO_ABIERTO=1` (sin código de acceso). Ojo: cualquiera que conozca la
   URL podrá usar la app. Para exigir códigos, quita esa variable y define `SCHEDORA_SECRET` (≥16 caracteres, aleatorio;
   nunca en GitHub; genera uno con `python -c "import secrets; print(secrets.token_urlsafe(32))"`).
4. Cada push a la rama conectada despliega solo (`autoDeploy`). Las pruebas siguen corriendo en GitHub Actions (`ci.yml`);
   si quieres que Render espere a que pasen, activa *Auto-Deploy → After CI Checks Pass* en el servicio.
5. Ver errores: pestaña **Logs** del servicio.

## Operación de accesos
Crear códigos con `python admin.py` en tu equipo (mismo `SCHEDORA_SECRET`). Revocar: editar `SCHEDORA_REVOCADOS`
en *Environment* (Render redespliega). Un acceso vence al final del día en `SCHEDORA_TZ`.

## Pendiente
Salones, sesiones fijas, límites por oferta, base de datos y pagos automáticos, aviso de privacidad y términos,
dominio propio con certificado (Render lo emite gratis al agregar el dominio), alertas.
