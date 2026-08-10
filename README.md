# Captador de Dados Meteorológicos

Aplicação desktop em Python (Tkinter) que consulta a previsão do tempo de uma cidade em tempo real através da API do [OpenWeatherMap](https://openweathermap.org/api) e registra automaticamente cada consulta em uma planilha Excel (`dados_meteorologicos.xlsx`), formando um histórico de temperatura, umidade e condição do tempo ao longo do tempo.

## Funcionalidades

- Interface gráfica simples para digitar o nome de uma cidade
- Busca de temperatura, umidade e condição do tempo em tempo real
- Registro automático de cada consulta em planilha `.xlsx`
- Tratamento de erros (cidade não encontrada, chave de API inválida, falhas de conexão)

## Pré-requisitos

- Python 3.8+
- Uma chave de API gratuita do [OpenWeatherMap](https://home.openweathermap.org/api_keys)

## Instalação

1. Clone o repositório:
   ```bash
   git clone <url-do-repositorio>
   cd <nome-da-pasta>
   ```

2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

3. Obtenha sua chave de API gratuita:
   - Crie uma conta em [home.openweathermap.org/users/sign_up](https://home.openweathermap.org/users/sign_up)
   - Acesse [home.openweathermap.org/api_keys](https://home.openweathermap.org/api_keys) e copie sua chave (a chave pode levar até algumas horas para ser ativada após o cadastro)

4. Configure a chave no projeto:
   - Copie o arquivo `.env.example` para um novo arquivo chamado `.env`
   - Abra o `.env` e substitua `sua_chave_aqui` pela chave copiada:
     ```
     OPENWEATHER_API_KEY=sua_chave_aqui
     ```
   - O arquivo `.env` é ignorado pelo Git (veja `.gitignore`), então sua chave nunca é enviada ao repositório

## Uso

```bash
python "automação.py"
```

1. Digite o nome de uma cidade no campo de texto
2. Clique em "Buscar Previsão"
3. Os dados exibidos na tela também são salvos automaticamente em `dados_meteorologicos.xlsx`

## Estrutura do projeto

```
.
├── automação.py           # Aplicação principal
├── requirements.txt        # Dependências do projeto
├── .env.example             # Modelo de configuração da chave de API
└── dados_meteorologicos.xlsx  # Histórico de consultas (gerado automaticamente)
```

## Tecnologias

- [Tkinter](https://docs.python.org/3/library/tkinter.html) — interface gráfica
- [Pandas](https://pandas.pydata.org/) — manipulação e persistência dos dados
- [Requests](https://docs.python-requests.org/) — chamadas à API
- [python-dotenv](https://pypi.org/project/python-dotenv/) — carregamento de variáveis de ambiente

## Licença

Projeto acadêmico desenvolvido para fins de portfólio.
