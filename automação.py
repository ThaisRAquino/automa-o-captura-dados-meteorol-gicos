import tkinter as tk
from tkinter import messagebox, Label, Button, StringVar, Entry, Frame
import pandas as pd
import requests
import datetime
import os
from dotenv import load_dotenv

load_dotenv()

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Captura de Dados Meteorológicos")
        self.root.geometry("500x400")
        self.root.configure(bg="#c387b1")
        
        # Configuração da interface
        self.title_label = Label(root, text="Captador de Temperatura", 
                                font=("Arial", 14, "bold"), bg="#f3e7ef")
        self.title_label.pack(pady=15)
        
        # Frame para seleção de cidade
        self.city_frame = Frame(root, bg="#f3e7ef")
        self.city_frame.pack(pady=10)
        
        self.city_label = Label(self.city_frame, text="Cidade:", font=("Arial", 12), bg="#f3e7ef")
        self.city_label.pack(side=tk.LEFT, padx=5)
        
        self.city_var = StringVar(value="São Paulo")
        self.city_entry = Entry(self.city_frame, textvariable=self.city_var, font=("Arial", 12), width=15)
        self.city_entry.pack(side=tk.LEFT, padx=5)
        
        self.info_label = Label(root, text="Clique no botão buscar.",
                               font=("Arial", 12), bg="#f3e7ef")
        self.info_label.pack(pady=10)
        
        # Labels para exibir resultado
        self.result_frame = Frame(root, bg="#f3e7ef")
        self.result_frame.pack(pady=10, fill=tk.X)
        
        self.temperatura_label = Label(self.result_frame, text="Temperatura: --", font=("Arial", 12), bg="#f3e7ef")
        self.temperatura_label.pack(pady=5)
        
        self.umidade_label = Label(self.result_frame, text="Umidade: --", font=("Arial", 12), bg="#f3e7ef")
        self.umidade_label.pack(pady=5)
        
        self.status_label = Label(self.result_frame, text="Situação: --", font=("Arial", 12), bg="#f3e7ef")
        self.status_label.pack(pady=5)
        
        self.time_label = Label(self.result_frame, text="Última atualização: --", font=("Arial", 10), bg="#f3e7ef")
        self.time_label.pack(pady=5)
        
        # Botão para buscar previsão
        self.search_button = Button(root, text="Buscar Previsão", font=("Arial", 12, "bold"),
                                  command=self.get_weather, bg="#4CAF50", fg="white",
                                  padx=20, pady=10)
        self.search_button.pack(pady=15)
        
        # Definindo o caminho do arquivo de dados
        self.data_file = "dados_meteorologicos.xlsx"

        # API Key (lida da variável de ambiente OPENWEATHER_API_KEY, definida em um arquivo .env)
        self.api_key = os.getenv("OPENWEATHER_API_KEY")
        if not self.api_key:
            messagebox.showerror(
                "Erro de configuração",
                "Chave de API não encontrada.\n\n"
                "Crie um arquivo .env na raiz do projeto com:\n"
                "OPENWEATHER_API_KEY=sua_chave_aqui\n\n"
                "Veja o arquivo .env.example para referência."
            )

        # Verificar se o arquivo existe, caso contrário, criar
        self.check_data_file()
        
    def check_data_file(self):
        """Verifica se o arquivo de dados existe, se não, cria um novo."""
        if not os.path.exists(self.data_file):
            # Criar um DataFrame vazio com as colunas necessárias
            df = pd.DataFrame(columns=["Data/Hora", "Cidade", "Temperatura", "Umidade do Ar", "Condição"])
            # Salvar o DataFrame como um arquivo Excel
            df.to_excel(self.data_file, index=False)
            print(f"Arquivo {self.data_file} criado com sucesso.")
    
    def get_weather(self):
        """Obtém dados meteorológicos"""
        try:
            if not self.api_key:
                messagebox.showerror("Erro", "Chave de API não configurada. Verifique o arquivo .env.")
                return

            # Obter cidade da entrada
            cidade = self.city_var.get().strip()
            if not cidade:
                messagebox.showerror("Erro", "Por favor, insira o nome de uma cidade")
                return
            
            # Atualizar status
            self.temperatura_label.config(text="Temperatura: Buscando...")
            self.umidade_label.config(text="Umidade: Buscando...")
            self.status_label.config(text="Situação: Buscando...")
            self.root.update()
            
            # Construir URL da API com parâmetros
            base_url = "https://api.openweathermap.org/data/2.5/weather"
            params = {
                'q': cidade,
                'appid': self.api_key,
                'units': 'metric',  # Para temperatura em Celsius
                'lang': 'pt_br'     # Para descrições em português
            }
            
            # Fazer a requisição à API
            response = requests.get(base_url, params=params)
            
            if response.status_code == 200:
                # Converter resposta para JSON
                data = response.json()
                
                # Extrair dados
                temperatura = data['main']['temp']
                umidade = data['main']['humidity']
                condicao = data['weather'][0]['description']
                
                # Formatar os dados
                temperatura_formatted = f"{temperatura:.1f}°C"
                umidade_formatted = f"{umidade}%"
                
                # Data e hora atual
                data_hora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
                
                # Atualizar a interface
                self.temperatura_label.config(text=f"Temperatura: {temperatura_formatted}")
                self.umidade_label.config(text=f"Umidade: {umidade_formatted}")
                self.status_label.config(text=f"Situação: {condicao.capitalize()}")
                self.time_label.config(text=f"Última atualização: {data_hora}")
                
                # Carregar o arquivo existente
                df = pd.read_excel(self.data_file)
                
                # Adicionar nova linha
                nova_linha = pd.DataFrame({
                    "Data/Hora": [data_hora],
                    "Cidade": [cidade],
                    "Temperatura": [temperatura_formatted],
                    "Umidade do Ar": [umidade_formatted],
                    "Condição": [condicao.capitalize()]
                })
                
                df = pd.concat([df, nova_linha], ignore_index=True)
                
                # Salvar o arquivo atualizado
                df.to_excel(self.data_file, index=False)
                
                messagebox.showinfo("Sucesso", "Dados meteorológicos registrados com sucesso!")
                
            elif response.status_code == 404:
                self.temperatura_label.config(text="Temperatura: --")
                self.umidade_label.config(text="Umidade: --")
                self.status_label.config(text="Situação: --")
                self.time_label.config(text="Última atualização: --")
                messagebox.showerror("Erro", f"Cidade '{cidade}' não encontrada. Verifique o nome e tente novamente.")
                
            elif response.status_code == 401:
                self.temperatura_label.config(text="Temperatura: --")
                self.umidade_label.config(text="Umidade: --")
                self.status_label.config(text="Situação: --")
                self.time_label.config(text="Última atualização: --")
                messagebox.showerror("Erro", "Chave de API inválida ou não fornecida. Por favor, verifique sua configuração.")
                
            else:
                self.temperatura_label.config(text="Temperatura: --")
                self.umidade_label.config(text="Umidade: --")
                self.status_label.config(text="Situação: --")
                self.time_label.config(text="Última atualização: --")
                messagebox.showerror("Erro", f"Erro ao acessar a API. Código: {response.status_code}")
                
        except Exception as e:
            self.temperatura_label.config(text="Temperatura: --")
            self.umidade_label.config(text="Umidade: --")
            self.status_label.config(text="Situação: --")
            self.time_label.config(text="Última atualização: --")
            messagebox.showerror("Erro", f"Ocorreu um erro durante a captura de dados: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()