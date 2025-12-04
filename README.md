# Camera Teste - Detecção de Rosto e Sonolência

Projeto simples em Python que captura vídeo da webcam, detecta rostos e olhos, e alerta por voz quando os olhos permanecem fechados por tempo prolongado.

## Recursos
- Captura de vídeo via webcam.
- Detecção de rosto usando Haar Cascade.
- Detecção de olhos dentro da região da face.
- Monitoramento de sonolência: alerta por voz e beep quando os olhos ficam fechados por 5 segundos.
- Salvamento de recortes de rostos ao pressionar "S".
- Overlay informativo com contagem de rostos, olhos, tempo de olhos fechados e atalhos.

## Arquitetura e Responsabilidades (SRP)
- app.py: Orquestra captura, detecção e UI.
- config.py: Centraliza configurações, caminhos e parâmetros.
- services/
  - camera_service.py: Abrir/ler/fechar webcam.
  - notify_drowsiness.py: Notificações de voz/beep e monitor de sonolência.
- detection/
  - face_detector.py: Carrega Haar Cascade de rosto e detecta bounding boxes.
  - eye_detector.py: Carrega Haar Cascade de olhos e detecta olhos dentro da face.
- processing/
  - frame_processor.py: Desenha boxes/overlays e salva recortes.
- resources/
  - haarcascades/: XML dos detectores (baixados automaticamente na primeira execução).
- output/
  - faces/: Recortes salvos.

## Pré-requisitos
- Python 3.10+ (testado em Windows).

## Instalação
1. Crie e ative o ambiente virtual:
   - Windows PowerShell:
     - python -m venv .venv
     - .venv\Scripts\Activate.ps1
2. Instale as dependências:
   - pip install -r requirements.txt

## Execução
- python app.py

Controles:
- Q: sair
- S: salvar recortes de faces

## Configuração
Ajuste parâmetros em config.py conforme sua necessidade, por exemplo:
- DROWSINESS_THRESHOLD_SECONDS: tempo mínimo fechado para disparar alerta.
- DROWSINESS_COOLDOWN_SECONDS: tempo de espera entre alertas.
- CAMERA_INDEX: índice da câmera.

## Boas Práticas Adotadas
- Princípio da Responsabilidade Única (SRP) por módulo.
- Separação entre serviços, detecção e processamento visual.
- Baixo acoplamento: classes carregam suas dependências via construtor.
- Código com tipagem e funções pequenas (<150 linhas por arquivo).

## Observações
- A heurística de olhos abertos é simples (>=1 olho detectado). Em casos de baixa iluminação ou oclusão, pode haver falsos positivos/negativos.
- Ajuste MIN_NEIGHBORS, SCALE_FACTOR e EYE_MIN_SIZE para melhorar precisão conforme sua câmera/ambiente.