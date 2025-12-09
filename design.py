import tkinter as tk
from tkinter import ttk

'''def buscar_cep():
    cep = entry_cep.get().strip()

    # LIMPA LABELS
    label_endereco_value.config(text="")
    label_bairro_value.config(text="")
    label_cidade_value.config(text="")
    label_estado_value.config(text="")

    # EXEMPLO TEMPORÁRIO (substitua com sua API depois)
    label_endereco_value.config(text="Rua Exemplo")
    label_bairro_value.config(text="Centro")
    label_cidade_value.config(text="São Paulo")
    label_estado_value.config(text="SP")

    print("Buscando CEP:", cep)
'''

# ===================== JANELA =====================
def criar_interface():
    root = tk.Tk()
    root.title("Consulta CEP")
    root.geometry("460x320")
    root.configure(bg="#F0F0F0")

    # ======= Estilos =======
    style = ttk.Style()
    style.configure("TLabel", font=("Segoe UI", 10), background="#F0F0F0")
    style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=6)

    # ======= TÍTULO =======
    titulo = ttk.Label(root, text="Consulta de Endereço por CEP", font=("Segoe UI", 14, "bold"))
    titulo.pack(pady=10)

    # ======= FRAME PRINCIPAL =======
    frame = tk.Frame(root, bg="#F0F0F0")
    frame.pack(pady=10)

    # ===== CAMPO CEP =====
    ttk.Label(frame, text="CEP:").grid(row=0, column=0, sticky="w")
    entry_cep = ttk.Entry(frame, width=20)
    entry_cep.grid(row=0, column=1, padx=5, pady=5)

    btn_buscar = ttk.Button(frame, text="Pesquisar",)
    btn_buscar.grid(row=0, column=2, padx=10, pady=5)

    # ===== RESULTADOS (LABELS) =====

    # Endereço
    ttk.Label(frame, text="Endereço:").grid(row=1, column=0, sticky="w")
    label_endereco_value = ttk.Label(frame, text="", width=40, relief="solid", anchor="w")
    label_endereco_value.grid(row=1, column=1, columnspan=2, padx=5, pady=5)

    # Bairro
    ttk.Label(frame, text="Bairro:").grid(row=2, column=0, sticky="w")
    label_bairro_value = ttk.Label(frame, text="", width=40, relief="solid", anchor="w")
    label_bairro_value.grid(row=2, column=1, columnspan=2, padx=5, pady=5)

    # Cidade
    ttk.Label(frame, text="Cidade:").grid(row=3, column=0, sticky="w")
    label_cidade_value = ttk.Label(frame, text="", width=40, relief="solid", anchor="w")
    label_cidade_value.grid(row=3, column=1, columnspan=2, padx=5, pady=5)

    # Estado
    ttk.Label(frame, text="Estado:").grid(row=4, column=0, sticky="w")
    label_estado_value = ttk.Label(frame, text="", width=40, relief="solid", anchor="w")
    label_estado_value.grid(row=4, column=1, columnspan=2, padx=5, pady=5)


    return root,style,frame,entry_cep,btn_buscar,label_endereco_value,label_bairro_value,label_cidade_value,label_estado_value
    


