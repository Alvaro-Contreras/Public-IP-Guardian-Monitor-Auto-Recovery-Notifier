"""
Autor: Alvaro Andrés Contreras Rosas
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional


@dataclass(frozen=True)
class FileStateStore:
    path: Path

    def read(self) -> Optional[str]:
        if not self.path.exists():
            return None
        value = self.path.read_text(encoding="utf-8").strip()
        return value or None

    def write(self, value: str) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(value.strip() + "\n", encoding="utf-8")


@dataclass(frozen=True)
class ShellExportUpdater:
    rc_path: Path
    export_key: str

    def update_export(self, value: str) -> None:
        """
        Actualiza (o agrega) una línea export KEY='value' en un archivo tipo .bashrc.
        Se deja como opción "legacy" porque modifica configuración del sistema.
        """
        value = value.strip()
        line_new = f"export {self.export_key}='{value}'\n"

        if not self.rc_path.exists():
            # Si no existe, lo creamos con la línea
            self.rc_path.parent.mkdir(parents=True, exist_ok=True)
            self.rc_path.write_text(line_new, encoding="utf-8")
            return

        lines = self.rc_path.read_text(
            encoding="utf-8").splitlines(keepends=True)
        updated = False
        out: list[str] = []

        for line in lines:
            if line.strip().startswith(f"export {self.export_key}="):
                out.append(line_new)
                updated = True
            else:
                out.append(line)

        if not updated:
            # Agregar al final si no existe
            if out and not out[-1].endswith("\n"):
                out[-1] += "\n"
            out.append(line_new)

        self.rc_path.write_text("".join(out), encoding="utf-8")
