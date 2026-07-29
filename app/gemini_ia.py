import os
from google import genai
from datetime import datetime

class ExtratorIA:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY não encontrada no .env")
            
        self.client = genai.Client(api_key=api_key)

    def extrair_dados_evento(self, texto_usuario: str) -> str:
        agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        prompt = f"""
        Você é um assistente de agendamento. Data/hora atuais: {agora}.
        Extraia as informações e retorne EXCLUSIVAMENTE um JSON com:
        {{
            "Titulo": "Resumo",
            "Data_Inicio": "ISO 8601",
            "Data_Fim": "ISO 8601",
            "Local": "Localização"
            "Descricao": "Detalhes"
        }}
        Mensagem do usuário: "{texto_usuario}"
        """
        
        response = self.client.models.generate_content(
            model='gemini-flash-latest',
            contents=prompt
        )
        
        texto = response.text.strip()
        
        # Limpeza básica do markdown
        if texto.startswith("```json"):
            texto = texto[7:-3]
        elif texto.startswith("```"):
            texto = texto[3:-3]
            
        return texto.strip()