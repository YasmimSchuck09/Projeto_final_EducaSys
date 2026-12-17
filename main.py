import sqlite3
import customtkinter as ctk
from tkinter import messagebox, ttk

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

DB_NAME = "projeto_alunos.db"

# BANCO DE DADOS =============================================
class BancoDeDados:

    def __init__(self, db_name=DB_NAME):
        self.conn = sqlite3.connect(db_name)
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.create_tables()
        self.seed_data()

    def create_tables(self): # criação das tabelas do banco
        cursor = self.conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS curso (
                id_curso INTEGER PRIMARY KEY AUTOINCREMENT,
                nome_curso TEXT NOT NULL,
                descricao TEXT
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS turmas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome_turma TEXT NOT NULL,
                turno TEXT NOT NULL,
                id_curso INTEGER,
                FOREIGN KEY (id_curso) REFERENCES curso(id_curso)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS alunos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                CPF CHAR(11),
                data_nascimento TEXT,
                email TEXT NOT NULL UNIQUE,
                telefone TEXT NOT NULL,
                endereco TEXT,
                id_turma INTEGER,
                FOREIGN KEY (id_turma) REFERENCES turmas(id)
            )
        """)

        self.conn.commit()

    def seed_data(self): # inserts do banco
        cursos = [
            ("Informática", "Curso de conhecimentos básicos e avançados em informática."),
            ("Administração", "Curso voltado para gestão e organização empresarial."),
            ("Desenvolvimento de Sistemas", "Curso de programação e criação de sistemas."),
            ("Redes de Computadores", "Curso sobre infraestrutura e redes de computadores."),
            ("Design Gráfico", "Curso de criação e comunicação visual."),
            ("Recursos Humanos", "Curso de gestão de pessoas e processos.")
        ]

        turmas = [
            ("1º Informática", "Manhã", 1),
            ("2º Administração", "Tarde", 2),
            ("1º Desenvolvimento de Sistemas", "Noite", 3),
            ("2º Redes de Computadores", "Manhã", 4),
            ("1º Design Gráfico", "Tarde", 5),
            ("2º Recursos Humanos", "Noite", 6)
        ]

        alunos = [
            ("Ana Silva", "12345678901", "15/03/2007", "ana@gmail.com", "51999991111", "Rua das Flores, 100", 1),
            ("Pedro Souza", "23456789012", "20/07/2006", "pedro@gmail.com", "51999992222", "Rua Central, 200", 2),
            ("Maria Oliveira", "34567890123", "10/11/2007", "maria@gmail.com", "51999993333", "Rua Brasil, 300", 3),
            ("Lucas Santos", "45678901234", "05/01/2006", "lucas@gmail.com", "51999994444", "Rua Alegre, 400", 4),
            ("Julia Costa", "56789012345", "22/09/2007", "julia@gmail.com", "51999995555", "Rua Verde, 500", 5),
            ("Gabriel Lima", "67890123456", "18/12/2006", "gabriel@gmail.com", "51999996666", "Rua Azul, 600", 6)
        ]
        cursor = self.conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM curso") # conta a quantidade de cursos para o dashboard
        if cursor.fetchone()[0] == 0:
            cursor.executemany(
                "INSERT INTO curso (nome_curso, descricao) VALUES (?, ?)",
                cursos
            )

        cursor.execute("SELECT COUNT(*) FROM turmas") # conta a quantidade turmas para o dashboard
        if cursor.fetchone()[0] == 0:
            cursor.executemany(
                "INSERT INTO turmas (nome_turma, turno, id_curso) VALUES (?, ?, ?)",
                turmas
            )

        cursor.execute("SELECT COUNT(*) FROM alunos") # conta a quantidade de alunos para o dashboard
        if cursor.fetchone()[0] == 0:
            cursor.executemany(
                """INSERT INTO alunos
                (nome, CPF, data_nascimento, email, telefone, endereco, id_turma)
                VALUES (?, ?, ?, ?, ?, ?, ?)""",
                alunos
            )

        self.conn.commit()

# ALUNOS ========================================
    def listar_alunos(self):
        return self.conn.execute(
            """SELECT id, nome, CPF, data_nascimento, email,
            telefone, endereco, id_turma FROM alunos ORDER BY id"""
        ).fetchall()

    def buscar_alunos(self, aluno_id):
        return self.conn.execute(
            """SELECT id, nome, CPF, data_nascimento, email,
            telefone, endereco, id_turma FROM alunos WHERE id = ?""",
            (aluno_id,)
        ).fetchone()

    def inserir_alunos(self, nome, CPF, data_nascimento, email, telefone, endereco, id_turma):
        self.conn.execute(
            """INSERT INTO alunos
            (nome, CPF, data_nascimento, email, telefone, endereco, id_turma)
            VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (nome, CPF, data_nascimento, email, telefone, endereco, id_turma)
        )
        self.conn.commit()

    def atualizar_alunos(self, aluno_id, nome, CPF, data_nascimento, email, telefone, endereco, id_turma):
        self.conn.execute(
            """UPDATE alunos SET nome = ?, CPF = ?, data_nascimento = ?,
            email = ?, telefone = ?, endereco = ?, id_turma = ? WHERE id = ?""",
            (nome, CPF, data_nascimento, email, telefone, endereco, id_turma, aluno_id)
        )
        self.conn.commit()

    def deletar_alunos(self, aluno_id):
        self.conn.execute("DELETE FROM alunos WHERE id = ?", (aluno_id,))
        self.conn.commit()

