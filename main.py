from time import sleep
import pandas as pd
import pyautogui as pag

site = 'https://dlp.hashtagtreinamentos.com/python/intensivao/login'
email = '' #coloque alguma coisa aqui para testar
senha = 'senha'
#O email e senha não são reais, o site aceita qualquer um, já que é para uma aula.

pag.PAUSE = 0.35

file = "produtos.csv"
tabela = pd.read_csv(file)

def login() -> None:
    pag.press('win')
    pag.write('edge')
    pag.press('enter')

    sleep(2)

    pag.write(site)
    pag.press('enter')

    sleep(2)

    pag.press('tab')
    pag.write(email)
    pag.press('tab')
    pag.write(senha)
    pag.press('tab')
    pag.press('enter')

def cadastrar(cod_tabela: int) -> None:
    pag.click(931, 249)
    pag.write(str(tabela.loc[cod_tabela, 'codigo']))

    pag.press('tab')
    pag.write(str(tabela.loc[cod_tabela, 'marca']))

    pag.press('tab')
    pag.write(str(tabela.loc[cod_tabela, 'tipo']))

    pag.press('tab')
    pag.write(str(tabela.loc[cod_tabela, 'categoria']))

    pag.press('tab')
    pag.write(str(tabela.loc[cod_tabela, 'preco_unitario']))

    pag.press('tab')
    pag.write(str(tabela.loc[cod_tabela, 'custo']))

    pag.press('tab')
    if str(tabela.loc[cod_tabela, 'obs']) != 'nan':
        pag.write(str(tabela.loc[cod_tabela, 'obs']))

    pag.press('tab')
    pag.press('enter')
    pag.scroll(10000)

login()
for ind_prod in tabela.index[:10]: #para cadastrar todos os produtos, remover o :10
    cadastrar(ind_prod)
