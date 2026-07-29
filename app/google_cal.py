import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

class GerenciadorAgenda:
    SCOPES = ['https://www.googleapis.com/auth/calendar.events']

    def __init__(self):
        self.creds = None
        self._autenticar()
        self.servico = build('calendar', 'v3', credentials=self.creds)

    def _autenticar(self):
        """Lida com a autenticação local do usuário no Google"""
        # O arquivo token.json armazena os tokens de acesso e atualização do usuário.
        if os.path.exists('token.json'):
            self.creds = Credentials.from_authorized_user_file('token.json', self.SCOPES)
        
        if not self.creds or not self.creds.valid:
            if self.creds and self.creds.expired and self.creds.refresh_token:
                self.creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(
                    'credentials.json', self.SCOPES)
                self.creds = flow.run_local_server(port=0)
            
            with open('token.json', 'w') as token:
                token.write(self.creds.to_json())

    def criar_evento(self, dados_json: dict) -> str:
        """Recebe o dicionário estruturado pela IA e insere na agenda"""
        evento_formatado = {
            'summary': dados_json.get('Titulo', 'Evento sem título'),
            'location': dados_json.get('Local', ''),
            'description': dados_json.get('Descricao', ''),
            'start': {
                'dateTime': dados_json.get('Data_Inicio'),
                'timeZone': 'America/Sao_Paulo',
            },
            'end': {
                'dateTime': dados_json.get('Data_Fim'),
                'timeZone': 'America/Sao_Paulo',
            },
        }

        try:
            evento_criado = self.servico.events().insert(calendarId='primary', body=evento_formatado).execute()
            link_evento = evento_criado.get('htmlLink')
            return f"✅ Evento criado com sucesso!\n[Clique aqui para ver na agenda]({link_evento})"
            
        except HttpError as erro:
            print(f"Erro ao consultar API do Calendar: {erro}")
            return "❌ Falha ao salvar o evento na agenda."