"""
Autor: Alvaro Andrés Contreras Rosas
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import os


def _env(name: str, default: str = "") -> str:
    value = os.getenv(name)
    return default if value is None else value.strip()


@dataclass(frozen=True)
class AppConfig:
    # IP provider
    ip_provider_url: str = _env("IP_PROVIDER_URL", "https://api.ipify.org")
    http_timeout_seconds: float = float(_env("HTTP_TIMEOUT_SECONDS", "10"))

    # State persistence
    # Recomendado: archivo local (portable y testeable)
    state_file: Path = Path(_env("STATE_FILE", "./state/host_public_ip.txt"))

    # Legacy (opcional): actualizar un archivo de shell (ej: .bashrc)
    # Para evitar riesgos, se deja explícito y deshabilitado por defecto
    update_shell_exports: bool = _env("UPDATE_SHELL_EXPORTS", "0") == "1"
    shell_rc_path: Path = Path(_env("SHELL_RC_PATH", "/home/appuser/.bashrc"))
    shell_export_key: str = _env("SHELL_EXPORT_KEY", "HOST_PUBLICO")

    # Email notifications (SMTP)
    smtp_host: str = _env("SMTP_HOST", "smtp.gmail.com")
    smtp_port: int = int(_env("SMTP_PORT", "587"))
    smtp_user: str = _env("SMTP_USER", "sender@example.com")
    smtp_password: str = _env("SMTP_PASSWORD", "")
    email_to: str = _env("EMAIL_TO", "alerts@example.com")
    email_subject: str = _env("EMAIL_SUBJECT", "Public IP Updated")
    email_body_template: str = _env("EMAIL_BODY_TEMPLATE", "New public IP: {ip}")

    # Recovery action
    restart_script: Path = Path(_env("RESTART_SCRIPT", "./scripts/restart_example.sh"))

    # Safety
    dry_run: bool = _env("DRY_RUN", "0") == "1"

    # Logging
    log_level: str = _env("LOG_LEVEL", "INFO").upper()
