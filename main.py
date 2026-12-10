from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.clock import Clock
import threading, webbrowser, datetime, os
from android.permissions import request_permissions, Permission
request_permissions([Permission.RECORD_AUDIO, Permission.INTERNET, Permission.CAMERA, Permission.ACCESS_WIFI_STATE, Permission.CHANGE_WIFI_STATE, Permission.WRITE_SETTINGS, Permission.FOREGROUND_SERVICE])
from jnius import autoclass
Activity = autoclass('org.kivy.android.PythonActivity')
PythonActivity = Activity.mActivity
TTS = autoclass('android.speech.tts.TextToSpeech')
tts = TTS(PythonActivity, None)
Ajustes = autoclass('android.provider.Settings$System')
Wifi = PythonActivity.getSystemService(autoclass('android.content.Context').WIFI_SERVICE)
from plyer import flash
class JarvisApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        self.estado = Label(text="JARVIS DE MARTIN\n\nDale a INICIAR", font_size=20, halign='center')
        self.boton = Button(text="INICIAR JARVIS", font_size=22, background_color=(0, 0.6, 1, 1), size_hint=(1, 0.3))
        layout.add_widget(self.estado)
        layout.add_widget(self.boton)
        def hablar(t):
            Clock.schedule_once(lambda dt: setattr(self.estado, 'text', f"JARVIS: {t}"))
            try: tts.speak(t, TTS.QUEUE_FLUSH, None)
            except: pass
        def iniciar(instance):
            hablar("Hola Martin, soy JARVIS, ya estoy listo")
            self.boton.text = "JARVIS ACTIVO"
        self.boton.bind(on_press=iniciar)
        return layout
if __name__ == '__main__':
    JarvisApp().run()
