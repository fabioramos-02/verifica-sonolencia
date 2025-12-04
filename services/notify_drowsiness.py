from __future__ import annotations

import time
import threading
from dataclasses import dataclass

import pyttsx3

import config


class NotificationService:
    """Notifica o usuário via voz em loop enquanto alerta estiver ativo (SRP)."""

    def __init__(self) -> None:
        self._engine = pyttsx3.init()
        self._engine.setProperty('rate', 175)
        self._engine.setProperty('volume', 1.0)
        self._alert_running: bool = False
        self._alert_thread: threading.Thread | None = None
        self._alert_message: str = "Atenção!"

    def speak(self, message: str) -> None:
        self._engine.stop()
        self._engine.say(message)
        self._engine.runAndWait()

    def start_alert(self, message: str | None = None) -> None:
        if self._alert_running:
            return
        if message:
            self._alert_message = message
        self._alert_running = True
        # Beep/aviso inicial
        self.speak("Atenção")
        # Iniciar thread de repetição contínua
        self._alert_thread = threading.Thread(target=self._run_alert_loop, daemon=True)
        self._alert_thread.start()

    def _run_alert_loop(self) -> None:
        while self._alert_running:
            try:
                self.speak(self._alert_message)
            except Exception:
                # Evitar que erros de áudio parem o loop
                pass
            # Pequena pausa para permitir processamento do engine
            time.sleep(0.1)

    def stop_alert(self) -> None:
        if not self._alert_running:
            return
        self._alert_running = False
        # Tentar parar engine e encerrar thread
        try:
            self._engine.stop()
        except Exception:
            pass
        if self._alert_thread and self._alert_thread.is_alive():
            # Não bloquear demasiado
            self._alert_thread.join(timeout=0.5)
        self._alert_thread = None

    @property
    def is_alerting(self) -> bool:
        return self._alert_running


@dataclass
class DrowsinessState:
    eyes_closed_since: float | None = None


class DrowsinessMonitor:
    """Monitora olhos fechados e mantém alerta ativo até abrir os olhos (SRP)."""

    def __init__(self, notifier: NotificationService) -> None:
        self._notifier = notifier
        self._state = DrowsinessState()

    def update(self, eyes_open: bool) -> tuple[bool, float]:
        """
        Atualiza o estado com base se os olhos estão abertos.
        Retorna (alerting, closed_duration_seconds).
        - Quando olhos ficam fechados por >= threshold: inicia alerta e mantém até abrir.
        - Ao abrir os olhos: para alerta e reseta timer.
        """
        now = time.time()

        if eyes_open:
            # Abrir olhos cancela alerta e reseta contagem
            self._state.eyes_closed_since = None
            if self._notifier.is_alerting:
                self._notifier.stop_alert()
            return False, 0.0

        # olhos fechados
        if self._state.eyes_closed_since is None:
            self._state.eyes_closed_since = now

        closed_duration = now - (self._state.eyes_closed_since or now)

        # Inicia alerta quando atingir o threshold, e mantém enquanto fechado
        if closed_duration >= config.DROWSINESS_THRESHOLD_SECONDS:
            if not self._notifier.is_alerting:
                self._notifier.start_alert(message="Atenção! Mantenha-se alerta.")
            return True, closed_duration

        # Ainda abaixo do threshold
        return False, closed_duration