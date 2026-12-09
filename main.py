import json
import os
import time
import requests

import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("9269673380:AAHofjAZFPnw66vHC3VL1SEDkHxKBSVCu_s")
CHAT_ID = os.getenv("promocoesdaniel1")

if not TOKEN:
    raise RuntimeError("TELEGRAM_TOKEN não encontrado. Confira o arquivo .env")

if not CHAT_ID:
    raise RuntimeError("CHAT_ID não encontrado. Confira o arquivo .env")


def enviar_mensagem(texto):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    resposta = requests.post(url, data={"chat_id": CHAT_ID, "text": texto})
    print(resposta.json())


def carregar_produtos():
    with open("produtos.json", "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def montar_mensagem(produto):
    desconto = round(
        (1 - produto["preco_novo"] / produto["preco_antigo"]) * 100
    )
    return (
        f"🔥 {produto['nome']}\n\n"
        f"{produto['descricao']}\n\n"
        f"💰 De R$ {produto['preco_antigo']:.2f} por R$ {produto['preco_novo']:.2f} "
        f"({desconto}% OFF)\n\n"
        f"🛒 Compre aqui: {produto['link']}\n\n"
        f"📢 Publicidade"
    )


def main():
    produtos = carregar_produtos()
    for produto in produtos:
        mensagem = montar_mensagem(produto)
        enviar_mensagem(mensagem)
        time.sleep(3)  # pausa entre mensagens para não sobrecarregar o Telegram


main()