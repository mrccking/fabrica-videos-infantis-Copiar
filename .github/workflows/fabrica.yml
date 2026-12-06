
name: Fabrica de Videos Infantis

on:
  workflow_dispatch:

permissions:
  contents: read

jobs:
  gerar-video:
    runs-on: ubuntu-latest
    timeout-minutes: 15

    steps:
      - name: Baixar projeto
        uses: actions/checkout@v4

      - name: Preparar ferramentas
        run: |
          sudo apt-get update
          sudo apt-get install -y ffmpeg espeak-ng

      - name: Preparar Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Instalar bibliotecas
        run: |
          pip install pillow

      - name: Gerar video
        run: |
          python gerar_video.py

      - name: Disponibilizar video
        uses: actions/upload-artifact@v4
        with:
          name: meu-primeiro-video
          path: output/
          retention-days: 7