# TURMAS =============================
    def listar_turmas(self):
        return self.conn.execute(
            "SELECT id, nome_turma, turno, id_curso FROM turmas ORDER BY id"
        ).fetchall()

    def buscar_turmas(self, turma_id):
        return self.conn.execute(
            "SELECT id, nome_turma, turno, id_curso FROM turmas WHERE id = ?",
            (turma_id,)
        ).fetchone()

    def inserir_turmas(self, nome_turma, turno, id_curso):
        self.conn.execute(
            "INSERT INTO turmas (nome_turma, turno, id_curso) VALUES (?, ?, ?)",
            (nome_turma, turno, id_curso)
        )
        self.conn.commit()

    def atualizar_turmas(self, turma_id, nome_turma, turno, id_curso):
        self.conn.execute(
            "UPDATE turmas SET nome_turma = ?, turno = ?, id_curso = ? WHERE id = ?",
            (nome_turma, turno, id_curso, turma_id)
        )
        self.conn.commit()

    def deletar_turmas(self, turma_id):
        self.conn.execute("DELETE FROM turmas WHERE id = ?", (turma_id,))
        self.conn.commit()

 # CURSOS ================================
    def listar_curso(self):
        return self.conn.execute(
            "SELECT id_curso, nome_curso, descricao FROM curso ORDER BY id_curso"
        ).fetchall()

    def buscar_curso(self, curso_id):
        return self.conn.execute(
            "SELECT id_curso, nome_curso, descricao FROM curso WHERE id_curso = ?",
            (curso_id,)
        ).fetchone()

    def inserir_curso(self, nome_curso, descricao):
        self.conn.execute(
            "INSERT INTO curso (nome_curso, descricao) VALUES (?, ?)",
            (nome_curso, descricao)
        )
        self.conn.commit()

    def atualizar_curso(self, curso_id, nome_curso, descricao):
        self.conn.execute(
            "UPDATE curso SET nome_curso = ?, descricao = ? WHERE id_curso = ?",
            (nome_curso, descricao, curso_id)
        )
        self.conn.commit()

    def deletar_curso(self, curso_id):
        self.conn.execute("DELETE FROM curso WHERE id_curso = ?", (curso_id,))
        self.conn.commit()

