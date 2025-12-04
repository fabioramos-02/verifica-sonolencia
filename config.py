from pathlib import Path

# Configurações gerais
CAMERA_INDEX: int = 0
WINDOW_NAME: str = "Camera - Face Capture"

# Caminhos
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output" / "faces"
CASCADE_LOCAL_PATH = BASE_DIR / "resources" / "haarcascades" / "haarcascade_frontalface_default.xml"
CASCADE_URL: str = (
    "https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_frontalface_default.xml"
)
CASCADE_EYE_LOCAL_PATH = BASE_DIR / "resources" / "haarcascades" / "haarcascade_eye_tree_eyeglasses.xml"
CASCADE_EYE_URL: str = (
    "https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_eye_tree_eyeglasses.xml"
)

# Parâmetros de detecção
SCALE_FACTOR: float = 1.1
MIN_NEIGHBORS: int = 2
MIN_SIZE: tuple[int, int] = (30, 30)
EYE_MIN_SIZE: tuple[int, int] = (20, 20)

# Drowsiness / Sonolência
DROWSINESS_THRESHOLD_SECONDS: float = 2.0
DROWSINESS_COOLDOWN_SECONDS: float = 2.0
DROWSINESS_ALERT_MESSAGE: str = (
    "Atenção! Você está com os olhos fechados há 5 segundos. Mantenha-se alerta."
)

# Estilo dos desenhos
BOX_COLOR: tuple[int, int, int] = (0, 255, 0)
BOX_THICKNESS: int = 2
TEXT_COLOR: tuple[int, int, int] = (255, 255, 255)
TEXT_BG_COLOR: tuple[int, int, int] = (0, 0, 0)
TEXT_SCALE: float = 0.6
TEXT_THICKNESS: int = 1

WARNING_TEXT_COLOR: tuple[int, int, int] = (255, 255, 255)
WARNING_BG_COLOR: tuple[int, int, int] = (0, 0, 255)  # fundo azul para destaque