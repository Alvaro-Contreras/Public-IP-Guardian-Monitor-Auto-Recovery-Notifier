# Arquitectura — Public IP Guardian

Autor: Alvaro Andrés Contreras Rosas
📱 WhatsApp: +57 318 523 1745
✉️ Email: alvaro.contreras.job@gmail.com

## Objetivo

Detectar cambios en la IP pública del servidor y ejecutar acciones automáticas:

1) Notificar por correo
2) Persistir la nueva IP
3) Ejecutar recuperación (script bash)

## Diseño por capas

- **IP Provider** (`ip_provider.py`): obtiene IP desde un endpoint configurable.
- **Notifier** (`notifier.py`): notificación por correo vía SMTP.
- **State Store** (`state_store.py`): persistencia portable en archivo + opción legacy para `.bashrc`.
- **Recovery** (`recovery.py`): ejecución segura de script bash.
- **Service** (`service.py`): orquesta la lógica (single responsibility).

## Seguridad / Operación

- `DRY_RUN=1` para validar flujo sin enviar correos ni ejecutar reinicios.
- Timeouts configurables en HTTP y SMTP.
- Logging estructurado para diagnóstico.
