# Public IP Guardian — Monitor & Auto-Recovery Notifier

Autor: Alvaro Andrés Contreras Rosas
📱 WhatsApp: +57 318 523 1745
✉️ Email: alvaro.contreras.job@gmail.com

Monitor de IP pública para servidores Linux. Detecta cambios de IP, notifica por email y ejecuta acciones de recuperación (script bash). Incluye modo **dry-run** para pruebas seguras y configuración por variables de entorno.

## Problema que resuelve

En servidores con IP dinámica (VMs, algunos ISP, entornos de laboratorio), un cambio de IP puede romper accesos remotos, integraciones o servicios dependientes de la dirección pública.
Este proyecto automatiza la detección y la reacción, reduciendo tiempo de respuesta y riesgo operativo.

## Características

- Consulta IP pública (endpoint configurable)
- Comparación contra estado persistido (archivo local)
- Notificación por email (SMTP)
- Acción de recuperación (script bash)
- `DRY_RUN=1` para pruebas sin impacto
- Logging claro para operación y auditoría

## Requisitos

- Python 3.10+
- Dependencias:
  - `requests`

## Instalación

```bash
pip install -r requirements.txt
```
