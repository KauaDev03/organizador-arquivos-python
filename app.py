import shutil, os
from datetime import datetime

pasta_origem = 'arquivos'

tipos_arquivos = {
    '.pdf': 'PDFs',
    '.xlsx': 'Planilhas',
    '.png': 'Imagens',
    '.zip': 'ZIP',
    None: 'Outros'
}

def registrar_log(arquivo, pasta_destino):
    data_hora = datetime.now().strftime('%d-%m-%Y %H:%M:%S')
    with open('log.txt', 'a', encoding='utf-8') as log:
        log.write(
            f'{data_hora} - O arquivo {arquivo} foi movido para a pasta {pasta_destino}\n'
        )

def mover_arquivos(pasta_atual, arquivo, pasta_destino):
    shutil.move(
        os.path.join(pasta_atual, arquivo),
        os.path.join(pasta_destino, arquivo)
    )
    registrar_log(arquivo, pasta_destino)


def verificar_pasta(pasta, arquivos_movidos):
    arquivos_restantes = len(os.listdir(pasta))

    print('='*40)
    print('RELATÓRIO FINAL')
    print('='*40)

    print(f'Número total de arquivos restantes na pasta "{pasta}": {arquivos_restantes}')
    print(f'Foram movidos: {arquivos_movidos} arquivos.')

    

arquivos_movidos = 0


for arquivo in os.listdir(pasta_origem):
    extensao = os.path.splitext(arquivo)[1].lower()
    pasta_destino = tipos_arquivos.get(extensao, 'Outros')
    
    mover_arquivos(pasta_origem, arquivo, pasta_destino)
    arquivos_movidos += 1

    print(f'O arquivo {arquivo} foi movido para a pasta {pasta_destino} com sucesso!')
 

verificar_pasta(pasta_origem)

