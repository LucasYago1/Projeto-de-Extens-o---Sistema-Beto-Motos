import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
from database import conectar_bd

# --- CORES DO SISTEMA (Baseadas nas imagens enviadas) ---
COR_MENU = "#FF9900"     # Laranja da barra lateral
COR_FUNDO = "#E0E0E0"    # Cinza claro do fundo do formulário
COR_TABELA = "#A0A0A0"   # Cinza escuro/área da tabela
COR_TEXTO = "#000000"
BG_FRAME = "#F5F5F5"
FONTE_PADRAO = ("Segoe UI", 10)
FONTE_TITULO = ("Segoe UI", 12, "bold")

class TelaLogin(tk.Frame):
    def __init__(self, parent, on_login_success):
        super().__init__(parent, bg=COR_FUNDO)
        self.on_login_success = on_login_success
        
        frame_central = tk.Frame(self, bg="white", bd=1, relief="solid", padx=30, pady=30)
        frame_central.place(relx=0.5, rely=0.5, anchor="center", width=380, height=350)
        
        tk.Label(frame_central, text="ACESSO AO SISTEMA", font=("Segoe UI", 16, "bold"), bg="white", fg="#333333").pack(pady=(0, 20))
        
        tk.Label(frame_central, text="Usuário", font=("Segoe UI", 10, "bold"), bg="white").pack(anchor="w", pady=(10, 2))
        self.txt_user = ttk.Entry(frame_central, font=FONTE_PADRAO)
        self.txt_user.pack(fill="x", ipady=4)
        self.txt_user.insert(0, "admin")
        
        tk.Label(frame_central, text="Senha", font=("Segoe UI", 10, "bold"), bg="white").pack(anchor="w", pady=(15, 2))
        self.txt_pass = ttk.Entry(frame_central, show="•", font=FONTE_PADRAO)
        self.txt_pass.pack(fill="x", ipady=4)
        self.txt_pass.insert(0, "admin123")
        
        tk.Button(frame_central, text="Entrar", font=("Segoe UI", 11, "bold"), bg=COR_MENU, fg="black", bd=1, relief="solid", cursor="hand2", command=self.validar_login).pack(fill="x", pady=30, ipady=5)
        
    def validar_login(self):
        conn = conectar_bd()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Usuarios WHERE Login = ? AND Senha = ?", (self.txt_user.get(), self.txt_pass.get()))
        resultado = cursor.fetchone()
        conn.close()
        
        if resultado:
            self.on_login_success()
        else:
            messagebox.showerror("Erro", "Credenciais incorretas!")

