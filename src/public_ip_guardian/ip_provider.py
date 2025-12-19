"""
Autor: Alvaro Andrés Contreras Rosas
📱 WhatsApp: +57 318 523 1745
✉️ Email: alvaro.contreras.job@gmail.com
"""

from __future__ import annotations

from dataclasses import dataclass
import requests


@dataclass(frozen=True)
class PublicIpProvider:
    url: str
    timeout_seconds: float

    def get(self) -> str:
        r = requests.get(self.url, timeout=self.timeout_seconds)
        r.raise_for_status()
        ip = (r.text or "").strip()
        return ip
