"""Interface gráfica organizada do app Lucro na Tela."""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.togglebutton import ToggleButton
from kivy.graphics import Color, RoundedRectangle

from src.calculator import ConfiguracaoMotorista, calcular_corrida
from src.activation import validar_chave_offline
from src.android_bridge import (
    abrir_permissao_sobreposicao,
    abrir_configuracoes_acessibilidade,
)


class BarraFlutuanteOverlay(BoxLayout):
    """Barra compacta que exibe Lucro Líquido, R$/km e indicador Verde/Vermelho."""

    def __init__(self, **kwargs):
        super().__init__(orientation="horizontal", padding=12, spacing=10, size_hint_y=None, height=84, **kwargs)
        self.cor_atual = (0.12, 0.65, 0.32, 1)  # Verde padrão

        with self.canvas.before:
            self.bg_color = Color(*self.cor_atual)
            self.bg_rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[14])

        self.bind(pos=self._atualizar_fundo, size=self._atualizar_fundo)

        self.lbl_lucro = Label(
            text="Lucro: R$ 0,00",
            bold=True,
            font_size="18sp",
            color=(1, 1, 1, 1),
        )
        self.lbl_km = Label(
            text="R$ 0,00 / km",
            bold=True,
            font_size="18sp",
            color=(1, 1, 1, 1),
        )
        self.lbl_status = Label(
            text="AGUARDANDO",
            bold=True,
            font_size="14sp",
            color=(1, 1, 1, 1),
        )

        self.add_widget(self.lbl_lucro)
        self.add_widget(self.lbl_km)
        self.add_widget(self.lbl_status)

    def _atualizar_fundo(self, *_):
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size

    def atualizar_resultado(self, valor_bruto: float, distancia_km: float, config: ConfiguracaoMotorista):
        res = calcular_corrida(valor_bruto, distancia_km, config)
        self.lbl_lucro.text = f"Lucro: R$ {res.lucro_liquido:.2f}".replace(".", ",")
        self.lbl_km.text = f"R$ {res.lucro_por_km:.2f}/km".replace(".", ",")

        if res.cor_indicador == "verde":
            self.bg_color.rgba = (0.10, 0.62, 0.30, 1)
            self.lbl_status.text = "BOA CORRIDA"
        else:
            self.bg_color.rgba = (0.80, 0.16, 0.16, 1)
            self.lbl_status.text = "RECUSAR"


class TelaAtivacao(BoxLayout):
    """Tela de desbloqueio offline com chave única de 6 caracteres."""

    def __init__(self, on_ativado, **kwargs):
        super().__init__(orientation="vertical", padding=24, spacing=16, **kwargs)
        self.on_ativado = on_ativado

        self.add_widget(Label(text="LUCRO NA TELA", font_size="24sp", bold=True, size_hint_y=None, height=48))
        self.add_widget(
            Label(
                text="Digite sua chave de ativação offline (6 caracteres):",
                font_size="15sp",
                size_hint_y=None,
                height=36,
            )
        )

        self.input_chave = TextInput(
            hint_text="Ex: A1B2C3",
            multiline=False,
            font_size="20sp",
            halign="center",
            size_hint_y=None,
            height=54,
        )
        self.add_widget(self.input_chave)

        btn_ativar = Button(
            text="ATIVAR APLICATIVO",
            bold=True,
            background_color=(0.12, 0.65, 0.32, 1),
            size_hint_y=None,
            height=54,
        )
        btn_ativar.bind(on_press=self._verificar)
        self.add_widget(btn_ativar)

        self.lbl_erro = Label(text="", color=(1, 0.35, 0.35, 1), size_hint_y=None, height=32)
        self.add_widget(self.lbl_erro)

    def _verificar(self, *_):
        chave = self.input_chave.text.strip().upper()
        if validar_chave_offline(chave):
            self.on_ativado()
        else:
            self.lbl_erro.text = "Chave inválida. Verifique os 6 caracteres."


