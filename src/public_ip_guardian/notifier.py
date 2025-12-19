"""
Autor: Alvaro Andrés Contreras Rosas
"""

from __future__ import annotations

from dataclasses import dataclass
import smtplib
from email.mime.text import MIMEText


class NotificationError(RuntimeError):
    pass


@dataclass(frozen=True)
class EmailNotifier:
    smtp_host: str
    smtp_port: int
    smtp_user: str
    smtp_password: str
    to_email: str
    subject: str
    body_template: str
    dry_run: bool = False

    def notify_ip_change(self, new_ip: str) -> None:
        body = self.body_template.format(ip=new_ip)

        if self.dry_run:
            # En modo demo no se envían correos
            return

        if not self.smtp_password:
            raise NotificationError(
                "SMTP_PASSWORD is empty. Configure credentials to send emails.")

        msg = MIMEText(body)
        msg["Subject"] = self.subject
        msg["From"] = self.smtp_user
        msg["To"] = self.to_email

        try:
            with smtplib.SMTP(self.smtp_host, self.smtp_port, timeout=20) as server:
                server.starttls()
                server.login(self.smtp_user, self.smtp_password)
                server.sendmail(self.smtp_user, self.to_email, msg.as_string())
        except Exception as exc:
            raise NotificationError(f"Failed to send email: {exc}") from exc
