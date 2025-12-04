from __future__ import annotations

import sys
from pathlib import Path

import cv2

import config
from services.camera_service import CameraService
from detection.face_detector import FaceDetector
from detection.eye_detector import EyeDetector
from processing.frame_processor import FrameProcessor
from services.notify_drowsiness import NotificationService, DrowsinessMonitor


def main() -> int:
    # Garantir pastas de saída
    config.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    cam = CameraService(camera_index=config.CAMERA_INDEX)
    detector = FaceDetector()
    eye_detector = EyeDetector()
    notifier = NotificationService()
    monitor = DrowsinessMonitor(notifier)

    try:
        cam.open()
    except Exception as exc:
        print(f"Erro ao abrir câmera: {exc}")
        return 1

    print("Câmera aberta. Pressione 'S' para salvar rostos e 'Q' para sair.")

    while True:
        ret, frame = cam.read()
        if not ret:
            print("Falha ao ler frame da câmera.")
            break

        faces = detector.detect(frame)
        FrameProcessor.draw_faces(frame, faces)

        total_eyes = 0
        for face in faces:
            eyes = eye_detector.detect_in_face(frame, face)
            total_eyes += len(eyes)
            FrameProcessor.draw_eyes(frame, eyes)

        eyes_open = total_eyes >= 1  # heurística simples: detectou pelo menos um olho
        alerting, closed_seconds = monitor.update(eyes_open=eyes_open)

        overlay = (
            f"Rostos: {len(faces)} | Olhos detectados: {total_eyes} | Fechado: {closed_seconds:.1f}s | S: salvar | Q: sair"
        )
        FrameProcessor.put_overlay(frame, overlay, pos=(10, 25))

        if alerting:
            FrameProcessor.put_warning(frame, f"Olhos fechados {closed_seconds:.1f}s - ALERTA")
        elif not eyes_open:
            FrameProcessor.put_warning(frame, f"Olhos fechados {closed_seconds:.1f}s")

        cv2.imshow(config.WINDOW_NAME, frame)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            break
        elif key == ord('s'):
            saved = FrameProcessor.save_faces(frame, faces, output_dir=config.OUTPUT_DIR)
            print(f"Salvos {len(saved)} recortes em: {config.OUTPUT_DIR}")

    cam.release()
    cv2.destroyAllWindows()
    return 0


if __name__ == "__main__":
    sys.exit(main())