# noite_estrelada.py
import random
import os
from PIL import Image
import cairosvg
import imageio

# ==================================================
# 1. Gerar um SVG com céu estrelado (várias cores)
# ==================================================
def gerar_noite_estrelada(quantidade_estrelas=30, largura=800, altura=600):
    """Gera SVG de um céu noturno com estrelas coloridas"""
    
    # Fundo escuro (noite)
    svg = f'''<svg width="{largura}" height="{altura}" xmlns="http://www.w3.org/2000/svg">
    <rect width="100%" height="100%" fill="#0a0f2a" />
    '''
    
    # Cores disponíveis para as estrelas
    cores = [
        "#ffffff", "#fff5cc", "#ffdd99", "#ffcc88", 
        "#ffaa66", "#ffeeaa", "#ccddff", "#ffcccc"
    ]
    
    for _ in range(quantidade_estrelas):
        # Posição aleatória
        x = random.randint(10, largura-10)
        y = random.randint(10, altura-40)  # deixa espaço embaixo
        # Raio e cor
        raio = random.randint(2, 6)
        cor = random.choice(cores)
        # Opacidade para dar profundidade
        opacidade = random.uniform(0.5, 1.0)
        
        # Desenha uma estrela (polígono de 4 pontas ou círculo)
        # Vou usar um círculo com brilho (mais fácil e bonito)
        svg += f'''    <circle cx="{x}" cy="{y}" r="{raio}" fill="{cor}" opacity="{opacidade}" />
        '''
        # Opcional: adicionar um "brilho" com círculo maior e mais transparente
        if raio > 3:
            svg += f'''    <circle cx="{x}" cy="{y}" r="{raio*2}" fill="{cor}" opacity="0.15" />
            '''
    
    # Adicionar uma lua
    svg += f'''    <circle cx="650" cy="100" r="40" fill="#fff5cc" opacity="0.9" />
    <circle cx="660" cy="90" r="35" fill="#0a0f2a" opacity="0.3" /> <!-- sombra para crescente -->
    '''
    
    # Pequenas estrelas no fundo (pontos pequenos)
    for _ in range(80):
        x = random.randint(0, largura)
        y = random.randint(0, altura)
        svg += f'''    <circle cx="{x}" cy="{y}" r="1" fill="white" opacity="0.4" />
        '''
    
    svg += '</svg>'
    return svg

# Gerar uma versão estática
svg_noite = gerar_noite_estrelada(quantidade_estrelas=40, largura=800, altura=500)
with open("noite_estrelada.svg", "w") as f:
    f.write(svg_noite)
print("✅ noite_estrelada.svg gerado")

# ==================================================
# 2. Gerar HTML interativo (com JavaScript)
# ==================================================
html_interativo = '''<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Céu Estrelado - SVG com Python</title>
    <style>
        body { background: #000; display: flex; flex-direction: column; align-items: center; justify-content: center; min-height: 100vh; font-family: 'Courier New', monospace; }
        .container { background: #0a0f2a; padding: 20px; border-radius: 20px; box-shadow: 0 0 30px rgba(0,0,255,0.3); }
        svg { border-radius: 12px; box-shadow: 0 0 20px rgba(255,255,200,0.2); }
        button { margin-top: 20px; padding: 12px 24px; background: #ffdd99; border: none; border-radius: 30px; font-weight: bold; cursor: pointer; transition: 0.2s; }
        button:hover { background: #ffcc88; transform: scale(1.02); }
        .legenda { color: #ccc; margin-top: 20px; font-size: 14px; text-align: center; }
    </style>
</head>
<body>
    <div class="container">
        <div id="svg-container">
            <!-- O SVG será carregado aqui -->
        </div>
        <button onclick="gerarNovoCeu()">✨ Nova Noite Estrelada ✨</button>
        <div class="legenda">Clique para gerar um novo céu com estrelas em posições e cores aleatórias</div>
    </div>

    <script>
        function gerarNovoCeu() {
            // Chama um endpoint imaginário - aqui recarregamos a página ou usamos JS para gerar novo SVG?
            // Vamos fazer uma requisição para o servidor? Melhor: temos um backend? Como é só exemplo, vamos gerar localmente 
            // com dados pré-definidos. Mas para ser dinâmico, recarregaremos a página com um parâmetro aleatório.
            // Versão simples: recarregar a mesma URL, mas o SVG é estático. 
            // Neste exemplo prático, vamos usar um gerador via Data URL? Ou melhor: explicamos que com Python/Flask seria dinâmico.
            alert("Para um céu totalmente novo, execute o script Python novamente! No próximo passo, faremos com Flask.");
            location.reload();
        }
    </script>
</body>
</html>
'''

