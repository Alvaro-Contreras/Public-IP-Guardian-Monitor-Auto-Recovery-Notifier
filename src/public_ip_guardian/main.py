"""
Autor: Alvaro Andrés Contreras Rosas
"""

from __future__ import annotations

import logging

from .config import AppConfig
from .ip_provider import PublicIpProvider
from .notifier import EmailNotifier
from .state_store import FileStateStore, ShellExportUpdater
from .recovery import ScriptRecovery
from .service import IpGuardianService


def _configure_logging(level: str) -> None:
    logging.basicConfig(
        level=getattr(logging, level, logging.INFO),
        format="%(asctime)s | %(levelname)s | %(message)s",
    )


def main() -> int:
    cfg = AppConfig()
    _configure_logging(cfg.log_level)
    log = logging.getLogger("public_ip_guardian")

    ip_provider = PublicIpProvider(
        url=cfg.ip_provider_url, timeout_seconds=cfg.http_timeout_seconds)

    notifier = EmailNotifier(
        smtp_host=cfg.smtp_host,
        smtp_port=cfg.smtp_port,
        smtp_user=cfg.smtp_user,
        smtp_password=cfg.smtp_password,
        to_email=cfg.email_to,
        subject=cfg.email_subject,
        body_template=cfg.email_body_template,
        dry_run=cfg.dry_run,
    )

    store = FileStateStore(path=cfg.state_file)

    recovery = ScriptRecovery(
        script_path=cfg.restart_script, dry_run=cfg.dry_run)

    shell_updater = ShellExportUpdater(
        rc_path=cfg.shell_rc_path, export_key=cfg.shell_export_key)

    service = IpGuardianService(
        ip_provider=ip_provider,
        notifier=notifier,
        state_store=store,
        recovery=recovery,
        shell_updater=shell_updater,
        update_shell_exports=cfg.update_shell_exports,
    )

    try:
        changed = service.run_once()
        log.info("Run finished. changed=%s dry_run=%s", changed, cfg.dry_run)
        return 0
    except Exception as exc:
        log.exception("Run failed: %s", exc)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
