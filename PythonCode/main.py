import os
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.audio import SoundLoader


# Change the folder path accordingly
# TO-DO add a way for the user to change the path in-app
MUSIC_FOLDER = os.path.expanduser("~/Music/Songs")

class MusicPlayerApp(App):
    def build(self):
        print("hello")

        # Initializes sound loader
        self.sound = None

        # Parent layout of app
        main_layout = BoxLayout(orientation="vertical", spacing=10, padding=10)
        self.label = Label(text="Select a song", size_hint_y=None, height=50)
        main_layout.add_widget(self.label)

        scroll = ScrollView(size_hint=(1, 0.7))
        song_layout = GridLayout(cols=2, spacing=5, size_hint_y=None)
        song_layout.bind(minimum_height=song_layout.setter('height'))

        found = False
        #If music is found
        for file in os.listdir(MUSIC_FOLDER):
            if file.lower().endswith(('.mp3', '.wav')):
                found = True
                btn = Button(text=file, size_hint_y=None, height=40)
                btn.bind(on_press=self.play_song)
                song_layout.add_widget(btn)

        if not found:
            placeholder = Button(text="No songs were found", size_hint_y=None, height=40, disabled=True)
            song_layout.add_widget(placeholder)

        scroll.add_widget(song_layout)
        main_layout.add_widget(scroll)

        stop_btn = Button(text="Stop", size_hint_y=None, height=50)
        stop_btn.bind(on_press=self.stop_song)
        main_layout.add_widget(stop_btn)

        return main_layout

    def play_song(self, instance):
        song_path = os.path.join(MUSIC_FOLDER, instance.text)

        #stops any currently playing songs before starting another
        if self.sound:
            self.sound.stop()

        self.sound = SoundLoader.load(song_path)

        if self.sound:
            self.sound.play()
            self.label.text = f"Now Playing: {instance.text}"
        else:
            self.label.text = "Error loading songs"

    def stop_song(self, instance):
        if self.sound:
            self.sound.stop()
            self.label.text = "Stopped"


if __name__ == '__main__':
    app = MusicPlayerApp()
    app.run()