from kivy.app import App
from kivy.uix.label import Label

class TopCafeApp(App):
    def build(self):
        return Label(text='Bienvenue TopCafe !', font_size=32)

TopCafeApp().run()
