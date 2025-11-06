"""
sound_generator.py
Gera efeitos sonoros simples para o Bomberman Retro (bomb, explosion, power).

Execução:
1) pip install pydub numpy
2) python sound_generator.py
"""

from pydub.generators import Sine, WhiteNoise
from pydub import AudioSegment
import os, random

OUTPUT_DIR = "sons"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# =============== FERRAMENTAS AUXILIARES ===============
def salvar(audio, nome):
    caminho = os.path.join(OUTPUT_DIR, nome)
    audio.export(caminho, format="wav")
    print(f"✔ Som gerado: {caminho}")

# =============== SOM DA BOMBA (colocar) ===============
def gerar_bomb():
    beep = Sine(600).to_audio_segment(duration=60)
    fade = Sine(400).to_audio_segment(duration=80)
    som = beep + fade
    som = som.fade_out(50).apply_gain(-6)
    salvar(som, "bomb.wav")

# =============== SOM DE EXPLOSÃO ===============
def gerar_explosao():
    ruido = WhiteNoise().to_audio_segment(duration=350).apply_gain(-2)
    bass = Sine(80).to_audio_segment(duration=200).apply_gain(-6)
    explosao = bass.overlay(ruido).fade_out(250)
    salvar(explosao, "explosion.wav")

# =============== SOM DE POWER-UP ===============
def gerar_power():
    notas = [Sine(f).to_audio_segment(duration=100) for f in [500, 650, 800]]
    som = notas[0] + notas[1] + notas[2]
    som = som.fade_in(20).fade_out(80).apply_gain(-6)
    salvar(som, "power.wav")

# =============== EXECUÇÃO PRINCIPAL ===============
if __name__ == "__main__":
    gerar_bomb()
    gerar_explosao()
    gerar_power()
    print("\n✨ Todos os sons foram gerados com sucesso!")