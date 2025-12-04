from __future__ import annotations

from pathlib import Path
from typing import Iterable, List, Tuple
import time

import cv2

import config


class FrameProcessor:
    """Responsável por desenhar e salvar rostos recortados a partir do frame (SRP)."""

    @staticmethod
    def draw_faces(frame, faces: Iterable[Tuple[int, int, int, int]]):
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), config.BOX_COLOR, config.BOX_THICKNESS)
        return frame

    @staticmethod
    def draw_eyes(frame, eyes: Iterable[Tuple[int, int, int, int]]):
        for (x, y, w, h) in eyes:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
        return frame

    @staticmethod
    def save_faces(frame, faces: Iterable[Tuple[int, int, int, int]], output_dir: Path) -> List[Path]:
        output_dir.mkdir(parents=True, exist_ok=True)
        saved_paths: List[Path] = []
        ts = int(time.time())
        idx = 0
        for (x, y, w, h) in faces:
            roi = frame[y : y + h, x : x + w]
            filename = output_dir / f"face_{ts}_{idx}.jpg"
            cv2.imwrite(str(filename), roi)
            saved_paths.append(filename)
            idx += 1
        return saved_paths

    @staticmethod
    def put_overlay(frame, text: str, pos=(10, 25)):
        # Caixa de fundo para legibilidade
        (tw, th), baseline = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, config.TEXT_SCALE, config.TEXT_THICKNESS)
        x, y = pos
        cv2.rectangle(frame, (x - 4, y - th - 4), (x + tw + 4, y + baseline + 4), config.TEXT_BG_COLOR, -1)
        cv2.putText(
            frame,
            text,
            pos,
            cv2.FONT_HERSHEY_SIMPLEX,
            config.TEXT_SCALE,
            config.TEXT_COLOR,
            config.TEXT_THICKNESS,
            lineType=cv2.LINE_AA,
        )
        return frame

    @staticmethod
    def put_warning(frame, text: str, pos=(10, 60)):
        (tw, th), baseline = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, config.TEXT_SCALE, config.TEXT_THICKNESS)
        x, y = pos
        cv2.rectangle(frame, (x - 4, y - th - 4), (x + tw + 4, y + baseline + 4), config.WARNING_BG_COLOR, -1)
        cv2.putText(
            frame,
            text,
            pos,
            cv2.FONT_HERSHEY_SIMPLEX,
            config.TEXT_SCALE,
            config.WARNING_TEXT_COLOR,
            config.TEXT_THICKNESS,
            lineType=cv2.LINE_AA,
        )
        return frame