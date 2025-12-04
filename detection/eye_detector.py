from __future__ import annotations

from pathlib import Path
import urllib.request
from typing import List, Tuple

import cv2

import config


class EyeDetector:
    """Responsável por detectar olhos dentro da região da face (SRP)."""

    def __init__(self) -> None:
        cascade_path = self._ensure_cascade(config.CASCADE_EYE_LOCAL_PATH, config.CASCADE_EYE_URL)
        self._classifier = cv2.CascadeClassifier(str(cascade_path))
        if self._classifier.empty():
            raise RuntimeError("Falha ao carregar Haar Cascade para detecção de olhos.")

    def _ensure_cascade(self, local_path: Path, url: str) -> Path:
        if local_path.exists():
            return local_path
        local_path.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(url, str(local_path))
        return local_path

    def detect_in_face(self, frame, face_bbox: Tuple[int, int, int, int]) -> List[Tuple[int, int, int, int]]:
        x, y, w, h = face_bbox
        roi_gray = cv2.cvtColor(frame[y : y + h, x : x + w], cv2.COLOR_BGR2GRAY)
        eyes = self._classifier.detectMultiScale(
            roi_gray,
            scaleFactor=config.SCALE_FACTOR,
            minNeighbors=config.MIN_NEIGHBORS,
            minSize=config.EYE_MIN_SIZE,
        )
        # Ajusta coordenadas relativas da ROI para o frame full
        return [(x + ex, y + ey, ew, eh) for (ex, ey, ew, eh) in eyes]