class PaginaPrincipal(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#333333") 
        
        try:
            # Tenta carregar a imagem da logo
            self.img_logo = tk.PhotoImage(file="logo.png")
            
            # Cria o componente de imagem
            lbl_logo = tk.Label(self, image=self.img_logo, bg="#333333")
            
            # TRUQUE IMPORTANTE: Prende a imagem na memória para o Windows não apagar
            lbl_logo.image = self.img_logo 
            
            lbl_logo.pack(expand=True)
            
        except Exception as erro:
            # Se der errado, imprime o motivo exato no terminal do VS Code e mostra o texto
            print(f"\n--- ERRO AO CARREGAR A LOGO ---")
            print(f"Motivo: {erro}\n")
            tk.Label(self, text="BETO MOTOS\nOFICINA ESPECIALIZADA", font=("Segoe UI", 36, "bold"), bg="#333333", fg=COR_MENU, justify="center").pack(expand=True)

class PaginaFornecedores(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=COR_FUNDO)
        self.id_selecionado = None
        
        frame_top = tk.Frame(self, bg=COR_FUNDO, padx=20, pady=20)
        frame_top.pack(fill="x")
        
        tk.Label(frame_top, text="Nome Empresa:", bg=COR_FUNDO, font=FONTE_PADRAO).grid(row=0, column=0, sticky="e", padx=5, pady=5)
        self.entry_nome = ttk.Entry(frame_top, width=40)
        self.entry_nome.grid(row=0, column=1, sticky="w", pady=5)
        
        tk.Label(frame_top, text="Telefone:", bg=COR_FUNDO, font=FONTE_PADRAO).grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.entry_fone = ttk.Entry(frame_top, width=40)
        self.entry_fone.grid(row=1, column=1, sticky="w", pady=5)
        
        tk.Label(frame_top, text="E-mail:", bg=COR_FUNDO, font=FONTE_PADRAO).grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.entry_email = ttk.Entry(frame_top, width=40)
        self.entry_email.grid(row=2, column=1, sticky="w", pady=5)
        
        frame_botoes = tk.Frame(frame_top, bg=COR_FUNDO)
        frame_botoes.grid(row=0, column=2, rowspan=3, padx=30)
        
        tk.Button(frame_botoes, text="Salvar", width=15, font=FONTE_TITULO, bg="white", relief="solid", bd=1, command=self.inserir).pack(pady=2)
        tk.Button(frame_botoes, text="Atualizar", width=15, font=FONTE_PADRAO, bg="white", relief="solid", bd=1, command=self.atualizar).pack(pady=2)
        tk.Button(frame_botoes, text="Excluir", width=15, font=FONTE_PADRAO, bg="white", relief="solid", bd=1, command=self.excluir).pack(pady=2)
        tk.Button(frame_botoes, text="Limpar", width=15, font=FONTE_PADRAO, bg="white", relief="solid", bd=1, command=self.limpar).pack(pady=2)
        
        frame_bottom = tk.Frame(self, bg=COR_TABELA, bd=2, relief="sunken")
        frame_bottom.pack(expand=True, fill="both")
        
        self.tree = ttk.Treeview(frame_bottom, columns=("ID", "Nome", "Telefone", "Email"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Nome", text="Empresa")
        self.tree.heading("Telefone", text="Telefone")
        self.tree.heading("Email", text="E-mail")
        self.tree.pack(expand=True, fill="both")
        self.tree.bind("<<TreeviewSelect>>", self.selecionar_linha)
        
        self.listar()

    def listar(self):
        for item in self.tree.get_children(): self.tree.delete(item)
        conn = conectar_bd()
        for linha in conn.execute("SELECT * FROM Fornecedores").fetchall():
            self.tree.insert("", "end", values=linha)
        conn.close()

    def limpar(self):
        self.id_selecionado = None
        self.entry_nome.delete(0, tk.END); self.entry_fone.delete(0, tk.END); self.entry_email.delete(0, tk.END)

    def inserir(self):
        nome = self.entry_nome.get()
        if not nome: return
        conn = conectar_bd()
        conn.execute("INSERT INTO Fornecedores (Nome_Empresa, Telefone, Email) VALUES (?, ?, ?)", (nome, self.entry_fone.get(), self.entry_email.get()))
        conn.commit()
        conn.close()
        self.listar(); self.limpar()

    def selecionar_linha(self, event):
        selecao = self.tree.selection()
        if selecao:
            valores = self.tree.item(selecao[0], "values")
            self.id_selecionado = valores[0]
            self.entry_nome.delete(0, tk.END); self.entry_nome.insert(0, valores[1])
            self.entry_fone.delete(0, tk.END); self.entry_fone.insert(0, valores[2])
            self.entry_email.delete(0, tk.END); self.entry_email.insert(0, valores[3])

    def atualizar(self):
        if not self.id_selecionado: return
        conn = conectar_bd()
        conn.execute("UPDATE Fornecedores SET Nome_Empresa=?, Telefone=?, Email=? WHERE ID_Fornecedor=?", (self.entry_nome.get(), self.entry_fone.get(), self.entry_email.get(), self.id_selecionado))
        conn.commit()
        conn.close()
        self.listar(); self.limpar()

    def excluir(self):
        if not self.id_selecionado: return
        try:
            conn = conectar_bd()
            conn.execute("DELETE FROM Fornecedores WHERE ID_Fornecedor=?", (self.id_selecionado,))
            conn.commit()
            conn.close()
            self.listar(); self.limpar()
        except sqlite3.IntegrityError:
            messagebox.showerror("Erro", "Fornecedor possui peças vinculadas.")

class PaginaPecas(tk.Frame):
    def __init__(self, parent, callback_atualizar):
        super().__init__(parent, bg=COR_FUNDO)
        self.callback = callback_atualizar
        self.id_selecionado = None
        self.fornecedores_map = {}
        
        frame_top = tk.Frame(self, bg=COR_FUNDO, padx=20, pady=20)
        frame_top.pack(fill="x")
        
        # Coluna 1
        tk.Label(frame_top, text="Nome", bg=COR_FUNDO, font=FONTE_PADRAO).grid(row=0, column=0, sticky="e", padx=5, pady=8)
        self.entry_nome = ttk.Entry(frame_top, width=30)
        self.entry_nome.grid(row=0, column=1, sticky="w")
        
        tk.Label(frame_top, text="Marca", bg=COR_FUNDO, font=FONTE_PADRAO).grid(row=1, column=0, sticky="e", padx=5, pady=8)
        self.entry_marca = ttk.Combobox(frame_top, width=27) 
        self.entry_marca.grid(row=1, column=1, sticky="w")
        
        tk.Label(frame_top, text="Fornecedor", bg=COR_FUNDO, font=FONTE_PADRAO).grid(row=2, column=0, sticky="e", padx=5, pady=8)
        self.cb_forn = ttk.Combobox(frame_top, state="readonly", width=27, postcommand=self.atualizar_combo)
        self.cb_forn.grid(row=2, column=1, sticky="w")
        
        # Coluna 2
        tk.Label(frame_top, text="Quantidade", bg=COR_FUNDO, font=FONTE_PADRAO).grid(row=0, column=2, sticky="e", padx=(30, 5), pady=8)
        self.entry_qtd_bloqueada = ttk.Entry(frame_top, width=15)
        self.entry_qtd_bloqueada.insert(0, "0")
        self.entry_qtd_bloqueada.config(state="disabled") 
        self.entry_qtd_bloqueada.grid(row=0, column=3, sticky="w")
        
        tk.Label(frame_top, text="Mínimo", bg=COR_FUNDO, font=FONTE_PADRAO).grid(row=1, column=2, sticky="e", padx=(30, 5), pady=8)
        self.entry_min = tk.Spinbox(frame_top, from_=0, to=999, width=13)
        self.entry_min.grid(row=1, column=3, sticky="w")
        
        tk.Label(frame_top, text="Categoria", bg=COR_FUNDO, font=FONTE_PADRAO).grid(row=2, column=2, sticky="e", padx=(30, 5), pady=8)
        self.entry_cat = ttk.Combobox(frame_top, width=13)
        self.entry_cat.grid(row=2, column=3, sticky="w")
        
        # Coluna 3 (Botões)
        frame_botoes = tk.Frame(frame_top, bg=COR_FUNDO)
        frame_botoes.grid(row=0, column=4, rowspan=3, padx=40)
        
        tk.Button(frame_botoes, text="Salvar", font=("Segoe UI", 14, "bold"), width=10, bg="white", relief="solid", bd=1, command=self.inserir).pack(pady=5)
        tk.Button(frame_botoes, text="Atualizar", font=FONTE_PADRAO, width=14, bg="white", relief="solid", bd=1, command=self.atualizar).pack(pady=2)
        tk.Button(frame_botoes, text="Excluir", font=FONTE_PADRAO, width=14, bg="white", relief="solid", bd=1, command=self.excluir).pack(pady=2)
        tk.Button(frame_botoes, text="Limpar", font=FONTE_PADRAO, width=14, bg="white", relief="solid", bd=1, command=self.limpar).pack(pady=2)
        
        # Frame Inferior 
        frame_bottom = tk.Frame(self, bg=COR_TABELA, bd=2, relief="sunken")
        frame_bottom.pack(expand=True, fill="both")
        
        self.tree = ttk.Treeview(frame_bottom, columns=("ID", "Nome", "Marca", "Categoria", "Atual", "Mínimo", "Forn"), show="headings")
        for col in self.tree["columns"]: self.tree.heading(col, text=col)
        self.tree.column("ID", width=50, anchor="center")
        self.tree.column("Atual", width=60, anchor="center")
        self.tree.column("Mínimo", width=60, anchor="center")
        self.tree.pack(expand=True, fill="both")
        self.tree.bind("<<TreeviewSelect>>", self.selecionar_linha)
        
        self.listar()

    def atualizar_combo(self):
        conn = conectar_bd()
        self.fornecedores_map = {nome: id_f for id_f, nome in conn.execute("SELECT ID_Fornecedor, Nome_Empresa FROM Fornecedores").fetchall()}
        conn.close()
        self.cb_forn['values'] = list(self.fornecedores_map.keys())

    def listar(self):
        self.atualizar_combo()
        for item in self.tree.get_children(): self.tree.delete(item)
        conn = conectar_bd()
        query = '''SELECT p.ID_Peca, p.Nome, p.Marca, p.Categoria, p.Quantidade_Atual, p.Estoque_Minimo, f.Nome_Empresa 
                   FROM Pecas p LEFT JOIN Fornecedores f ON p.ID_Fornecedor = f.ID_Fornecedor'''
        for linha in conn.execute(query).fetchall():
            self.tree.insert("", "end", values=linha)
        conn.close()

    def limpar(self):
        self.id_selecionado = None
        self.entry_nome.delete(0, tk.END); self.entry_marca.delete(0, tk.END)
        self.entry_cat.delete(0, tk.END); self.entry_min.delete(0, tk.END)
        self.entry_min.insert(0, "0"); self.cb_forn.set('')
        self.entry_qtd_bloqueada.config(state="normal")
        self.entry_qtd_bloqueada.delete(0, tk.END); self.entry_qtd_bloqueada.insert(0, "0")
        self.entry_qtd_bloqueada.config(state="disabled")

    def inserir(self):
        forn_nome = self.cb_forn.get()
        if not self.entry_nome.get() or not forn_nome: return
        id_forn = self.fornecedores_map[forn_nome]
        conn = conectar_bd()
        conn.execute("INSERT INTO Pecas (Nome, Marca, Categoria, Estoque_Minimo, ID_Fornecedor, Quantidade_Atual) VALUES (?, ?, ?, ?, ?, 0)",
                     (self.entry_nome.get(), self.entry_marca.get(), self.entry_cat.get(), self.entry_min.get(), id_forn))
        conn.commit(); conn.close()
        self.listar(); self.callback(); self.limpar()

    def selecionar_linha(self, event):
        selecao = self.tree.selection()
        if selecao:
            valores = self.tree.item(selecao[0], "values")
            self.id_selecionado = valores[0]
            self.entry_nome.delete(0, tk.END); self.entry_nome.insert(0, valores[1])
            self.entry_marca.delete(0, tk.END); self.entry_marca.insert(0, valores[2])
            self.entry_cat.delete(0, tk.END); self.entry_cat.insert(0, valores[3])
            self.entry_min.delete(0, tk.END); self.entry_min.insert(0, valores[5])
            self.cb_forn.set(valores[6] if valores[6] != 'None' else '')
            self.entry_qtd_bloqueada.config(state="normal")
            self.entry_qtd_bloqueada.delete(0, tk.END); self.entry_qtd_bloqueada.insert(0, valores[4])
            self.entry_qtd_bloqueada.config(state="disabled")

    def atualizar(self):
        if not self.id_selecionado: return
        id_forn = self.fornecedores_map.get(self.cb_forn.get(), None)
        if not id_forn: return
        conn = conectar_bd()
        conn.execute("UPDATE Pecas SET Nome=?, Marca=?, Categoria=?, Estoque_Minimo=?, ID_Fornecedor=? WHERE ID_Peca=?", 
                     (self.entry_nome.get(), self.entry_marca.get(), self.entry_cat.get(), self.entry_min.get(), id_forn, self.id_selecionado))
        conn.commit(); conn.close()
        self.listar(); self.callback(); self.limpar()

    def excluir(self):
        if not self.id_selecionado: return
        conn = conectar_bd()
        qtd_mov = conn.execute("SELECT COUNT(*) FROM Movimentacoes WHERE ID_Peca = ?", (self.id_selecionado,)).fetchone()[0]
        if qtd_mov > 0:
            conn.close()
            messagebox.showerror("Bloqueio", "Esta peça não pode ser deletada pois já possui movimentações.")
            return
        conn.execute("DELETE FROM Pecas WHERE ID_Peca = ?", (self.id_selecionado,))
        conn.commit(); conn.close()
        self.listar(); self.callback(); self.limpar()

class PaginaMovimentacoes(tk.Frame):
    def __init__(self, parent, callback_sucesso):
        super().__init__(parent, bg=COR_FUNDO)
        self.callback = callback_sucesso
        self.pecas_map = {}
        
        frame_top = tk.Frame(self, bg=COR_FUNDO, padx=20, pady=20)
        frame_top.pack(fill="x")
        
        tk.Label(frame_top, text="Selecione a Peça:", bg=COR_FUNDO, font=FONTE_PADRAO).pack(side="left", padx=5)
        self.cb_pecas = ttk.Combobox(frame_top, state="readonly", width=30, postcommand=self.atualizar_combo)
        self.cb_pecas.pack(side="left", padx=5)
        
        tk.Label(frame_top, text="Fluxo:", bg=COR_FUNDO, font=FONTE_PADRAO).pack(side="left", padx=5)
        self.cb_tipo = ttk.Combobox(frame_top, values=["Entrada", "Saída"], state="readonly", width=10)
        self.cb_tipo.pack(side="left", padx=5)
        self.cb_tipo.set("Entrada")
        
        tk.Label(frame_top, text="Qtd:", bg=COR_FUNDO, font=FONTE_PADRAO).pack(side="left", padx=5)
        self.entry_qtd = ttk.Entry(frame_top, width=10)
        self.entry_qtd.pack(side="left", padx=5)
        
        tk.Button(frame_top, text="Registrar", font=("Segoe UI", 10, "bold"), bg="white", relief="solid", bd=1, command=self.registrar).pack(side="left", padx=15, ipadx=10)
        
        frame_bottom = tk.Frame(self, bg=COR_TABELA, bd=2, relief="sunken")
        frame_bottom.pack(expand=True, fill="both")
        
        self.tree = ttk.Treeview(frame_bottom, columns=("ID", "Tipo", "Qtd", "Data", "Peça"), show="headings")
        for col in self.tree["columns"]: self.tree.heading(col, text=col)
        self.tree.column("ID", width=80, anchor="center")
        self.tree.column("Tipo", width=100, anchor="center")
        self.tree.column("Qtd", width=80, anchor="center")
        self.tree.column("Data", width=120, anchor="center")
        self.tree.pack(expand=True, fill="both")
        self.listar()

    def atualizar_combo(self):
        conn = conectar_bd()
        self.pecas_map = {nome: id_p for id_p, nome in conn.execute("SELECT ID_Peca, Nome FROM Pecas").fetchall()}
        conn.close()
        self.cb_pecas['values'] = list(self.pecas_map.keys())

    def listar(self):
        self.atualizar_combo()
        for item in self.tree.get_children(): self.tree.delete(item)
        conn = conectar_bd()
        query = '''SELECT m.ID_Movimento, m.Tipo_Movimento, m.Quantidade, m.Data, p.Nome 
                   FROM Movimentacoes m JOIN Pecas p ON m.ID_Peca = p.ID_Peca ORDER BY m.ID_Movimento DESC'''
        for linha in conn.execute(query).fetchall():
            self.tree.insert("", "end", values=linha)
        conn.close()

    def registrar(self):
        peca_nome = self.cb_pecas.get()
        tipo = self.cb_tipo.get()
        qtd_str = self.entry_qtd.get()
        
        if not peca_nome or not qtd_str: return
        id_peca = self.pecas_map[peca_nome]
        qtd = int(qtd_str)
        data = datetime.now().strftime("%d/%m/%Y %H:%M")
        
        conn = conectar_bd()
        cursor = conn.cursor()
        atual = cursor.execute("SELECT Quantidade_Atual FROM Pecas WHERE ID_Peca = ?", (id_peca,)).fetchone()[0]
        
        if tipo == "Saída" and atual < qtd:
            messagebox.showerror("Erro", f"Estoque insuficiente! Saldo atual: {atual}")
            conn.close(); return
            
        nova_qtd = (atual + qtd) if tipo == "Entrada" else (atual - qtd)
        cursor.execute("INSERT INTO Movimentacoes (Tipo_Movimento, Quantidade, Data, ID_Peca) VALUES (?, ?, ?, ?)", (tipo, qtd, data, id_peca))
        cursor.execute("UPDATE Pecas SET Quantidade_Atual = ? WHERE ID_Peca = ?", (nova_qtd, id_peca))
        conn.commit(); conn.close()
        
        self.entry_qtd.delete(0, tk.END)
        self.listar(); self.callback()

class PaginaRelatorio(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=COR_FUNDO)
        
        tk.Label(self, text="Painel de Monitoramento", font=("Segoe UI", 16, "bold"), bg=COR_FUNDO).pack(pady=20)
        tk.Label(self, text="Itens Abaixo ou no Nível Crítico:", font=("Segoe UI", 12), bg=COR_FUNDO, fg="red").pack(anchor="w", padx=20, pady=(0,5))
        
        frame_bottom = tk.Frame(self, bg=COR_TABELA, bd=2, relief="sunken")
        frame_bottom.pack(expand=True, fill="both", padx=20, pady=(0, 20))
        
        self.tree_alertas = ttk.Treeview(frame_bottom, columns=("ID", "Nome", "Atual", "Mínimo"), show="headings")
        self.tree_alertas.heading("ID", text="ID")
        self.tree_alertas.heading("Nome", text="Peça")
        self.tree_alertas.heading("Atual", text="Qtd Atual")
        self.tree_alertas.heading("Mínimo", text="Mínimo")
        self.tree_alertas.column("ID", width=50, anchor="center")
        self.tree_alertas.column("Atual", width=100, anchor="center")
        self.tree_alertas.column("Mínimo", width=100, anchor="center")
        self.tree_alertas.pack(expand=True, fill="both")
        
        tk.Button(self, text="Gerar Balanço Estatístico Mensal", font=("Segoe UI", 10, "bold"), bg="white", relief="solid", bd=1, command=self.gerar_balanco).pack(pady=10)
        self.atualizar_alertas()
        
    def atualizar_alertas(self):
        for item in self.tree_alertas.get_children(): self.tree_alertas.delete(item)
        conn = conectar_bd()
        for linha in conn.execute("SELECT ID_Peca, Nome, Quantidade_Atual, Estoque_Minimo FROM Pecas WHERE Quantidade_Atual <= Estoque_Minimo").fetchall(): 
            self.tree_alertas.insert("", "end", values=linha)
        conn.close()

    def gerar_balanco(self):
        conn = conectar_bd()
        entradas = conn.execute("SELECT SUM(Quantidade) FROM Movimentacoes WHERE Tipo_Movimento = 'Entrada'").fetchone()[0] or 0
        saidas = conn.execute("SELECT SUM(Quantidade) FROM Movimentacoes WHERE Tipo_Movimento = 'Saída'").fetchone()[0] or 0
        conn.close()
        messagebox.showinfo("Balanço Mensal", f"Entradas totais: {entradas}\nSaídas totais: {saidas}")

class SistemaControleEstoque(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Controle de Estoque - Beto Motos")
        self.geometry("1024x700")
        self.configure(bg=COR_FUNDO)
        
        self.style = ttk.Style(self)
        self.style.theme_use('clam')
        
        self.tela_login = TelaLogin(self, self.iniciar_sistema)
        self.tela_login.pack(expand=True, fill="both")
        
    def iniciar_sistema(self):
        self.tela_login.pack_forget()
        
        # --- MENU LATERAL (SIDEBAR) ---
        self.sidebar = tk.Frame(self, bg=COR_MENU, width=200)
        self.sidebar.pack(side="left", fill="y")
        
        # --- ÁREA PRINCIPAL ---
        self.area_principal = tk.Frame(self, bg=COR_FUNDO)
        self.area_principal.pack(side="right", expand=True, fill="both")
        
        # Cria as instâncias de todas as páginas
        self.pag_principal = PaginaPrincipal(self.area_principal)
        self.pag_fornecedores = PaginaFornecedores(self.area_principal)
        self.pag_relatorio = PaginaRelatorio(self.area_principal)
        self.pag_pecas = PaginaPecas(self.area_principal, self.pag_relatorio.atualizar_alertas)
        self.pag_movimentacoes = PaginaMovimentacoes(self.area_principal, lambda: [self.pag_relatorio.atualizar_alertas(), self.pag_pecas.listar()])
        
        # --- BOTÕES DO MENU ---
        tk.Button(self.sidebar, text="Menu Principal", font=("Segoe UI", 11, "bold"), bg=COR_MENU, fg="black", bd=0, activebackground="#E68A00", anchor="w", padx=20, command=lambda: self.mostrar_pagina(self.pag_principal)).pack(fill="x", pady=(20, 5), ipady=10)
        tk.Button(self.sidebar, text="Fornecedores", font=("Segoe UI", 11, "bold"), bg=COR_MENU, fg="black", bd=0, activebackground="#E68A00", anchor="w", padx=20, command=lambda: self.mostrar_pagina(self.pag_fornecedores)).pack(fill="x", pady=5, ipady=10)
        tk.Button(self.sidebar, text="Peças", font=("Segoe UI", 11, "bold"), bg=COR_MENU, fg="black", bd=0, activebackground="#E68A00", anchor="w", padx=20, command=lambda: self.mostrar_pagina(self.pag_pecas)).pack(fill="x", pady=5, ipady=10)
        tk.Button(self.sidebar, text="Movimentações", font=("Segoe UI", 11, "bold"), bg=COR_MENU, fg="black", bd=0, activebackground="#E68A00", anchor="w", padx=20, command=lambda: self.mostrar_pagina(self.pag_movimentacoes)).pack(fill="x", pady=5, ipady=10)
        tk.Button(self.sidebar, text="Relatório", font=("Segoe UI", 11, "bold"), bg=COR_MENU, fg="black", bd=0, activebackground="#E68A00", anchor="w", padx=20, command=lambda: self.mostrar_pagina(self.pag_relatorio)).pack(fill="x", pady=5, ipady=10)
        
        # Mostra a tela inicial por padrão
        self.mostrar_pagina(self.pag_principal)

    def mostrar_pagina(self, pagina):
        for pag in (self.pag_principal, self.pag_fornecedores, self.pag_pecas, self.pag_movimentacoes, self.pag_relatorio):
            pag.pack_forget()
        pagina.pack(expand=True, fill="both")