import customtkinter as ctk


class LogicaRobo:
    """Gere o estado visual, posição no mapa, tarefa atual e logs de cada robô."""

    ZONAS_COORDENADAS = {
        "Base dos Robôs": (315, 92),
        "Sala de Estar": (55, 115),
        "Cozinha": (185, 95),
        "Quarto": (55, 245),
        "Sala de Lazer": (185, 215),
        "Garagem": (315, 252),
    }

    def __init__(self, mapa, label_status, label_zona=None, badge_indicador=None, log_callback=None):
        self.mapa = mapa
        self.label_status = label_status
        self.label_zona = label_zona
        self.badge_indicador = badge_indicador
        self.log_callback = log_callback
        self.robo = None
        self.ativo = False
        self.cor = "gray"
        self.zona_atual = "Base dos Robôs"
        self.offset_x = 0

    def _registar_log(self, mensagem: str):
        if callable(self.log_callback):
            self.log_callback(mensagem)

    def _adicionarAgente(self, cor: str, offset_x: int, nome_display: str = "Robô"):
        self.cor = cor
        self.offset_x = offset_x
        if self.robo is None:
            base_x, base_y = self.ZONAS_COORDENADAS["Base dos Robôs"]
            self.robo = ctk.CTkFrame(
                self.mapa,
                width=14,
                height=14,
                fg_color=cor,
                border_width=2,
                border_color=("white", "#111827"),
                corner_radius=7,
            )
            self.robo.place(x=base_x + offset_x, y=base_y)
            self.ativo = True
            self.zona_atual = "Base dos Robôs"

            self.label_status.configure(text="Ativo • Em Base", text_color=cor)
            if self.label_zona is not None:
                self.label_zona.configure(text="Localização: Base dos Robôs")
            if self.badge_indicador is not None:
                self.badge_indicador.configure(fg_color=cor)

            self._registar_log(f"[+] {nome_display} ativado na Base dos Robôs.")
        else:
            self._registar_log(f"[!] {nome_display} já se encontra ativo no mapa.")

    def adicionarAgenteAspirador(self):
        self._adicionarAgente("#10b981", -18, "Robô Aspirador")

    def adicionarAgente(self):
        self._adicionarAgente("#3b82f6", 0, "Robô Lavador de Chão")

    def adicionarAgenteID3(self):
        self._adicionarAgente("#f43f5e", 18, "Robô Híbrido")

    def atribuirTarefa(self, destino: str, tarefa: str, nome_display: str = "Robô"):
        if not self.ativo or self.robo is None:
            self._registar_log(f"[Aviso] Ative o {nome_display} antes de atribuir uma tarefa.")
            return False

        if destino not in self.ZONAS_COORDENADAS:
            self._registar_log(f"[Erro] Zona desconhecida: {destino}")
            return False

        dest_x, dest_y = self.ZONAS_COORDENADAS[destino]
        self.robo.place(x=dest_x + self.offset_x, y=dest_y)
        self.zona_atual = destino

        self.label_status.configure(text=f"Em tarefa: {tarefa}", text_color=self.cor)
        if self.label_zona is not None:
            self.label_zona.configure(text=f"Localização: {destino}")

        self._registar_log(f"[Tarefa] {nome_display} -> '{tarefa}' em {destino}.")
        return True

    def regressarBase(self, nome_display: str = "Robô"):
        if self.ativo and self.robo is not None:
            base_x, base_y = self.ZONAS_COORDENADAS["Base dos Robôs"]
            self.robo.place(x=base_x + self.offset_x, y=base_y)
            self.zona_atual = "Base dos Robôs"
            self.label_status.configure(text="Ativo • Em Base", text_color=self.cor)
            if self.label_zona is not None:
                self.label_zona.configure(text="Localização: Base dos Robôs")
            self._registar_log(f"[Base] {nome_display} regressou à Base dos Robôs.")

    def removerAgente(self, nome_display: str = "Robô"):
        if self.robo is not None:
            self.robo.destroy()
            self.robo = None
            self.ativo = False
            self.zona_atual = "Inativo"
            self.label_status.configure(text="Estado: Inativo", text_color="gray")
            if self.label_zona is not None:
                self.label_zona.configure(text="Localização: —")
            if self.badge_indicador is not None:
                self.badge_indicador.configure(fg_color="gray50")
            self._registar_log(f"[-] {nome_display} removido do mapa.")
