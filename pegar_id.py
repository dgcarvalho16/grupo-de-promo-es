import os

import requests
from dotenv import load_dotenv

load_dotenv()
token = os.getenv("TELEGRAM_TOKEN")

base = f"https://api.telegram.org/bot{token}"

# 1) Testa se o token é válido
r = requests.get(f"{base}/getMe", timeout=15).json()
if not r.get("ok"):
    print("Token inválido:", r.get("description"))
    print("Confira o TELEGRAM_TOKEN no .env (sem aspas, sem espaços).")
    raise SystemExit

print("Token OK. Bot:", r["result"]["username"])

# 2) Lista os chats que o bot enxerga
r = requests.get(f"{base}/getUpdates", timeout=15).json()
vistos = set()
for item in r.get("result", []):
    msg = item.get("message") or item.get("channel_post") or {}
    chat = msg.get("chat")
    if chat and chat["id"] not in vistos:
        vistos.add(chat["id"])
        print(chat["id"], "-", chat.get("title") or chat.get("first_name"))

if not vistos:
    print("Nenhum chat encontrado. Mande uma mensagem no grupo/canal e rode de novo.")
    