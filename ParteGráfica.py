import datetime
import customtkinter as ctk
from logica_robos import LogicaRobo

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class ParteGrafica(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("FleetOS • Sistema de Gestão e Monitorização de Robôs")
        self.geometry("1220x740")
        self.minsize(1060, 660)

        # Grelha principal responsiva: Sidebar fixa + Área principal flexível
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._construir_sidebar()
        self._construir_area_principal()
        self._inicializar_logica()

    def _construir_sidebar(self):
        self.sidebar = ctk.CTkFrame(self, width=250, corner_radius=0, fg_color=("gray92", "#111827"))
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)
        self.sidebar.grid_rowconfigure(7, weight=1)

        # Cabeçalho / Marca
        brand_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        brand_frame.grid(row=0, column=0, padx=20, pady=(24, 16), sticky="ew")

        ctk.CTkLabel(
            brand_frame,
            text="🤖 FleetOS",
            font=ctk.CTkFont(size=24, weight="bold"),
        ).pack(anchor="w")

        ctk.CTkLabel(
            brand_frame,
            text="Controlo Inteligente de Frota",
            font=ctk.CTkFont(size=12),
            text_color="gray60",
        ).pack(anchor="w")

        ctk.CTkFrame(self.sidebar, height=1, fg_color=("gray80", "gray25")).grid(
            row=1, column=0, padx=20, pady=(0, 16), sticky="ew"
        )

        # Secção de Ações
        ctk.CTkLabel(
            self.sidebar,
            text="FERRAMENTAS DE CONTROLO",
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color="gray55",
        ).grid(row=2, column=0, padx=22, pady=(0, 8), sticky="w")

        self.btn_atribuir = ctk.CTkButton(
            self.sidebar,
            text="📋  Atribuir Tarefa",
            height=40,
            corner_radius=10,
            font=ctk.CTkFont(size=13, weight="bold"),
            anchor="w",
            command=self.abrir_janela_tarefa,
        )
        self.btn_atribuir.grid(row=3, column=0, padx=20, pady=6, sticky="ew")

        self.btn_adicionar = ctk.CTkButton(
            self.sidebar,
            text="➕  Adicionar Agente",
            height=40,
            corner_radius=10,
            fg_color="#10b981",
            hover_color="#059669",
            font=ctk.CTkFont(size=13, weight="bold"),
            anchor="w",
            command=self.abrir_janela_adicionar,
        )
        self.btn_adicionar.grid(row=4, column=0, padx=20, pady=6, sticky="ew")

        self.btn_remover = ctk.CTkButton(
            self.sidebar,
            text="🗑️  Remover Agente",
            height=40,
            corner_radius=10,
            fg_color="transparent",
            border_width=1,
            border_color="#ef4444",
            text_color=("#dc2626", "#f87171"),
            hover_color=("#fee2e2", "#450a0a"),
            font=ctk.CTkFont(size=13, weight="bold"),
            anchor="w",
            command=self.abrir_janela_remover,
        )
        self.btn_remover.grid(row=5, column=0, padx=20, pady=6, sticky="ew")

        self.btn_base = ctk.CTkButton(
            self.sidebar,
            text="🏠  Recolher Todos à Base",
            height=38,
            corner_radius=10,
            fg_color=("gray82", "gray22"),
            hover_color=("gray75", "gray30"),
            text_color=("gray15", "gray90"),
            font=ctk.CTkFont(size=12, weight="bold"),
            anchor="w",
            command=self.recolher_todos_base,
        )
        self.btn_base.grid(row=6, column=0, padx=20, pady=(14, 6), sticky="ew")

        # Rodapé com Seletor de Tema
        footer_frame = ctk.CTkFrame(self.sidebar, fg_color=("gray86", "#1f2937"), corner_radius=12)
        footer_frame.grid(row=8, column=0, padx=20, pady=20, sticky="sew")

        ctk.CTkLabel(
            footer_frame,
            text="Aparência da Interface",
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color="gray60",
        ).pack(padx=12, pady=(10, 4), anchor="w")

        self.theme_menu = ctk.CTkOptionMenu(
            footer_frame,
            values=["Dark", "Light", "System"],
            height=32,
            corner_radius=8,
            command=ctk.set_appearance_mode,
        )
        self.theme_menu.pack(padx=12, pady=(0, 12), fill="x")
        self.theme_menu.set("Dark")

    def _construir_area_principal(self):
        self.main_area = ctk.CTkFrame(self, fg_color="transparent")
        self.main_area.grid(row=0, column=1, padx=24, pady=22, sticky="nsew")
        self.main_area.grid_columnconfigure(0, weight=1)
        self.main_area.grid_columnconfigure(1, weight=1)
        self.main_area.grid_rowconfigure(1, weight=1)
        self.main_area.grid_rowconfigure(2, weight=0)

        # Cabeçalho superior
        header_frame = ctk.CTkFrame(self.main_area, fg_color="transparent")
        header_frame.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 16))
        header_frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            header_frame,
            text="Sistema de Gestão e Monitorização de Robôs",
            font=ctk.CTkFont(size=24, weight="bold"),
        ).grid(row=0, column=0, sticky="w")

        ctk.CTkLabel(
            header_frame,
            text="Acompanhe o estado operacional da frota e a localização em tempo real nas instalações.",
            font=ctk.CTkFont(size=13),
            text_color="gray60",
        ).grid(row=1, column=0, sticky="w", pady=(2, 0))

        # Coluna Esquerda: Cartões da Frota
        self.coluna_frota = ctk.CTkFrame(self.main_area, fg_color="transparent")
        self.coluna_frota.grid(row=1, column=0, sticky="nsew", padx=(0, 12))
        self.coluna_frota.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            self.coluna_frota,
            text="Unidades da Frota (3)",
            font=ctk.CTkFont(size=15, weight="bold"),
        ).grid(row=0, column=0, sticky="w", pady=(0, 10))

        self.card_1, self.badge_1, self.status_1, self.zona_1 = self._criar_cartao_robo(
            parent=self.coluna_frota,
            row=1,
            titulo="Robô Aspirador",
            subtitulo="ID #01 • Limpeza a seco e aspiração",
            cor_destaque="#10b981",
        )

        self.card_2, self.badge_2, self.status_2, self.zona_2 = self._criar_cartao_robo(
            parent=self.coluna_frota,
            row=2,
            titulo="Robô Lavador de Chão",
            subtitulo="ID #02 • Lavagem húmida e secagem",
            cor_destaque="#3b82f6",
        )

        self.card_3, self.badge_3, self.status_3, self.zona_3 = self._criar_cartao_robo(
            parent=self.coluna_frota,
            row=3,
            titulo="Robô Híbrido",
            subtitulo="ID #03 • Multifunções autónomo",
            cor_destaque="#f43f5e",
        )

        # Coluna Direita: Planta Visual das Instalações
        self.painel_mapa_container = ctk.CTkFrame(
            self.main_area, fg_color=("gray90", "#1f2937"), corner_radius=16
        )
        self.painel_mapa_container.grid(row=1, column=1, sticky="nsew", padx=(12, 0))
        self.painel_mapa_container.grid_columnconfigure(0, weight=1)

        topo_mapa = ctk.CTkFrame(self.painel_mapa_container, fg_color="transparent")
        topo_mapa.grid(row=0, column=0, padx=20, pady=(16, 8), sticky="ew")
        topo_mapa.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            topo_mapa,
            text="🗺️  Mapa das Instalações",
            font=ctk.CTkFont(size=15, weight="bold"),
        ).grid(row=0, column=0, sticky="w")

        ctk.CTkLabel(
            topo_mapa,
            text="● Aspirador   ● Lavador   ● Híbrido",
            font=ctk.CTkFont(size=11),
            text_color="gray60",
        ).grid(row=0, column=1, sticky="e")

        # Canvas fixo centrado para manter coordenadas precisas dos robôs
        mapa_wrapper = ctk.CTkFrame(self.painel_mapa_container, fg_color="transparent")
        mapa_wrapper.grid(row=1, column=0, padx=16, pady=(4, 16), sticky="nsew")

        self.painel_mapa = ctk.CTkFrame(
            mapa_wrapper,
            width=420,
            height=330,
            fg_color=("gray84", "#111827"),
            corner_radius=14,
            border_width=1,
            border_color=("gray75", "#374151"),
        )
        self.painel_mapa.pack(expand=True)
        self.painel_mapa.pack_propagate(False)

        self._desenhar_zonas_mapa()

        # Rodapé: Registo de Atividade (Consola de Logs)
        self.log_container = ctk.CTkFrame(
            self.main_area, fg_color=("gray90", "#1f2937"), corner_radius=14
        )
        self.log_container.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(16, 0))
        self.log_container.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            self.log_container,
            text="📡  Registo de Atividade da Frota",
            font=ctk.CTkFont(size=13, weight="bold"),
        ).grid(row=0, column=0, padx=16, pady=(10, 4), sticky="w")

        self.log_box = ctk.CTkTextbox(
            self.log_container,
            height=105,
            corner_radius=10,
            fg_color=("gray96", "#0f172a"),
            font=ctk.CTkFont(family="Consolas", size=12),
        )
        self.log_box.grid(row=1, column=0, padx=16, pady=(0, 12), sticky="ew")
        self.log_box.configure(state="disabled")

    def _criar_cartao_robo(self, parent, row, titulo, subtitulo, cor_destaque):
        card = ctk.CTkFrame(
            parent,
            fg_color=("gray90", "#1f2937"),
            corner_radius=14,
            border_width=1,
            border_color=("gray80", "#374151"),
        )
        card.grid(row=row, column=0, sticky="ew", pady=7)
        card.grid_columnconfigure(1, weight=1)

        # Barra lateral colorida identificadora
        barra = ctk.CTkFrame(card, width=6, height=68, fg_color=cor_destaque, corner_radius=4)
        barra.grid(row=0, column=0, rowspan=2, padx=(12, 12), pady=12, sticky="ns")

        # Título e subtítulo
        info_frame = ctk.CTkFrame(card, fg_color="transparent")
        info_frame.grid(row=0, column=1, rowspan=2, pady=12, sticky="w")

        ctk.CTkLabel(
            info_frame,
            text=titulo,
            font=ctk.CTkFont(size=15, weight="bold"),
        ).pack(anchor="w")

        ctk.CTkLabel(
            info_frame,
            text=subtitulo,
            font=ctk.CTkFont(size=11),
            text_color="gray60",
        ).pack(anchor="w")

        zona_lbl = ctk.CTkLabel(
            info_frame,
            text="Localização: —",
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color="gray55",
        )
        zona_lbl.pack(anchor="w", pady=(4, 0))

        # Badge de estado à direita
        status_wrap = ctk.CTkFrame(card, fg_color=("gray84", "#111827"), corner_radius=8)
        status_wrap.grid(row=0, column=2, rowspan=2, padx=14, pady=14, sticky="e")

        badge = ctk.CTkFrame(status_wrap, width=10, height=10, fg_color="gray50", corner_radius=5)
        badge.pack(side="left", padx=(10, 6), pady=8)

        status_lbl = ctk.CTkLabel(
            status_wrap,
            text="Estado: Inativo",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="gray",
        )
        status_lbl.pack(side="left", padx=(0, 12), pady=6)

        return card, badge, status_lbl, zona_lbl

    def _desenhar_zonas_mapa(self):
        zonas = [
            ("Sala de Estar", 20, 25, 120, 150, ("gray78", "#1e293b")),
            ("Cozinha", 150, 25, 120, 100, ("gray78", "#1e293b")),
            ("Quarto", 20, 185, 120, 120, ("gray78", "#1e293b")),
            ("Sala de Lazer", 150, 135, 120, 170, ("gray78", "#1e293b")),
            ("Base dos Robôs", 280, 25, 120, 110, ("#dbeafe", "#172554")),
            ("Garagem", 280, 155, 120, 150, ("gray78", "#1e293b")),
        ]

        for nome, x, y, w, h, cor in zonas:
            bloco = ctk.CTkFrame(
                self.painel_mapa,
                width=w,
                height=h,
                fg_color=cor,
                corner_radius=10,
                border_width=1,
                border_color=("gray68", "#334155"),
            )
            bloco.place(x=x, y=y)
            bloco.pack_propagate(False)

            ctk.CTkLabel(
                bloco,
                text=nome,
                font=ctk.CTkFont(size=11, weight="bold"),
                text_color=("gray25", "gray75"),
            ).pack(side="bottom", pady=8)

    def _inicializar_logica(self):
        self.logica_aspirador = LogicaRobo(
            self.painel_mapa, self.status_1, self.zona_1, self.badge_1, self.adicionar_log
        )
        self.logica_lavador = LogicaRobo(
            self.painel_mapa, self.status_2, self.zona_2, self.badge_2, self.adicionar_log
        )
        self.logica_hibrido = LogicaRobo(
            self.painel_mapa, self.status_3, self.zona_3, self.badge_3, self.adicionar_log
        )
        self.adicionar_log("Sistema FleetOS inicializado. Adicione um agente para começar.")

    def adicionar_log(self, mensagem: str):
        hora = datetime.datetime.now().strftime("%H:%M:%S")
        self.log_box.configure(state="normal")
        self.log_box.insert("end", f"[{hora}] {mensagem}
")
        self.log_box.see("end")
        self.log_box.configure(state="disabled")

    def recolher_todos_base(self):
        self.logica_aspirador.regressarBase("Robô Aspirador")
        self.logica_lavador.regressarBase("Robô Lavador de Chão")
        self.logica_hibrido.regressarBase("Robô Híbrido")

    # --- JANELAS MODAIS ---
    def abrir_janela_adicionar(self):
        self._abrir_janela_selecao("Adicionar Agente à Frota", adicionar=True)

    def abrir_janela_remover(self):
        self._abrir_janela_selecao("Remover Agente da Frota", adicionar=False)

    def _abrir_janela_selecao(self, titulo: str, adicionar: bool):
        janela = ctk.CTkToplevel(self)
        janela.title(titulo)
        janela.geometry("380x290")
        janela.resizable(False, False)
        janela.grab_set()

        ctk.CTkLabel(
            janela, text=titulo, font=ctk.CTkFont(size=17, weight="bold")
        ).pack(pady=(22, 6))

        sub = "Selecione o robô para ativar na base:" if adicionar else "Selecione o robô a desativar:"
        ctk.CTkLabel(
            janela, text=sub, font=ctk.CTkFont(size=12), text_color="gray60"
        ).pack(pady=(0, 16))

        agentes = [
            ("🟢  Robô Aspirador", self.logica_aspirador, self.logica_aspirador.adicionarAgenteAspirador, "Robô Aspirador"),
            ("🔵  Robô Lavador de Chão", self.logica_lavador, self.logica_lavador.adicionarAgente, "Robô Lavador de Chão"),
            ("🔴  Robô Híbrido", self.logica_hibrido, self.logica_hibrido.adicionarAgenteID3, "Robô Híbrido"),
        ]

        def executar(logica, metodo_add, nome_clean):
            if adicionar:
                metodo_add()
            else:
                logica.removerAgente(nome_clean)
            janela.destroy()

        for label_btn, logica, metodo_add, nome_clean in agentes:
            ctk.CTkButton(
                janela,
                text=label_btn,
                width=260,
                height=38,
                corner_radius=10,
                command=lambda l=logica, m=metodo_add, n=nome_clean: executar(l, m, n),
            ).pack(pady=6)

    def abrir_janela_tarefa(self):
        janela = ctk.CTkToplevel(self)
        janela.title("Atribuir Tarefa a um Robô")
        janela.geometry("420x360")
        janela.resizable(False, False)
        janela.grab_set()

        ctk.CTkLabel(
            janela, text="📋 Atribuir Nova Tarefa", font=ctk.CTkFont(size=18, weight="bold")
        ).pack(pady=(20, 14))

        mapa_agentes = {
            "Robô Aspirador": self.logica_aspirador,
            "Robô Lavador de Chão": self.logica_lavador,
            "Robô Híbrido": self.logica_hibrido,
        }

        ctk.CTkLabel(janela, text="Selecione o Robô:", font=ctk.CTkFont(size=12, weight="bold")).pack(anchor="w", padx=40)
        combo_robo = ctk.CTkOptionMenu(janela, values=list(mapa_agentes.keys()), width=340, height=36)
        combo_robo.pack(pady=(4, 12))

        ctk.CTkLabel(janela, text="Divisão de Destino:", font=ctk.CTkFont(size=12, weight="bold")).pack(anchor="w", padx=40)
        zonas = list(LogicaRobo.ZONAS_COORDENADAS.keys())
        combo_zona = ctk.CTkOptionMenu(janela, values=zonas, width=340, height=36)
        combo_zona.set("Sala de Estar")
        combo_zona.pack(pady=(4, 12))

        ctk.CTkLabel(janela, text="Descrição da Tarefa:", font=ctk.CTkFont(size=12, weight="bold")).pack(anchor="w", padx=40)
        entry_tarefa = ctk.CTkEntry(janela, placeholder_text="Ex: Aspirar tapete, Lavar piso...", width=340, height=36)
        entry_tarefa.pack(pady=(4, 18))

        def confirmar():
            nome_robo = combo_robo.get()
            destino = combo_zona.get()
            tarefa = entry_tarefa.get().strip() or "Limpeza Geral"
            logica = mapa_agentes[nome_robo]
            logica.atribuirTarefa(destino, tarefa, nome_robo)
            janela.destroy()

        ctk.CTkButton(
            janela,
            text="Enviar Robô",
            width=340,
            height=40,
            corner_radius=10,
            fg_color="#10b981",
            hover_color="#059669",
            font=ctk.CTkFont(size=14, weight="bold"),
            command=confirmar,
        ).pack()


if __name__ == "__main__":
    app = ParteGrafica()
    app.mainloop()
