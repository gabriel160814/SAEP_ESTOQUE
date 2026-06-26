import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from banco import cadastrar_produto, listar_produtos, excluir_produto

janela = tk.Tk()
janela.title("SAEP Estoque Facil")
janela.geometry("760x560")

frame_form = tk.Frame(janela)
frame_form.pack(padx=20, pady=10)
frame_form.grid_columnconfigure(0, weight=1)
frame_form.grid_columnconfigure(1, weight=1)

titulo = tk.Label(
    frame_form,
    text="SAEP Estoque Facil",
    font=("Arial", 18, "bold")
)
titulo.grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(frame_form, text="Nome do Produto:").grid(row=1, column=0, sticky="e", pady=2)
entrada_nome = tk.Entry(frame_form, width=40)
entrada_nome.grid(row=1, column=1, pady=2, sticky="w")

tk.Label(frame_form, text="Categoria:").grid(row=2, column=0, sticky="e", pady=2)
entrada_categoria = tk.Entry(frame_form, width=40)
entrada_categoria.grid(row=2, column=1, pady=2, sticky="w")

tk.Label(frame_form, text="Quantidade:").grid(row=3, column=0, sticky="e", pady=2)
entrada_quantidade = tk.Entry(frame_form, width=40)
entrada_quantidade.grid(row=3, column=1, pady=2, sticky="w")

tk.Label(frame_form, text="Preço:").grid(row=4, column=0, sticky="e", pady=2)
entrada_preco = tk.Entry(frame_form, width=40)
entrada_preco.grid(row=4, column=1, pady=2, sticky="w")

frame_tabela = tk.Frame(janela)
frame_tabela.pack(padx=20, pady=5, fill="both", expand=True)

colunas = ("ID", "Nome", "Categoria", "Quantidade", "Preço")
tabela = ttk.Treeview(frame_tabela, columns=colunas, show="headings", height=12)
for col in colunas:
    tabela.heading(col, text=col)
    tabela.column(col, width=120, anchor="center")

tabela.column("ID", width=50)
tabela.pack(side="left", fill="both", expand=True)

scrollbar = ttk.Scrollbar(frame_tabela, orient="vertical", command=tabela.yview)
tabela.configure(yscroll=scrollbar.set)
scrollbar.pack(side="right", fill="y")


def atualizar_tabela():
    for item in tabela.get_children():
        tabela.delete(item)

    produtos = listar_produtos()
    for produto in produtos:
        tabela.insert("", tk.END, values=produto)


def salvar():
    nome = entrada_nome.get().strip()
    categoria = entrada_categoria.get().strip()
    quantidade = entrada_quantidade.get().strip()
    preco = entrada_preco.get().strip()

    if not nome or not categoria or not quantidade or not preco:
        messagebox.showwarning("Atenção", "Preencha todos os campos.")
        return

    try:
        cadastrar_produto(nome, categoria, int(quantidade), float(preco))
    except ValueError:
        messagebox.showerror("Erro", "Quantidade deve ser um numero inteiro e preço deve ser um numero valido.")
        return
    except Exception as e:
        messagebox.showerror("Erro", f"Falha ao cadastrar o produto: {e}")
        return

    messagebox.showinfo("Sucesso", "Produto cadastrado com sucesso!")
    entrada_nome.delete(0, tk.END)
    entrada_categoria.delete(0, tk.END)
    entrada_quantidade.delete(0, tk.END)
    entrada_preco.delete(0, tk.END)
    entrada_nome.focus_set()
    atualizar_tabela()


def limpar_campos():
    entrada_nome.delete(0, tk.END)
    entrada_categoria.delete(0, tk.END)
    entrada_quantidade.delete(0, tk.END)
    entrada_preco.delete(0, tk.END)
    entrada_nome.focus_set()


def excluir():
    item_selecionado = tabela.selection()
    if not item_selecionado:
        messagebox.showwarning("Atenção", "Selecione um produto para excluir.")
        return

    item = tabela.item(item_selecionado)
    id_produto = item["values"][0]

    try:
        excluir_produto(id_produto)
    except Exception as e:
        messagebox.showerror("Erro", f"Falha ao excluir o produto: {e}")
        return

    atualizar_tabela()
    messagebox.showinfo("Sucesso", "Produto excluido com sucesso!")


frame_botoes = tk.Frame(janela)
frame_botoes.pack(padx=20, pady=10)

botao_salvar = tk.Button(frame_botoes, text="Cadastrar Produto", command=salvar, width=20)
botao_salvar.grid(row=0, column=0, padx=5, pady=5)

botao_limpar = tk.Button(frame_botoes, text="Limpar Campos", command=limpar_campos, width=20)
botao_limpar.grid(row=0, column=1, padx=5, pady=5)

botao_excluir = tk.Button(frame_botoes, text="Excluir Produto", command=excluir, width=20)
botao_excluir.grid(row=0, column=2, padx=5, pady=5)

atualizar_tabela()

janela.mainloop()