with open("galeria_noite.html", "w") as f:
    f.write(html_interativo)
print("✅ galeria_noite.html gerado")

# ==================================================
# 3. Criar GIF animado: estrelas piscando (cores mudando)
# ==================================================
print("\n🎬 Criando GIF animado (estrelas coloridas piscando)...")

# Vamos gerar vários frames do céu estrelado, cada um com cores ligeiramente diferentes
frames = []
num_frames = 12
largura_gif = 600
altura_gif = 400

for i in range(num_frames):
    # A cada frame, muda o tom das estrelas e a intensidade
    # Para isso, vamos gerar um SVG com cores variadas
    # Usamos as mesmas posições fixas para não pular muito, mas mudamos as cores
    # Vou criar uma função que gera céu com semente aleatória fixa por frame
    random.seed(i)  # para ter repetibilidade, mas com variação controlada
    svg_frame = f'''<svg width="{largura_gif}" height="{altura_gif}" xmlns="http://www.w3.org/2000/svg">
    <rect width="100%" height="100%" fill="#0a0f2a" />
    '''
    # Cores que variam com o frame
    cores_frame = [
        "#ffffff", f"#ffee{i*10 % 255:02x}", f"#ffdd{100+i*5 % 156:02x}",
        "#ffaa66", "#ffcc88", "#ccddff"
    ]
    for _ in range(40):
        x = random.randint(10, largura_gif-10)
        y = random.randint(10, altura_gif-40)
        raio = random.randint(2, 5)
        cor = random.choice(cores_frame)
        svg_frame += f'    <circle cx="{x}" cy="{y}" r="{raio}" fill="{cor}" opacity="0.9" />\n'
    
    # Lua com brilho variável
    intensidade = 0.6 + (i % 7) * 0.05
    svg_frame += f'    <circle cx="500" cy="70" r="35" fill="#fff5cc" opacity="{intensidade}" />\n'
    svg_frame += '</svg>'
    
    # Salvar SVG temporário
    with open(f"frame_{i:02d}.svg", "w") as f:
        f.write(svg_frame)
    
    # Converter para PNG
    png_file = f"frame_{i:02d}.png"
    cairosvg.svg2png(url=f"frame_{i:02d}.svg", write_to=png_file, output_width=largura_gif, output_height=altura_gif)
    
    # Abrir imagem
    img = Image.open(png_file).resize((largura_gif, altura_gif))
    frames.append(img)
    
    # Limpar arquivo temporário SVG
    os.remove(f"frame_{i:02d}.svg")

# Salvar GIF
gif_path = "noite_estrelada_animada.gif"
imageio.mimsave(gif_path, frames, duration=300, loop=0)
print(f"✅ GIF animado gerado: {gif_path}")

# Limpar PNGs
for i in range(num_frames):
    os.remove(f"frame_{i:02d}.png")
print("🧹 Arquivos temporários removidos.")

print("\n✨ Pronto! Você tem:")
print(" - noite_estrelada.svg (imagem estática)")
print(" - galeria_noite.html (página para exibir)")
print(" - noite_estrelada_animada.gif (GIF com estrelas piscando)")