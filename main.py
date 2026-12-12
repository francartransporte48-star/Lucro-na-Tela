"""Ponto de entrada do aplicativo Android Lucro na Tela."""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from src.interface import TelaAtivacao, PainelPrincipal


class LucroNaTelaApp(App):
    title = "Lucro na Tela"

    def build(self):
        self.root_box = BoxLayout(orientation="vertical")
        self.tela_ativacao = TelaAtivacao(on_ativado=self._abrir_painel)
        self.root_box.add_widget(self.tela_ativacao)
        return self.root_box

    def _abrir_painel(self):
        self.root_box.clear_widgets()
        self.root_box.add_widget(PainelPrincipal())


if __name__ == "__main__":
    LucroNaTelaApp().run()
