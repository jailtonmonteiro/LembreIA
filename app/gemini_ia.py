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
        Você é um assistente de agendamento avançado. 
        Data/hora atuais do sistema: {agora}.
        Contexto geográfico do usuário: Região Metropolitana de Vitória (Vila Velha / Serra, Espírito Santo).
        
        Sua tarefa é extrair os dados. Se um local for mencionado (ex: nome de restaurante, shopping, hospital), use sua base de conhecimento para encontrar o endereço real desse estabelecimento na região do usuário.
        
        Retorne EXCLUSIVAMENTE um JSON válido com a seguinte estrutura:
        {{
            "Titulo": "Resumo curto do evento",
            "Data_Inicio": "Formato ISO 8601",
            "Data_Fim": "Formato ISO 8601",
            "Local": "Nome do estabelecimento + Endereço completo (Rua, Número, Bairro, Cidade - Estado). Se não for informado, retorne vazio.",
            "Descricao": "Outros detalhes"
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