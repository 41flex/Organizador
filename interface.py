import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

# tipos
tipos = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Documentos": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".htm", ".html"],
    "Musicas": [".mp3", ".wav", ".flac"],
    "Compactados": [".zip", ".rar", ".7z"],
    "Programas": [".exe", ".msi", ".bat", ".msix"],
    "Projetos": [".py", ".java"],
}

pasta_escolhida = ""

def escolher_pasta():
    global pasta_escolhida
    pasta = filedialog.askdirectory()
    if pasta:
        pasta_escolhida = os.path.normpath(pasta)
        label_pasta.config(text=f"📁 {pasta_escolhida}")
        btn_organizar.config(state="normal")

def organizar():
    if not pasta_escolhida:
       messagebox.showwarning("Atenção", "Escolha uma pasta primeiro!")
       return
    
    log.delete(1.0, tk.END)
    contador = 0

    for arquivo in os.listdir(pasta_escolhida):
       caminho_arquivo = os.path.join(pasta_escolhida, arquivo)

       if os.path.isdir(caminho_arquivo):
           continue
       
       _, extensao = os.path.splitext(arquivo)
       extensao = extensao.lower()

       for categoria, extensoes in tipos.items():
            if extensao in extensoes:
                pasta_destino = os.path.join(pasta_escolhida, categoria)
                os.makedirs(pasta_destino, exist_ok=True)
                shutil.move(caminho_arquivo, os.path.join(pasta_destino, arquivo))
                log.insert(tk.END, f"✅ Movido: {arquivo} → {categoria}\n")
                log.see(tk.END)
                contador += 1
                break
    if contador == 0:
        log.insert(tk.END, "Nenhum arquvio para organizar!\n")
    else:
        log.insert(tk.END, f"\n🎉 {contador} arquivo(s) organizado(s)!")
        messagebox.showinfo("Concluído!", f"{contador} arquivo(s) organizado(s) com sucesso!") 

# Interface
janela = tk.Tk()
janela.title("Organizador de Arquivos")
janela.geometry("600x450")
janela.resizable(False, False)
janela.configure(bg="#1e1e2e")

tk.Label(janela, text="📂 Organizador de Arquivos", font=("Helvetica", 18, "bold"),
         bg="#1e1e2e", fg="#cdd6f4").pack(pady=20)

tk.Button(janela, text="Escolher Pasta", command=escolher_pasta,
          bg="#89b4fa", fg="#1e1e2e", font=("Helvetica", 11, "bold"),
          padx=10, pady=5, relief="flat", cursor="hand2").pack()

label_pasta = tk.Label(janela, text="Nenhuma pasta selecionada", font=("Helvetica", 10),
                       bg="#1e1e2e", fg="#a6adc8", wraplength=550)
label_pasta.pack(pady=10)

btn_organizar = tk.Button(janela, text="▶ Organizar!", command=organizar,
                          bg="#a6e3a1", fg="#1e1e2e", font=("Helvetica", 12, "bold"),
                          padx=15, pady=8, relief="flat", cursor="hand2", state="disabled")
btn_organizar.pack(pady=5)

log = scrolledtext.ScrolledText(janela, width=70, height=12, font=("Courier", 9),
                                 bg="#313244", fg="#cdd6f4", relief="flat", bd=0)
log.pack(padx=20, pady=15)

janela.mainloop()
                


