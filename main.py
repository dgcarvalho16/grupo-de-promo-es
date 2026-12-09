import json
import os
import time

import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

if not TOKEN:
    raise RuntimeError("TELEGRAM_TOKEN não encontrado. Confira o arquivo .env")
if not CHAT_ID:
    raise RuntimeError("CHAT_ID não encontrado. Confira o arquivo .env")


def enviar_mensagem(texto):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    try:
        resposta = requests.post(
            url, data={"chat_id": CHAT_ID, "text": texto}, timeout=15
        )
        resposta.raise_for_status()
    except requests.RequestException as erro:
        print("Falha ao enviar mensagem:", type(erro).__name__)
        return False
    return True


def carregar_produtos():
    with open("produtos.json", "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def montar_mensagem(produto):
    antigo = produto["preco_antigo"]
    novo = produto["preco_novo"]
    desconto = round((1 - novo / antigo) * 100) if antigo > 0 else 0

    return (
        f"🔥 {produto['nome']}\n\n"
        f"{produto['descricao']}\n\n"
        f"💰 De R$ {antigo:.2f} por R$ {novo:.2f} ({desconto}% OFF)\n\n"
        f"🛒 Compre aqui: {produto['link']}\n\n"
        f"📢 Publicidade"
    )


def main():
    produtos = carregar_produtos()
    for produto in produtos:
        mensagem = montar_mensagem(produto)
        if enviar_mensagem(mensagem):
            print("Enviado:", produto["nome"])
        time.sleep(3)


if __name__ == "__main__":
    main()