class PainelPrincipal(BoxLayout):
    """Painel de configuração de custos, permissões Android e simulação da barra."""

    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=16, spacing=12, **kwargs)
        self.config = ConfiguracaoMotorista()

        self.add_widget(Label(text="Lucro na Tela - Configurações", font_size="20sp", bold=True, size_hint_y=None, height=40))

        # Barra flutuante de pré-visualização
        self.barra_overlay = BarraFlutuanteOverlay()
        self.add_widget(self.barra_overlay)

        # Seletor de combustível
        box_comb = BoxLayout(orientation="horizontal", spacing=8, size_hint_y=None, height=44)
        self.btn_gas = ToggleButton(text="Gasolina", group="comb", state="down")
        self.btn_eta = ToggleButton(text="Álcool (Etanol)", group="comb")
        box_comb.add_widget(self.btn_gas)
        box_comb.add_widget(self.btn_eta)
        self.add_widget(box_comb)

        # Formulário de parâmetros
        grid = GridLayout(cols=2, spacing=8, size_hint_y=None, height=210)

        grid.add_widget(Label(text="Preço Combustível (R$):"))
        self.in_preco = TextInput(text="5.89", multiline=False, input_filter="float")
        grid.add_widget(self.in_preco)

        grid.add_widget(Label(text="Consumo (km/L):"))
        self.in_consumo = TextInput(text="11.5", multiline=False, input_filter="float")
        grid.add_widget(self.in_consumo)

        grid.add_widget(Label(text="Manutenção Diária (R$):"))
        self.in_manut = TextInput(text="35.00", multiline=False, input_filter="float")
        grid.add_widget(self.in_manut)

        grid.add_widget(Label(text="Taxa do App (%):"))
        self.in_taxa = TextInput(text="23.0", multiline=False, input_filter="float")
        grid.add_widget(self.in_taxa)

        grid.add_widget(Label(text="Meta mínima (R$/km):"))
        self.in_meta = TextInput(text="1.50", multiline=False, input_filter="float")
        grid.add_widget(self.in_meta)

        self.add_widget(grid)

        # Simulador rápido de chamada de corrida
        box_sim = BoxLayout(orientation="horizontal", spacing=8, size_hint_y=None, height=46)
        self.in_valor_corrida = TextInput(hint_text="Valor R$ (ex: 18.50)", text="18.50", multiline=False, input_filter="float")
        self.in_km_corrida = TextInput(hint_text="Distância km (ex: 6.2)", text="6.2", multiline=False, input_filter="float")
        btn_simular = Button(text="Testar Barra", bold=True, background_color=(0.15, 0.45, 0.85, 1))
        btn_simular.bind(on_press=self._simular_corrida)
        box_sim.add_widget(self.in_valor_corrida)
        box_sim.add_widget(self.in_km_corrida)
        box_sim.add_widget(btn_simular)
        self.add_widget(box_sim)

        # Botões de permissões Android
        box_perm = BoxLayout(orientation="horizontal", spacing=8, size_hint_y=None, height=46)
        btn_overlay = Button(text="1. Permitir Sobreposição")
        btn_overlay.bind(on_press=lambda *_: self._set_status(abrir_permissao_sobreposicao()))
        btn_acess = Button(text="2. Ativar Acessibilidade")
        btn_acess.bind(on_press=lambda *_: self._set_status(abrir_configuracoes_acessibilidade()))
        box_perm.add_widget(btn_overlay)
        box_perm.add_widget(btn_acess)
        self.add_widget(box_perm)

        self.lbl_info = Label(text="Pronto para operar.", font_size="13sp", size_hint_y=None, height=28)
        self.add_widget(self.lbl_info)

        self._simular_corrida()

    def _set_status(self, texto: str):
        self.lbl_info.text = texto

    def _ler_config(self) -> ConfiguracaoMotorista:
        return ConfiguracaoMotorista(
            tipo_combustivel="gasolina" if self.btn_gas.state == "down" else "etanol",
            preco_combustivel=float(self.in_preco.text or 5.89),
            consumo_km_l=float(self.in_consumo.text or 11.5),
            manutencao_diaria=float(self.in_manut.text or 35.0),
            taxa_app_percentual=float(self.in_taxa.text or 23.0),
            meta_lucro_km=float(self.in_meta.text or 1.50),
        )

    def _simular_corrida(self, *_):
        cfg = self._ler_config()
        val = float(self.in_valor_corrida.text or 0.0)
        km = float(self.in_km_corrida.text or 1.0)
        self.barra_overlay.atualizar_resultado(val, km, cfg)
