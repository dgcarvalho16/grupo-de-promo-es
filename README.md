# Grupo de Promoções

Bot em Python que envia promoções de produtos para um canal do Telegram,
com descrição, preço, desconto e link de afiliado.

## Como funciona

1. Lê a lista de produtos do arquivo `produtos.json`
2. Monta uma mensagem com nome, descrição, preços e desconto
3. Envia cada produto para o canal pela API do Telegram

## Como rodar

1. Clone o repositório e entre na pasta
2. Crie e ative o ambiente virtual:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
4. Copie o `.env.example` para `.env` e preencha com seu token
   (do @BotFather) e o ID do chat
5. Execute:
   ```bash
   python main.py
   ```

## Formato do produtos.json

```json
{
  "nome": "Fone Bluetooth XYZ",
  "descricao": "Descrição do produto",
  "preco_antigo": 199.90,
  "preco_novo": 119.90,
  "link": "https://..."
}
```

## Próximos passos

- Registrar produtos já enviados para não repetir
- Envio automático em horários definidos
- Busca automática de promoções

## Aviso

As mensagens contêm links de afiliado (publicidade).

