
import tkinter as tk
from tkinter import messagebox

from models.produto import Produto
from repositories.produto_repository import ProdutoRepository


# ==========================================
# STOCKMANAGER - CONTROLE DE ESTOQUE
# ==========================================

BLACK = "#171717"
DARK = "#101010"
PANEL = "#202020"
GRAY = "#303030"
GREEN = "#22C55E"
GREEN_HOVER = "#16A34A"
WHITE = "#FFFFFF"
TEXT = "#E5E5E5"
MUTED = "#A3A3A3"


class JanelaEstoque:

    def __init__(self, root):
        self.root = root

        self.root.title("StockManager | Controle de Estoque")
        self.root.geometry("1100x720")
        self.root.minsize(950, 650)
        self.root.configure(bg=BLACK)

        self.entries = {}
        self.produto_repository = ProdutoRepository()

        self._build_layout()

    # ==========================================
    # ESTRUTURA PRINCIPAL
    # ==========================================

    def _build_layout(self):

        sidebar = tk.Frame(
            self.root,
            bg=DARK,
            width=250
        )

        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar,
            text="SM",
            bg=DARK,
            fg=GREEN,
            font=("Segoe UI", 42, "bold")
        ).pack(pady=(45, 0))

        tk.Label(
            sidebar,
            text="STOCKMANAGER",
            bg=DARK,
            fg=WHITE,
            font=("Segoe UI", 15, "bold")
        ).pack(pady=(0, 5))

        tk.Label(
            sidebar,
            text="GESTÃO DE ESTOQUE",
            bg=DARK,
            fg=MUTED,
            font=("Segoe UI", 9, "bold")
        ).pack()

        menu = tk.Frame(sidebar, bg=DARK)
        menu.pack(fill="x", padx=20, pady=(55, 0))

        self._menu_item(menu, "▣  Visão geral")
        self._menu_item(menu, "▤  Produtos")
        self._menu_item(menu, "↓  Entradas")
        self._menu_item(menu, "↑  Saídas")
        self._menu_item(menu, "▥  Relatórios")

        tk.Label(
            sidebar,
            text="STOCKMANAGER v1.0",
            bg=DARK,
            fg="#666666",
            font=("Segoe UI", 8)
        ).pack(side="bottom", pady=25)

        main = tk.Frame(self.root, bg=BLACK)
        main.pack(side="right", fill="both", expand=True)

        header = tk.Frame(main, bg=BLACK)
        header.pack(fill="x", padx=40, pady=(30, 10))

        tk.Label(
            header,
            text="Controle de Estoque",
            bg=BLACK,
            fg=WHITE,
            font=("Segoe UI", 25, "bold")
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Gerencie os produtos e movimentações do seu mercado.",
            bg=BLACK,
            fg=MUTED,
            font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(5, 0))

        # Indicadores
        stats = tk.Frame(main, bg=BLACK)
        stats.pack(fill="x", padx=35, pady=20)

        self._stat_card(stats, "PRODUTOS", "0")
        self._stat_card(stats, "ENTRADAS", "0")
        self._stat_card(stats, "SAÍDAS", "0")
        self._stat_card(stats, "ESTOQUE BAIXO", "0")

        # Formulário
        form_container = tk.Frame(main, bg=PANEL)

        form_container.pack(
            fill="x",
            padx=40,
            pady=(10, 15)
        )

        tk.Label(
            form_container,
            text="CADASTRO DE PRODUTO",
            bg=PANEL,
            fg=GREEN,
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", padx=20, pady=(18, 10))

        form = tk.Frame(form_container, bg=PANEL)
        form.pack(fill="x", padx=20, pady=(0, 20))

        form.grid_columnconfigure(1, weight=1)
        form.grid_columnconfigure(3, weight=1)

        fields = [
            ("Nome do produto", "nome", 0, 0),
            ("Código / SKU", "codigo", 0, 2),
            ("Categoria", "categoria", 1, 0),
            ("Quantidade", "quantidade", 1, 2),
            ("Preço de custo", "preco_custo", 2, 0),
            ("Preço de venda", "preco_venda", 2, 2),
            ("Estoque mínimo", "estoque_minimo", 3, 0),
            ("Validade", "validade", 3, 2),
        ]

        for label, key, row, column in fields:

            tk.Label(
                form,
                text=label,
                bg=PANEL,
                fg=TEXT,
                font=("Segoe UI", 9)
            ).grid(
                row=row,
                column=column,
                sticky="w",
                padx=(0, 10),
                pady=8
            )

            entry = tk.Entry(
                form,
                bg=GRAY,
                fg=WHITE,
                insertbackground=GREEN,
                relief="flat",
                font=("Segoe UI", 10)
            )

            entry.grid(
                row=row,
                column=column + 1,
                sticky="ew",
                padx=(0, 18),
                ipady=8,
                pady=5
            )

            self.entries[key] = entry

        # Botões
        actions = tk.Frame(form_container, bg=PANEL)
        actions.pack(fill="x", padx=20, pady=(0, 18))

        self._button(
            actions,
            "Cadastrar produto",
            self.add_placeholder
        )

        self._button(
            actions,
            "Consultar",
            self.search_placeholder
        )

        self._button(
            actions,
            "Excluir",
            self.delete_placeholder
        )

        # Resultados
        results_frame = tk.Frame(main, bg=BLACK)

        results_frame.pack(
            fill="both",
            expand=True,
            padx=40,
            pady=(5, 25)
        )

        tk.Label(
            results_frame,
            text="RESULTADOS / MOVIMENTAÇÕES",
            bg=BLACK,
            fg=GREEN,
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", pady=(5, 10))

        self.output = tk.Text(
            results_frame,
            bg=PANEL,
            fg=TEXT,
            insertbackground=GREEN,
            relief="flat",
            font=("Consolas", 10),
            wrap="word",
            padx=15,
            pady=15
        )

        self.output.pack(fill="both", expand=True)

        self._show_message(
            "Bem-vindo ao StockManager!\n\n"
            "Sistema de controle de estoque para mercados.\n\n"
            "Cadastre seus produtos utilizando o formulário."
        )

    # ==========================================
    # COMPONENTES VISUAIS
    # ==========================================

    def _menu_item(self, parent, text):

        tk.Label(
            parent,
            text=text,
            bg=DARK,
            fg=TEXT,
            font=("Segoe UI", 10),
            anchor="w",
            padx=12,
            pady=13
        ).pack(fill="x", pady=3)

    def _stat_card(self, parent, title, value):

        card = tk.Frame(
            parent,
            bg=PANEL,
            padx=15,
            pady=15
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=5
        )

        tk.Label(
            card,
            text=title,
            bg=PANEL,
            fg=MUTED,
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w")

        tk.Label(
            card,
            text=value,
            bg=PANEL,
            fg=GREEN,
            font=("Segoe UI", 23, "bold")
        ).pack(anchor="w", pady=(5, 0))

    def _button(self, parent, text, command):

        tk.Button(
            parent,
            text=text,
            command=command,
            bg=GREEN,
            fg=BLACK,
            activebackground=GREEN_HOVER,
            activeforeground=WHITE,
            relief="flat",
            bd=0,
            font=("Segoe UI", 9, "bold"),
            cursor="hand2",
            padx=18,
            pady=10
        ).pack(side="left", padx=(0, 10))

    # ==========================================
    # DADOS E MENSAGENS
    # ==========================================

    def _values(self):

        return {
            key: entry.get().strip()
            for key, entry in self.entries.items()
        }

    def _show_message(self, message):

        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.insert("1.0", message)
        self.output.configure(state="disabled")

    def _limpar_formulario(self):

        for entry in self.entries.values():
            entry.delete(0, tk.END)

    # ==========================================
    # CREATE - CADASTRAR PRODUTO
    # ==========================================

    def add_placeholder(self):

        values = self._values()

        obrigatorios = [
            "nome",
            "codigo",
            "categoria",
            "quantidade",
            "preco_custo",
            "preco_venda",
            "estoque_minimo"
        ]

        if any(not values[campo] for campo in obrigatorios):
            messagebox.showwarning(
                "Campos obrigatórios",
                "Preencha todos os campos obrigatórios."
            )
            return

        try:

            produto = Produto(
                nome=values["nome"],
                codigo=values["codigo"],
                categoria=values["categoria"],
                quantidade=int(values["quantidade"]),
                preco_custo=float(values["preco_custo"]),
                preco_venda=float(values["preco_venda"]),
                estoque_minimo=int(values["estoque_minimo"]),
                validade=values["validade"] or None
            )

            resultado = self.produto_repository.cadastrar(produto)

            if resultado:

                messagebox.showinfo(
                    "Sucesso",
                    "Produto cadastrado com sucesso!"
                )

                self._show_message(
                    "PRODUTO CADASTRADO COM SUCESSO!\n\n"
                    f"Nome: {produto.nome}\n"
                    f"Código: {produto.codigo}\n"
                    f"Categoria: {produto.categoria}\n"
                    f"Quantidade: {produto.quantidade}"
                )

                self._limpar_formulario()

            else:

                messagebox.showerror(
                    "Erro",
                    "Não foi possível cadastrar o produto."
                )

        except ValueError:

            messagebox.showerror(
                "Dados inválidos",
                "Verifique os campos numéricos."
            )

        except Exception as erro:

            messagebox.showerror(
                "Erro",
                f"Erro ao cadastrar produto: {erro}"
            )

    # ==========================================
    # READ - CONSULTAR PRODUTOS
    # ==========================================

    def search_placeholder(self):

        produtos = self.produto_repository.listar_todos()

        if not produtos:
            self._show_message(
                "Nenhum produto encontrado ou não foi possível consultar o banco."
            )
            return

        mensagem = "PRODUTOS CADASTRADOS\n\n"

        for produto in produtos:

            mensagem += (
                f"ID: {produto['id']}\n"
                f"Nome: {produto['nome']}\n"
                f"Código: {produto['codigo']}\n"
                f"Categoria: {produto['categoria']}\n"
                f"Quantidade: {produto['quantidade']}\n"
                f"Preço de venda: R$ {produto['preco_venda']}\n"
                "----------------------------------\n"
            )

        self._show_message(mensagem)

    # ==========================================
    # DELETE - EXCLUIR PRODUTO
    # ==========================================

    def delete_placeholder(self):

        values = self._values()
        codigo = values["codigo"]

        if not codigo:
            messagebox.showwarning(
                "Código obrigatório",
                "Informe o código do produto que deseja excluir."
            )
            return

        produtos = self.produto_repository.listar_todos()

        produto = next(
            (p for p in produtos if p["codigo"] == codigo),
            None
        )

        if produto is None:
            messagebox.showwarning(
                "Produto não encontrado",
                "Não existe produto com esse código."
            )
            return

        confirmar = messagebox.askyesno(
            "Confirmar exclusão",
            f"Deseja excluir o produto {produto['nome']}?"
        )

        if not confirmar:
            return

        resultado = self.produto_repository.excluir(produto["id"])

        if resultado:

            messagebox.showinfo(
                "Sucesso",
                "Produto excluído com sucesso!"
            )

            self._show_message(
                f"PRODUTO EXCLUÍDO\n\n"
                f"Nome: {produto['nome']}\n"
                f"Código: {produto['codigo']}"
            )

            self._limpar_formulario()

        else:

            messagebox.showerror(
                "Erro",
                "Não foi possível excluir o produto."
            )


# ==========================================
# INICIALIZAÇÃO
# ==========================================

if __name__ == "__main__":

    root = tk.Tk()
    app = JanelaEstoque(root)
    root.mainloop()
