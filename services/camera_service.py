from __future__ import annotations

import cv2
from typing import Tuple


class CameraService:
    """Responsável por abrir, ler e encerrar a câmera (SRP)."""

    def __init__(self, camera_index: int = 0) -> None:
        self._camera_index = camera_index
        self._cap: cv2.VideoCapture | None = None

    def open(self) -> None:
        self._cap = cv2.VideoCapture(self._camera_index, cv2.CAP_DSHOW)
        if not self.is_opened:
            raise RuntimeError(f"Não foi possível abrir a câmera no índice {self._camera_index}.")

    @property
    def is_opened(self) -> bool:
        return bool(self._cap and self._cap.isOpened())

    def read(self) -> Tuple[bool, any]:
        if not self.is_opened:
            raise RuntimeError("Câmera não está aberta. Chame open() antes de ler.")
        assert self._cap is not None
        return self._cap.read()

    def release(self) -> None:
        try:
            if self._cap is not None:
                self._cap.release()
        finally:
            self._cap = None