# INTERFACE DO SISTEMA =======================================
class Projeto_final(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("EducaSys - Sistema de Gerenciamento de Alunos")
        self.geometry("1000x650")
        self.minsize(900, 550)

        estilo = ttk.Style() # cria um objeto para configurar a aparencia dos componentes do Tkinter
        estilo.theme_use("clam") # escolhe um tema visual chamado clam
        estilo.configure(
            "Treeview",
            background="#FFFFFF", # cor do fundo da tabela
            foreground="#163A5F", #V cor do texto
            fieldbackground="#FFFFFF", # cor do fundoda area onde aparecem os dados
            rowheight=28, # altura de cada linha
            font=("Arial", 10)
        )
        estilo.configure(
            "Treeview.Heading",
            background="#163A5F",
            foreground="#FFFFFF",
            font=("Arial", 10, "bold"),
            padding=7
        )
        estilo.map(
            "Treeview",
            background=[("selected", "#DCE8F2")],
            foreground=[("selected", "#163A5F")]
        )
        estilo.map("Treeview.Heading", background=[("active", "#2471A3")])

        self.db = BancoDeDados()

        self.selected_aluno_id = None
        self.selected_turma_id = None
        self.selected_curso_id = None

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.criar_sidebar()
        self.criar_area_trabalho()
        self.mostrar_inicio()

        self.protocol("WM_DELETE_WINDOW", self.fechar_conexao)

    # SIDEBAR =================================================
    def criar_sidebar(self):
        sidebar = ctk.CTkFrame(
            self,
            width=270,
            corner_radius=0,
            fg_color="#163A5F"
        )
        sidebar.grid(row=0, column=0, sticky="nsw")
        sidebar.grid_propagate(False)

        ctk.CTkLabel(
            sidebar,
            text="📚",
            font=ctk.CTkFont(size=68),
            text_color="#FFFFFF"
        ).pack(pady=(30, 0))

        ctk.CTkLabel(
            sidebar,
            text="EducaSys",
            font=ctk.CTkFont(size=29, weight="bold"),
            text_color="#FFFFFF"
        ).pack(pady=(20, 5))

        ctk.CTkLabel(
            sidebar,
            text="Sistema gerenciador de cadastros\nde estudantes.",
            font=ctk.CTkFont(size=13),
            text_color="#FFFFFF",
            justify="center"
        ).pack(pady=(5, 35), padx=20)


        botoes = [
            ("Dashboard", self.mostrar_inicio),
            ("Cadastro de Alunos", self.tela_cadastro_alunos),
            ("Cursos", self.tela_cursos),
            ("Turmas", self.tela_turmas)
        ]

        for texto, comando in botoes:
            ctk.CTkButton(
                sidebar,
                text=texto,
                height=46,
                anchor="w",
                corner_radius=9,
                font=ctk.CTkFont(size=14),
                fg_color="#2471A3",
                hover_color="#398BC5",
                text_color="#FFFFFF",
                command=comando
            ).pack(fill="x", padx=22, pady=6)

        ctk.CTkButton(
            sidebar,
            text="Sair",
            height=44,
            corner_radius=9,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#C94A4A",
            hover_color="#A93636",
            text_color="#FFFFFF",
            command=self.fechar_conexao
        ).pack(side="bottom", fill="x", padx=22, pady=25)

    # ÁREA DE TRABALHO ========================================
    def criar_area_trabalho(self):
        self.area = ctk.CTkFrame(
            self,
            corner_radius=0,
            fg_color="#EAF2F8"
        )
        self.area.grid(row=0, column=1, sticky="nsew")
        self.area.grid_columnconfigure(0, weight=1)
        self.area.grid_rowconfigure(2, weight=1)

    def limpar_area(self):
        for widget in self.area.winfo_children():
            widget.destroy()

    def titulo_pagina(self, titulo, descricao=""):
        cabecalho = ctk.CTkFrame(self.area, fg_color="transparent")
        cabecalho.grid(row=0, column=0, sticky="ew", padx=25, pady=(18, 8))

        ctk.CTkLabel(
            cabecalho,
            text=titulo,
            font=ctk.CTkFont(size=26, weight="bold"),
            text_color="#163A5F"
        ).pack(anchor="w")

        if descricao:
            ctk.CTkLabel(
                cabecalho,
                text=descricao,
                font=ctk.CTkFont(size=14),
                text_color="#52677D"
            ).pack(anchor="w", pady=(3, 0))

# DASHBOARD ===============================================
    def mostrar_inicio(self):
        self.limpar_area()


        # CARTÃO DE BOAS-VINDAS
        boas_vindas = ctk.CTkFrame(
            self.area,
            fg_color="#163A5F",
            corner_radius=15
        )
        boas_vindas.grid(row=0, column=0, sticky="ew", padx=30, pady=(25, 12))

        ctk.CTkLabel(
            boas_vindas,
            text="Bem-vindo(a) ao EducaSys!",
            font=ctk.CTkFont(size=25, weight="bold"),
            text_color="#FFFFFF"
        ).pack(anchor="w", padx=25, pady=(18, 4))

        ctk.CTkLabel(
            boas_vindas,
            text="Sistema de gerenciamento de alunos, turmas e cursos.",
            font=ctk.CTkFont(size=14),
            text_color="#EAF2F8"
        ).pack(anchor="w", padx=25, pady=(0, 18))

        # CARTÕES COM AS QUANTIDADES CADASTRADAS
        conteudo = ctk.CTkFrame(self.area, fg_color="transparent")
        conteudo.grid(row=1, column=0, sticky="ew", padx=25, pady=8)
        conteudo.grid_columnconfigure((0, 1, 2), weight=1)


        totais = [
            ("Alunos cadastrados", len(self.db.listar_alunos()), "👥"),
            ("Turmas cadastradas", len(self.db.listar_turmas()), "📚"),
            ("Cursos cadastrados", len(self.db.listar_curso()), "🎓")
        ]

        for coluna, (rotulo, valor, icone) in enumerate(totais):
            card = ctk.CTkFrame(
                conteudo,
                height=145,
                fg_color="#FFFFFF",
                corner_radius=15,
                border_width=1,
                border_color="#DCE8F2"
            )
            card.grid(row=0, column=coluna, padx=10, pady=8, sticky="nsew")
            card.grid_propagate(False)

            ctk.CTkLabel(
                card,
                text=icone,
                font=ctk.CTkFont(size=30),
                text_color="#2471A3"
            ).pack(pady=(17, 3))

            ctk.CTkLabel(
                card,
                text=rotulo,
                font=ctk.CTkFont(size=14),
                text_color="#52677D"
            ).pack(pady=2)

            ctk.CTkLabel(
                card,
                text=str(valor),
                font=ctk.CTkFont(size=30, weight="bold"),
                text_color="#163A5F"
            ).pack()

# TELA COM FORMULÁRIO E LISTA =============================
    def criar_tela_gerenciamento(
        self, titulo, descricao, campos, dados, colunas,
        salvar_callback, limpar_callback, botoes, valores=None, opcoes=None
    ):
        self.limpar_area()
        self.titulo_pagina(titulo, descricao)

        valores = valores or {}
        opcoes = opcoes or {}

        # FORMULÁRIO
        formulario = ctk.CTkFrame(
            self.area,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#DCE8F2"
        )
        formulario.grid(row=1, column=0, sticky="ew", padx=25, pady=8)
        formulario.grid_columnconfigure((1, 3), weight=1)

        entradas = {}

        for indice, (chave, rotulo, placeholder) in enumerate(campos):
            linha = indice // 2
            coluna = (indice % 2) * 2

            ctk.CTkLabel(
                formulario,
                text=rotulo,
                font=ctk.CTkFont(size=12),
                text_color="#163A5F"
            ).grid(row=linha, column=coluna, sticky="w", padx=(15, 5), pady=7)

            if chave in opcoes:
                lista = opcoes[chave]

                entrada = ctk.CTkComboBox(
                    formulario,
                    values=lista,
                    height=32,
                    width=230,
                    fg_color="#FFFFFF",
                    text_color="#163A5F",
                    border_color="#C7D8E8",
                    button_color="#2471A3",
                    button_hover_color="#163A5F"
                )

                entrada.set(valores.get(chave, placeholder))

            else:
                entrada = ctk.CTkEntry(
                    formulario,
                    placeholder_text=placeholder,
                    height=32,
                    width=230,
                    fg_color="#FFFFFF",
                    text_color="#163A5F",
                    border_color="#C7D8E8"
                )

                if chave in valores:
                    entrada.insert(0, str(valores[chave]))

            entrada.grid(
                row=linha,
                column=coluna + 1,
                sticky="ew",
                padx=(5, 15),
                pady=7
            )

            entradas[chave] = entrada

        linha_botoes = (len(campos) + 1) // 2

        ctk.CTkButton(
            formulario,
            text="Salvar",
            width=110,
            height=34,
            fg_color="#2471A3",
            hover_color="#163A5F",
            command=lambda: salvar_callback(entradas)
        ).grid(row=linha_botoes, column=1, padx=5, pady=10, sticky="w")

        ctk.CTkButton(
            formulario,
            text="Limpar",
            width=110,
            height=34,
            fg_color="#71869A",
            hover_color="#52677D",
            command=limpar_callback
        ).grid(row=linha_botoes, column=2, padx=5, pady=10, sticky="w")

        # LISTA
        lista_frame = ctk.CTkFrame(
            self.area,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#DCE8F2"
        )
        lista_frame.grid(row=2, column=0, sticky="nsew", padx=25, pady=(8, 18))
        lista_frame.grid_columnconfigure(0, weight=1)
        lista_frame.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(
            lista_frame,
            text=titulo + " cadastrados",
            font=ctk.CTkFont(size=17, weight="bold"),
            text_color="#163A5F"
        ).grid(row=0, column=0, sticky="w", padx=12, pady=8)

        tabela = ttk.Treeview(
            lista_frame,
            columns=colunas,
            show="headings",
            height=7
        )

        for coluna in colunas:
            tabela.heading(coluna, text=coluna)
            tabela.column(coluna, width=125, anchor="center")

        tabela.grid(row=1, column=0, sticky="nsew", padx=10, pady=5)

        scroll_y = ttk.Scrollbar(
            lista_frame,
            orient="vertical",
            command=tabela.yview
        )
        scroll_y.grid(row=1, column=1, sticky="ns", pady=5)

        scroll_x = ttk.Scrollbar(
            lista_frame,
            orient="horizontal",
            command=tabela.xview
        )
        scroll_x.grid(row=2, column=0, sticky="ew", padx=10)

        tabela.configure(
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set
        )

        for registro in dados:
            tabela.insert("", "end", iid=str(registro[0]), values=registro)

        area_acoes = ctk.CTkFrame(lista_frame, fg_color="transparent")
        area_acoes.grid(row=3, column=0, pady=8)

        for texto, cor, hover, comando in botoes:
            ctk.CTkButton(
                area_acoes,
                text=texto,
                width=125,
                height=32,
                fg_color=cor,
                hover_color=hover,
                command=lambda funcao=comando: funcao(tabela)
            ).pack(side="left", padx=5)

        self.entradas = entradas
        self.tabela = tabela

    def id_selecionado(self, tabela, mensagem):
        selecionado = tabela.selection()


        if not selecionado:
            messagebox.showwarning("Atenção", mensagem)
            return None

        return int(selecionado[0])

# ALUNOS ==================================================
    def campos_alunos(self):
        return [
            ("nome", "Nome", "Digite o nome"),
            ("CPF", "CPF", "Digite o CPF"),
            ("data_nascimento", "Data de nascimento", "Digite a data"),
            ("email", "E-mail", "Digite o e-mail"),
            ("telefone", "Telefone", "Digite o telefone"),
            ("endereco", "Endereço", "Digite o endereço"),
            ("id_turma", "Turma", "Selecione a turma")
        ]

    def opcoes_turmas(self):
        turmas = self.db.listar_turmas()
        return [f"{turma[0]} - {turma[1]}" for turma in turmas]

    def tela_cadastro_alunos(self):
        self.selected_aluno_id = None
        self.mostrar_tela_alunos()

    def tela_listar_alunos(self):
        self.tela_cadastro_alunos()

    def mostrar_tela_alunos(self, valores=None):
        botoes = [
            ("Editar", "#2471A3", "#163A5F", self.editar_aluno_selecionado),
            ("Excluir", "#C94A4A", "#A93636", self.excluir_aluno_selecionado)
        ]

        self.criar_tela_gerenciamento(
            "Alunos",
            "Cadastre e gerencie os alunos.",
            self.campos_alunos(),
            self.db.listar_alunos(),
            ("ID", "Nome", "CPF", "Data de nascimento", "E-mail", "Telefone", "Endereço", "ID da turma"),
            self.salvar_alunos,
            self.tela_cadastro_alunos,
            botoes,
            valores,
            {"id_turma": self.opcoes_turmas()}
        )

    def salvar_alunos(self, entradas):
        nome = entradas["nome"].get().strip()
        CPF = entradas["CPF"].get().strip()
        data_nascimento = entradas["data_nascimento"].get().strip()
        email = entradas["email"].get().strip()
        telefone = entradas["telefone"].get().strip()
        endereco = entradas["endereco"].get().strip()
        turma = entradas["id_turma"].get().strip()

        if not nome or not email or not telefone:
            messagebox.showwarning(
                "Validação",
                "Nome, e-mail e telefone são obrigatórios."
            )
            return

        try:
            id_turma = int(turma.split(" - ")[0]) if " - " in turma else None

            if self.selected_aluno_id:
                self.db.atualizar_alunos(
                    self.selected_aluno_id, nome, CPF, data_nascimento,
                    email, telefone, endereco, id_turma
                )
                messagebox.showinfo("Sucesso", "Aluno atualizado!")
            else:
                self.db.inserir_alunos(
                    nome, CPF, data_nascimento, email,
                    telefone, endereco, id_turma
                )
                messagebox.showinfo("Sucesso", "Aluno cadastrado!")

            self.selected_aluno_id = None
            self.mostrar_tela_alunos()

        except sqlite3.IntegrityError:
            messagebox.showerror(
                "Erro",
                "Este e-mail já está cadastrado ou a turma não existe."
            )

    def editar_aluno_selecionado(self, tabela):
        aluno_id = self.id_selecionado(tabela, "Selecione um aluno.")

        if aluno_id is None:
            return

        aluno = self.db.buscar_alunos(aluno_id)

        if aluno:
            self.selected_aluno_id = aluno_id

            turma_atual = "Selecione a turma"
            for opcao in self.opcoes_turmas():
                if opcao.startswith(f"{aluno[7]} - "):
                    turma_atual = opcao

            valores = {
                "nome": aluno[1],
                "CPF": aluno[2] or "",
                "data_nascimento": aluno[3] or "",
                "email": aluno[4],
                "telefone": aluno[5],
                "endereco": aluno[6] or "",
                "id_turma": turma_atual
            }

            self.mostrar_tela_alunos(valores)

    def excluir_aluno_selecionado(self, tabela):
        aluno_id = self.id_selecionado(tabela, "Selecione um aluno.")

        if aluno_id is not None:
            if messagebox.askyesno("Confirmar", "Deseja realmente excluir este aluno?"):
                self.db.deletar_alunos(aluno_id)
                messagebox.showinfo("Sucesso", "Aluno excluído!")
                self.tela_cadastro_alunos()

 # TURMAS ==================================================
    def campos_turmas(self):
        return [
            ("nome_turma", "Nome da turma", "Digite o nome da turma"),
            ("turno", "Turno", "Selecione o turno"),
            ("id_curso", "Curso", "Selecione o curso")
        ]


    def opcoes_cursos(self):
        cursos = self.db.listar_curso()
        return [f"{curso[0]} - {curso[1]}" for curso in cursos]


    def tela_turmas(self):
        self.selected_turma_id = None
        self.mostrar_tela_turmas()


    def mostrar_tela_turmas(self, valores=None):
        botoes = [
            ("Editar", "#2471A3", "#163A5F", self.editar_turma_selecionada),
            ("Excluir", "#C94A4A", "#A93636", self.excluir_turma_selecionada)
        ]


        self.criar_tela_gerenciamento(
            "Turmas",
            "Cadastre e gerencie as turmas.",
            self.campos_turmas(),
            self.db.listar_turmas(),
            ("ID", "Nome da turma", "Turno", "ID do curso"),
            self.salvar_turmas,
            self.tela_turmas,
            botoes,
            valores,
            {
                "turno": ["Manhã", "Tarde", "Noite"],
                "id_curso": self.opcoes_cursos()
            }
        )


    def salvar_turmas(self, entradas):
        nome_turma = entradas["nome_turma"].get().strip()
        turno = entradas["turno"].get().strip()
        curso = entradas["id_curso"].get().strip()


        if not nome_turma or turno not in ["Manhã", "Tarde", "Noite"]:
            messagebox.showwarning(
                "Validação",
                "Informe o nome da turma e selecione um turno."
            )
            return


        try:
            id_curso = int(curso.split(" - ")[0]) if " - " in curso else None


            if self.selected_turma_id:
                self.db.atualizar_turmas(
                    self.selected_turma_id, nome_turma, turno, id_curso
                )
                messagebox.showinfo("Sucesso", "Turma atualizada!")
            else:
                self.db.inserir_turmas(nome_turma, turno, id_curso)
                messagebox.showinfo("Sucesso", "Turma cadastrada!")


            self.selected_turma_id = None
            self.mostrar_tela_turmas()


        except sqlite3.IntegrityError:
            messagebox.showerror("Erro", "O curso informado não existe.")


    def editar_turma_selecionada(self, tabela):
        turma_id = self.id_selecionado(tabela, "Selecione uma turma.")


        if turma_id is None:
            return


        turma = self.db.buscar_turmas(turma_id)


        if turma:
            self.selected_turma_id = turma_id


            curso_atual = "Selecione o curso"
            for opcao in self.opcoes_cursos():
                if opcao.startswith(f"{turma[3]} - "):
                    curso_atual = opcao


            valores = {
                "nome_turma": turma[1],
                "turno": turma[2],
                "id_curso": curso_atual
            }


            self.mostrar_tela_turmas(valores)


    def excluir_turma_selecionada(self, tabela):
        turma_id = self.id_selecionado(tabela, "Selecione uma turma.")


        if turma_id is not None:
            if messagebox.askyesno("Confirmar", "Deseja realmente excluir esta turma?"):
                try:
                    self.db.deletar_turmas(turma_id)
                    messagebox.showinfo("Sucesso", "Turma excluída!")
                    self.tela_turmas()
                except sqlite3.IntegrityError:
                    messagebox.showerror(
                        "Erro",
                        "Não é possível excluir uma turma que possui alunos vinculados."
                    )

    # CURSOS ==================================================
    def campos_curso(self):
        return [
            ("nome_curso", "Nome do curso", "Digite o nome do curso"),
            ("descricao", "Descrição", "Digite a descrição do curso")
        ]

    def tela_cursos(self):
        self.selected_curso_id = None
        self.mostrar_tela_cursos()

    def mostrar_tela_cursos(self, valores=None):
        botoes = [
            ("Editar", "#2471A3", "#163A5F", self.editar_curso_selecionado),
            ("Excluir", "#C94A4A", "#A93636", self.excluir_curso_selecionado)
        ]

        self.criar_tela_gerenciamento(
            "Cursos",
            "Cadastre e gerencie os cursos.",
            self.campos_curso(),
            self.db.listar_curso(),
            ("ID", "Nome do curso", "Descrição"),
            self.salvar_curso,
            self.tela_cursos,
            botoes,
            valores
        )

    def salvar_curso(self, entradas):
        nome_curso = entradas["nome_curso"].get().strip()
        descricao = entradas["descricao"].get().strip()

        if not nome_curso:
            messagebox.showwarning(
                "Validação",
                "O nome do curso é obrigatório."
            )
            return

        try:
            if self.selected_curso_id:
                self.db.atualizar_curso(
                    self.selected_curso_id, nome_curso, descricao
                )
                messagebox.showinfo("Sucesso", "Curso atualizado!")
            else:
                self.db.inserir_curso(nome_curso, descricao)
                messagebox.showinfo("Sucesso", "Curso cadastrado!")

            self.selected_curso_id = None
            self.mostrar_tela_cursos()

        except sqlite3.IntegrityError:
            messagebox.showerror("Erro", "Não foi possível salvar o curso.")

    def editar_curso_selecionado(self, tabela):
        curso_id = self.id_selecionado(tabela, "Selecione um curso.")

        if curso_id is None:
            return

        curso = self.db.buscar_curso(curso_id)
        if curso:
            self.selected_curso_id = curso_id


            valores = {
                "nome_curso": curso[1],
                "descricao": curso[2] or ""
            }

            self.mostrar_tela_cursos(valores)

    def excluir_curso_selecionado(self, tabela):
        curso_id = self.id_selecionado(tabela, "Selecione um curso.")

        if curso_id is not None:
            if messagebox.askyesno("Confirmar", "Deseja realmente excluir este curso?"):
                try:
                    self.db.deletar_curso(curso_id)
                    messagebox.showinfo("Sucesso", "Curso excluído!")
                    self.tela_cursos()
                except sqlite3.IntegrityError:
                    messagebox.showerror(
                        "Erro",
                        "Não é possível excluir um curso que possui turmas vinculadas."
                    )
    # FECHAR SISTEMA ==========================================
    def fechar_conexao(self):
        self.db.conn.close()
        self.destroy()

# INICIAR SISTEMA ============================================
if __name__ == "__main__":
    app = Projeto_final()
    app.mainloop()
