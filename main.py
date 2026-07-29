from dotenv import load_dotenv
from app.telegram_bot import BotAgenda

def main():
    load_dotenv()
    
    # Instancia o bot e coloca para rodar
    meu_bot = BotAgenda()
    meu_bot.rodar()

if __name__ == '__main__':
    main()