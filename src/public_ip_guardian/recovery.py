"""
Autor: Alvaro Andrés Contreras Rosas
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import subprocess


class RecoveryError(RuntimeError):
    pass


@dataclass(frozen=True)
class ScriptRecovery:
    script_path: Path
    dry_run: bool = False

    def run(self) -> None:
        if self.dry_run:
            return

        if not self.script_path.exists():
            raise RecoveryError(
                f"Restart script not found: {self.script_path}")

        try:
            subprocess.run(
                ["bash", str(self.script_path)],
                check=True,
                capture_output=True,
                text=True,
            )
        except subprocess.CalledProcessError as exc:
            raise RecoveryError(
                f"Restart script failed: {exc.stderr or exc.stdout}") from exc
