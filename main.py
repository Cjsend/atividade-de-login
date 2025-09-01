from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, FadeTransition
from kivy.properties import StringProperty
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.storage.jsonstore import JsonStore
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput



class NomeApp(App):
    nome = StringProperty('')

    def build(self):
        self.store = JsonStore('usuario.json')
        if self.store.exists('usuario'):
            self.nome = self.store.get('usuario')['nome']
            initial_screen = 'welcome'
        else:
            initial_screen = 'beginning'
        sm = ScreenManager(transition=FadeTransition())
        sm.add_widget(BeginningScreen(name='beginning'))
        sm.add_widget(WelcomeScreen(name='welcome'))
        sm.current = initial_screen
        return sm

    def salvar_nome(self, nome):
        self.nome = nome
        self.store.put('usuario', nome=nome)

class BeginningScreen(Screen):
    def __init__(self, **kwargs):
        super(BeginningScreen, self).__init__(**kwargs)
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        self.title_label = Label(text='inicio', font_size=30, bold=True, color=(0, 0.8, 2, 1))
        self.layout.add_widget(self.title_label)

        self.name_input = TextInput(hint_text='Digite seu nome', font_size=15)
        self.layout.add_widget(self.name_input)

        self.submit_button = Button(text='Salvar', size_hint_y=None, height=40, background_color=(0, 0.5, 1, 1))
        self.submit_button.bind(on_press=self.submit_name)
        self.layout.add_widget(self.submit_button)

        self.add_widget(self.layout)

    def on_pre_enter(self):
        # Preenche o campo com o nome salvo, se existir
        app = App.get_running_app()
        self.name_input.text = app.nome

    def submit_name(self, instance):
        nome = self.name_input.text.strip()
        if nome:
            app = App.get_running_app()
            app.salvar_nome(nome)
            self.manager.get_screen('welcome').update_welcome()
            self.manager.current = 'welcome'

class WelcomeScreen(Screen):
    def __init__(self, **kwargs):
        super(WelcomeScreen, self).__init__(**kwargs)
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        self.title_label = Label(text='', font_size=40, bold=True, color=(0, 0.8, 2, 1))
        self.layout.add_widget(self.title_label)

        self.change_button = Button(text='Alterar nome', size_hint_y=None, height=40, background_color=(0, 0.5, 1, 1))
        self.change_button.bind(on_press=self.go_to_beginning)
        self.layout.add_widget(self.change_button)
        self.add_widget(self.layout)

    def on_pre_enter(self):
        self.update_welcome()

    def update_welcome(self):
        app = App.get_running_app()
        nome = app.nome
        self.title_label.text = f'Bem-vindo, {nome}'

    def go_to_beginning(self, instance):
        self.manager.current = 'beginning'

if __name__ == '__main__':
    NomeApp().run()