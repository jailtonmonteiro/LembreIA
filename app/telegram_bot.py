import os
import json
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from app.gemini_ia import ExtratorIA
from dotenv import load_dotenv

class BotAgenda:
    def __init__(self):
        load_dotenv()
        token = os.getenv("TELEGRAM_TOKEN")
        if not token:
            raise ValueError("TELEGRAM_TOKEN não encontrado no .env")
            
        self.ia = ExtratorIA()
        self.app = Application.builder().token(token).build()
        self._configurar_rotas()

    def _configurar_rotas(self):
        self.app.add_handler(CommandHandler("start", self.start))
        self.app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.processar_mensagem))

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        await update.message.reply_text("O que vamos agendar hoje?")

    async def processar_mensagem(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        mensagem_espera = await update.message.reply_text("Processando... 🧠")
        
        try:
            # Chama o método da classe ExtratorIA
            json_resultado = self.ia.extrair_dados_evento(update.message.text)
            dados = json.loads(json_resultado)
            
            resposta = f"**Dados Extraídos:**\n```json\n{json.dumps(dados, indent=2, ensure_ascii=False)}\n```"
            await mensagem_espera.edit_text(resposta, parse_mode='Markdown')
            
        except json.JSONDecodeError:
            await mensagem_espera.edit_text("Erro: A IA não retornou um JSON válido.")
        except Exception as e:
            await mensagem_espera.edit_text(f"Ocorreu um erro: {e}")

    def rodar(self):
        print("Bot em execução...")
        self.app.run_polling(allowed_updates=Update.ALL_TYPES)