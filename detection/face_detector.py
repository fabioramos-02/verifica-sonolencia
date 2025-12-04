from __future__ import annotations

import os
from pathlib import Path
import urllib.request
from typing import List, Tuple

import cv2

import config


class FaceDetector:
    """Responsável por carregar o classificador Haar e detectar rostos (SRP)."""

    def __init__(self) -> None:
        cascade_path = self._ensure_cascade(config.CASCADE_LOCAL_PATH, config.CASCADE_URL)
        self._classifier = cv2.CascadeClassifier(str(cascade_path))
        if self._classifier.empty():
            raise RuntimeError("Falha ao carregar Haar Cascade para detecção de rosto.")

    def _ensure_cascade(self, local_path: Path, url: str) -> Path:
        if local_path.exists():
            return local_path
        local_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            urllib.request.urlretrieve(url, str(local_path))
        except Exception as exc:
            raise RuntimeError(f"Não foi possível baixar o Haar Cascade: {exc}")
        return local_path

    def detect(self, frame) -> List[Tuple[int, int, int, int]]:
        """Retorna lista de bounding boxes (x, y, w, h)."""
        if frame is None:
            return []
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self._classifier.detectMultiScale(
            gray,
            scaleFactor=config.SCALE_FACTOR,
            minNeighbors=config.MIN_NEIGHBORS,
            minSize=config.MIN_SIZE,
        )
        return [(int(x), int(y), int(w), int(h)) for (x, y, w, h) in faces]