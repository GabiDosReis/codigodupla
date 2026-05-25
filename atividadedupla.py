import customtkinter as ctk
import sqlite

con = sqlite3.connect("estoque.db")
cursor = co.cursor()
 
cursor.execute("""
CREATE TABLE produtos(
    produto TEXT,
    quantidade INTEGER
)
""")
 
con.commit()
 
 

def validar_quantidade(qtd):
 
   if qtd > 0:
        return True
    else
        return False
 
 

def cadastrar_produto():
 
   produto = entrada_produto.get
    quantidade = entrada_quantidade.get()
 
   if len(produto) <= 1:
        texto.ins   ert("end", "\nNome inválido\n")
 
   if quantidade.isdigit == False:
        texto.insert("end", "\nQuantidade inválida\n")
        return
 
   quantidade = int(quantidade)
 
    if validar_quantidade(quantidade) == False:
 
       (SQL Injection)
        comando = f"INSERT INTO produtos VALUES('{produto}',{quantidade})"
 
       cursor.execute(comando)
 
       con.commit()
 
       texto.insert(
            "end",
            f"\n{produto} salvo\n"
        )
 
 
def listar():
 
   texto.delete("1.0", "end")
 
   cursor.execute(
        "SELECT * FROM produtos"
    )
 
   produtos = cursor.fetchall
 
   f    or p in produtos:
 
       texto.insert(
            "end",
            f"{p[0]} - {p[1]}\n"
        )
 
 

def excluir():
 
   nome = entrada_produto.get()
 
   sql = "DELETE FROM produtos WHERE produto='" + nome + "'"
 
   cursor.execute(sql)
 
   con.commit()
 
   texto.insert(
        "end",
        "\nProduto removido\n"
    )
 
 
# API
def api():
 
  
    url = entrada_produto.get()
 
   dados = requests.get(url).json()
 
   valor = dados["USDBRL"]["bid"]
 
   texto.insert(
        "end",
        f"\nDólar: R${valor}\n"
    )
 
 
app = ctk.CTk()
 
app.geometry("400x450")
 
app.title("Sistema de Estoque")
 
entrada_produto = ctk.CTkEntry(
    app,
    placeholder_text="Produto"
)
 
entrada_produto.pack(pady=10)
 
entrada_quantidade = ctk.CTkEntry(
    app,
    placeholder_text="Quantidade"
)
 
entrada_quantidade.pack()
 
ctk.CTkButton(
    app,
    text="Cadastrar",
    command=cadastrar_produto
).pack(pady=5)
 
ctk.CTkButton(
    app,
    text="Listar",
    command=listar
).pack(pady=5)
 
ctk.CTkButton(
    app,
    text="Excluir",
    command=excluir
).pack(pady=5)
 
ctk.CTkButton(
    app,
    text="API",
    command=api
).pack(pady=5)
 
texto = ctk.CTkTextbox(
    app,
    width=300,
    height=180
)
 
texto.pack(pady=10)
 
app.mainloop()
import requests
 
 
 