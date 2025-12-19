"""
Autor: Alvaro Andrés Contreras Rosas
"""

from __future__ import annotations

from dataclasses import dataclass
import logging
from typing import Optional

from .ip_provider import PublicIpProvider
from .notifier import EmailNotifier
from .state_store import FileStateStore, ShellExportUpdater
from .recovery import ScriptRecovery


@dataclass
class IpGuardianService:
    ip_provider: PublicIpProvider
    notifier: EmailNotifier
    state_store: FileStateStore
    recovery: ScriptRecovery
    shell_updater: Optional[ShellExportUpdater] = None
    update_shell_exports: bool = False

    def run_once(self) -> bool:
        """
        Retorna True si detectó cambio de IP y ejecutó acciones.
        """
        log = logging.getLogger("public_ip_guardian")

        current_ip = self.ip_provider.get()
        if not current_ip:
            log.warning("Public IP provider returned empty response.")
            return False

        stored_ip = self.state_store.read()

        log.info("Stored IP: %s", stored_ip or "(none)")
        log.info("Current IP: %s", current_ip)

        if stored_ip == current_ip:
            log.info("No IP change detected.")
            return False

        log.info(
            "IP change detected. Triggering notification, persistence and recovery.")

        # Notificar
        self.notifier.notify_ip_change(current_ip)

        # Persistir estado
        self.state_store.write(current_ip)

        # Opcional legacy: export en shell
        if self.update_shell_exports and self.shell_updater:
            self.shell_updater.update_export(current_ip)

        # Recuperación
        self.recovery.run()

        return True
