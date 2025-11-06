# 💣 Bomberman (Python + Pygame)

Um remake clássico do **Bomberman**, feito em **Python** com a biblioteca **Pygame** e trilha sonora procedural gerada automaticamente!

---

## 🕹️ Recursos
- Movimentação livre do jogador.
- Colocação de bombas e explosões animadas.
- Inimigos com movimento aleatório.
- Sons de bomba, explosão e game over.
- Música de fundo **gerada automaticamente em tempo real**.

---

## 📁 Estrutura
bomberman/
│
├── bomberman.py # Lógica principal do jogo
├── music_generator.py # Gera trilha procedural
├── sons/
│ ├── explosao.wav
│ ├── colocar_bomba.wav
│ ├── game_over.wav
│ └── musica.ogg
└── README.md

yaml
Copiar código

---

## 🧩 Como jogar
- **Setas direcionais** → mover o personagem  
- **Espaço** → colocar bomba  
- **Evite inimigos e exploda obstáculos!**

---

## 🧠 Tecnologias usadas
- **Python 3.12+**
- **Pygame**
- **Pydub**

---

## 🚀 Executando
```bash
pip install pygame pydub
python bomberman.py
🎧 Música procedural
A música é gerada dinamicamente em sons/musica.ogg pelo script music_generator.py usando senóides randômicas.

✨ Autor
Higor Gabriel Lima da Silva
🎮 Entusiasta de jogos, automação e IA
🧠 Desenvolvido como parte do portfólio de jogos em Python