from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class WiFiPairingApp(App):
    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        title = Label(
            text="WiFi Pairing Assistant",
            font_size=24
        )

        info = Label(
            text="ADB Wireless Pairing\n\n"
                 "This app will help you pair your own device.",
            font_size=17
        )

        button = Button(
            text="Start",
            size_hint=(1, 0.2)
        )

        layout.add_widget(title)
        layout.add_widget(info)
        layout.add_widget(button)

        return layout

if __name__ == "__main__":
    WiFiPairingApp().run()

