import requests
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox


from design import criar_interface
root,style,frame,entry_cep,btn_buscar,label_endereco_value,label_bairro_value,label_cidade_value,label_estado_value= criar_interface()


def limpar_tela():
    entry_cep.delete(0, 'end')
    label_endereco_value.config(text='')
    label_bairro_value.config(text='')
    label_cidade_value.config(text='')
    label_estado_value.config(text='')


def buscar_cep(): 
    cep = entry_cep.get() 
    link = f'https://viacep.com.br/ws/{cep}/json/'
    req = requests.get(link)
    if req.status_code == 200 and "erro" not in req.json():
        dicionario = req.json()

        label_endereco_value.config(text=dicionario['logradouro'])
        label_bairro_value.config(text=dicionario['bairro'])
        label_cidade_value.config(text=dicionario['localidade'])
        label_estado_value.config(text=dicionario['uf'])

        #print(f'CEP: {cep}\nEndereço: {rua}\nBairro: {bairro}\nCidade: {cidade}\nEstado: {estado}')

    else:
        limpar_tela()
        entry_cep.focus
        messagebox.showerror('ERRO','Endereço não encontrado')
        

btn_buscar.config(command=buscar_cep)



root.resizable(False, False)
#centralizar_janela(window,711,646)
root.mainloop()