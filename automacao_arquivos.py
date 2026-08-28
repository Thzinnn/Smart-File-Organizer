import os
import shutil
import tkinter as tk
from tkinter import filedialog
from datetime import datetime

root = tk.Tk()# Cria a janela de interação
root.withdraw() # esconde a janela de interação

print('Abrindo a janela de seleção...')
pasta_origem = filedialog.askdirectory(title="Selecione a pasta que deseja organizar")

if not pasta_origem:
    print("Nenhuma pasta selecionada. Programa encerrado")
    exit()

lista_arquivos = os.listdir(pasta_origem)
def arrumar_arquivos(lista_arquivos, pasta_origem):
    
    for arquivo in lista_arquivos:
        
        pastas_protegidas = ['Pastas', 'Documentos', 'Imagens','Planilhas','Compilados', 'Audios','Videos', 'Apresentações', 'Executável', 'Outros', 'relatório_limpeza.txt'  ]
        if arquivo in pastas_protegidas :
            continue
        
        caminho_arquivo = os.path.join(pasta_origem, arquivo)
        extensao = arquivo.split(".")[-1].lower()
        
        if os.path.isdir(caminho_arquivo):
            nome_pasta = 'Pastas'
        elif extensao in ['pdf', 'docx', 'odt', 'txt', 'doc', 'rtf' ]:
            nome_pasta = 'Documentos'
        elif extensao in ['png','jpg', 'jfif' ,'jpeg' ,'gif' ,'svg' ,'webp']:
            nome_pasta = 'Imagens'
        elif extensao in ['csv','xlsx','ods']:
            nome_pasta = 'Planilhas'
        elif extensao in ['zip','rar','7z', '7zip']:
            nome_pasta = 'Compilados'
        elif  extensao in ['mp3','wav','ogg']:
            nome_pasta = 'Audios'
        elif extensao in ['mp4','mkv','avi','mov']:
            nome_pasta = 'Videos'
        elif extensao in ['pptx']:
            nome_pasta = 'Apresentações'
        elif extensao in ['exe','msi','apk']:
            nome_pasta = 'Executável'
        else:
            nome_pasta = 'Outros'
        
        caminho_pasta_destino = os.path.join(pasta_origem, nome_pasta)
        os.makedirs(caminho_pasta_destino, exist_ok=True)#O exist_ok=True é a nossa rede de segurança: ele diz ao Python "crie a pasta, mas se ela já existir, siga o jogo e não quebre o código".)
        
        caminho_final = os.path.join(caminho_pasta_destino, arquivo)
        try:
            shutil.move(caminho_arquivo, caminho_final)
            print(f'')
            caminho_log = os.path.join(pasta_origem, 'relatório_limpeza.txt')
            now = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            with open(caminho_log, "a", encoding="utf-8") as arquivo_log:
                arquivo_log.write(f'{now} - Movido: {arquivo} -> {nome_pasta}\n')
        except PermissionError:
            print(f"Ignorado (Em uso): Não foi possível mover '{arquivo}'")
        except Exception as erro_generico:
            print(f"Erro ao mover '{arquivo}': {erro_generico}")
        
        

arrumar_arquivos(lista_arquivos, pasta_origem)