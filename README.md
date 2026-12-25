# Matheo Calcu

Chatbot web que resolve equações de 1º grau (ex.: `2x + 5 = 15`), mostra o passo a passo e salva o histórico da conversa.

**Vídeo de demonstração:** https://www.youtube.com/watch?v=RvY2lXHevx8

## Nome e design
O nome "Matheo Calcu" foi escolhido a partir de um prompt de sugestões de nomes no Gemini. As cores foram inspiradas em protótipos já existentes, pesquisados no Google.

## Tecnologias
Python 3.11.2, Flask, SQLite, HTML, CSS e JavaScript.

## Ferramentas
- **Figma:** protótipo para organizar o raciocínio e mostrar o chatbot em ação.
- **NotebookLM:** slide com o caminho da mensagem até a resposta chegar ao usuário.
- **Zoom:** gravação do vídeo.

## Como executar (Linux)
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python app.py

Acesse http://127.0.0.1:5000

## Limitações
Aceita apenas equações como `ax + b = c`, com números inteiros. O histórico é único e não separado por usuário.

## Uso de IA
- **Claude (Anthropic):** gerou a base do código e sugeriu os estilos e ajustes da interface.
- **Gemini:** sugestões de nome.
- **NotebookLM:** apoio na criação do slide.
