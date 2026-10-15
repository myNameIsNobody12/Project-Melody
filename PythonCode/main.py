import os
from kivy.app import App
from kivy.properties import StringProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.audio import SoundLoader
from kivy.clock import Clock
from kivy.uix.textinput import TextInput
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window



class FilePathInputApp(Screen):
    def on_pre_enter(self, *largs):
        main_layout = BoxLayout(orientation="vertical", spacing=10, padding=10)

        self.label = Label(text="Input folder path", size_hint_y=None, height=50)
        main_layout.add_widget(self.label)

        self.text_input = TextInput(hint_text="~/Music/", size_hint_y=None, height=50, multiline=False)
        main_layout.add_widget(self.text_input)

        self.submit_btn = Button(text="Submit", size_hint_y=None, height=50)
        self.submit_btn.bind(on_release=self.update_folder_path)
        Window.bind(on_key_down=self.on_key_down)
        main_layout.add_widget(self.submit_btn)

        self.add_widget(main_layout)

    def update_folder_path(self, instance):
        if self.text_input.text == "":
            App.get_running_app().folder = "~/Music/"
        else:
            App.get_running_app().folder = self.text_input.text
        self.next_screen()

    def on_key_down(self, window, key, scancode, codepoint, modifiers):
        if key == 13:
            self.submit_btn.trigger_action()
            return True
        return False


    def next_screen(self):
        self.manager.transition.direction = "up"
        self.manager.current = "second"



class MusicPlayerApp(Screen):
    def on_pre_enter(self, *largs):

        self.MUSIC_FOLDER = os.path.expanduser(App.get_running_app().folder)

        # Initialize sound loader
        self.sound = None

        # Parent layout of app
        main_layout = BoxLayout(orientation="vertical", spacing=10, padding=10)

        # Initialize info label
        self.info_label = Label(text="Select a Song", size_hint_y=None, height=50)
        main_layout.add_widget(self.info_label)

        # Initialize music scrollbox widget
        scroll = ScrollView(size_hint=(1, 0.7))
        song_layout = GridLayout(cols=2, spacing=5, size_hint_y=None)
        song_layout.bind(minimum_height=song_layout.setter('height'))

        found = False

        if os.path.exists(self.MUSIC_FOLDER):
            # Music folder exists, search for music files
            for file in os.listdir(self.MUSIC_FOLDER):
                if file.lower().endswith(('.mp3', '.wav')):
                    # Music is found, populate button widgets
                    found = True
                    btn = Button(text=file, size_hint_y=None, height=40)
                    btn.bind(on_press=self.play_new_song)
                    song_layout.add_widget(btn)

        if not found:
            # Music folder exists, but contains no available music files
            placeholder = Button(text="No songs were found", size_hint_y=None, height=40, disabled=True)
            song_layout.add_widget(placeholder)

        # After all the songs are loaded, the scroll widget is added to the parent layout
        scroll.add_widget(song_layout)
        main_layout.add_widget(scroll)

        # Initialize stop button
        stop_btn = Button(text="Stop", size_hint_y=None, height=50)
        stop_btn.bind(on_press=self.stop_song)
        main_layout.add_widget(stop_btn)

        # Adds the parent layout to the screen
        self.add_widget(main_layout)

    def play_new_song(self, instance):
        # Finds the file path of the song queued to play
        song_path = os.path.join(self.MUSIC_FOLDER, instance.text)

        # Stops any currently playing songs before starting another
        if self.sound:
            self.sound.stop()

        # Loads the song into the sound loader
        self.sound = SoundLoader.load(song_path)
        self.check_event = None

        if self.sound:
            # The file contains audio, play the audio, and update the info label
            self.sound.play()
            self.info_label.text = f"Now Playing: {instance.text}"
            # Check for when audio finishes naturally rather than manual stopping
            self.check_event = Clock.schedule_interval(self.check_playback, 0.01)
        else:
            # The file ran into an error, print a message to console
            self.info_label.text = "Error loading songs"

    # Update info label when audio finishes naturally
    def check_playback(self, dt):
        if self.sound.state == 'stop':
            self.info_label.text = "Stopped"
            return False

    def stop_song(self, instance):
        # If there is audio loaded in the sound loader, stop it, and update the info label
        if self.sound:
            self.sound.stop()
            self.info_label.text = "Stopped"

    def PlayPauseButton(Button):
        def __init__(self, **kwargs):
            super().__init__(**kwargs)
            self.text = "Play"
            self.sound = None
            self.is_playing = False

        def on_press(self):
            if self.sound:
                self.sound = SoundLoader.load(MUSIC_FOLDER)

            if self.is_playing:
                self.sound.stop()
                self.text = "Pause"
                self.is_playing = True
            else:
                self.sound.play()
                self.text = "Play"
                self.is_playing = False
    def skip_track(self):
            if self.playlist:
                return
            self.current_index = (self.current_index + 1) % len(self.playlist)
            self.load_track()
    def previous_track(self):
        if self.playlist:
            return
        self.current_index = (self.current_index - 1) % len(self.playlist)
        self.load_track()



class MainApp(App):
    folder = StringProperty("")

    def build(self):
        sm = ScreenManager()
        sm.add_widget(FilePathInputApp(name='first'))
        sm.add_widget(MusicPlayerApp(name='second'))
        return sm



if __name__ == '__main__':
    MainApp().run()
