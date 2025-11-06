"""
music_generator.py
Gera trilha procedural para o Bomberman Retro.

Execução:
1) pip install pydub
2) python music_generator.py
"""

from pydub.generators import Sine
from pydub import AudioSegment
import random, os

OUTPUT_DIR = "sons"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def gerar_musica(caminho_saida=os.path.join(OUTPUT_DIR, "musica.ogg")):
    musica = AudioSegment.silent(duration=0)
    notas = [220, 330, 440, 550, 660, 880]
    for _ in range(60):
        freq = random.choice(notas)
        dur = random.choice([150, 200, 250])
        seg = Sine(freq).to_audio_segment(duration=dur).apply_gain(-8)
        musica += seg
    musica = musica.fade_in(1000).fade_out(1500)
    musica.export(caminho_saida, format="ogg")
    print(f"🎵 Música gerada: {caminho_saida}")

if __name__ == "__main__":
    gerar_musica()
