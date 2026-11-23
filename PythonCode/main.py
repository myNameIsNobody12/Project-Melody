import os
from kivymd.app import MDApp
from kivy.properties import StringProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivymd.uix.relativelayout import MDRelativeLayout
from kivymd.uix.button import MDIconButton
from kivy.uix.label import Label
from kivy.core.audio import SoundLoader
from kivy.clock import Clock
from kivy.uix.textinput import TextInput
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window
from plyer import filechooser
from collections import deque



# App screen that handles getting the file path from the user
class SettingsScreen(Screen):
    # def on_pre_enter(self, *largs):
    # is a kivy method similar to
    # def __init__(self, **kwargs):
    # but runs right before a screen is transitioned into view
    def on_pre_enter(self, *largs):
        # Parent layout of screen
        self.main_layout = BoxLayout(orientation="vertical", spacing=10, padding=10)

        # Clears the layout to refresh text values and placements of widgets
        # Try/Except because on the first execution on run, these widgets will not exist yet
        try:
            self.settings_layout.clear_widgets()
        except AttributeError:
            pass

        # Initialize scroll box for settings options
        self.settings_scroll = ScrollView(size_hint=(1, 0.7))
        self.settings_layout = GridLayout(cols=2, spacing=5, size_hint_y=None)
        self.settings_layout.bind(minimum_height=self.settings_layout.setter('height'))

        # Initialize music folder label
        self.music_folder_label = Label(text=f"Current Music Folder: \n{MDApp.get_running_app().folder}", size_hint_y=None, height=50)
        self.settings_layout.add_widget(self.music_folder_label)

        # Initialize music folder button
        self.change_music_folder_btn = Button(text="Change Music Folder", size_hint_y=None, height=50)
        self.change_music_folder_btn.bind(on_release=self.system_native_file_selector)
        self.settings_layout.add_widget(self.change_music_folder_btn)

        # Add new settings options before adding scroll box to main layout

        # Add scroll box to main screen layout
        self.settings_scroll.add_widget(self.settings_layout)
        self.main_layout.add_widget(self.settings_scroll)

        # Initialize close settings button and place it after scroll box
        self.close_settings_btn = Button(text="Close", size_hint_y=None, height=50)
        self.close_settings_btn.bind(on_release=self.go_to_main_screen)
        self.main_layout.add_widget(self.close_settings_btn)

        # Add main layout to screen
        self.add_widget(self.main_layout)

    # Plyer gets native file selector from os and lets user change the folder path
    def system_native_file_selector(self, instance):
        self.native_file_system_selector_path = filechooser.choose_dir()
        if self.native_file_system_selector_path:
            MDApp.get_running_app().folder = self.native_file_system_selector_path[0]
            self.music_folder_label.text = f"Current Music Folder: \n{MDApp.get_running_app().folder}"
        else: pass

    def go_to_main_screen(self, instance=None):
        self.manager.transition.direction = "up"
        self.manager.current = "MusicPlayer"



# Primary app screen that handles playback and main features
class MusicPlayerScreen(Screen):
    def on_pre_enter(self, *largs):
        # Gets the music folder from the path and makes it local var that can be accessed by python
        #App.get_running_app().folder = "~/Music/"
        self.MUSIC_FOLDER = os.path.expanduser(MDApp.get_running_app().folder)

        # Clears the layout to refresh text values and placements of widgets
        # Try/Except because on the first execution on run, these widgets will not exist yet
        try:
            self.song_layout.clear_widgets()
        except AttributeError:
            pass

        # Initialize layout of screen as a whole
        self.main_layout = BoxLayout(orientation="vertical", spacing=10, padding=10)

        self.controls_layout = BoxLayout(
            orientation = "horizontal",
            spacing = 20,
            size_hint = (1, None),
            height = 60
        )


        # Initialize sound loader
        self.queue = deque()
        self.current_sound = None
        self.is_manually_stopped = False

        # Initialize settings button
        self.settings_btn = Button(text="Settings", size_hint_y=None, height=50)
        self.settings_btn.bind(on_release=self.open_settings_screen)
        self.main_layout.add_widget(self.settings_btn)

        # Initialize info label
        self.info_label = Label(text="", size_hint_y=None, height=50)
        self.main_layout.add_widget(self.info_label)

        # Initialize music scrollbox widget
        self.songs_scroll = ScrollView(size_hint=(1, 0.7))
        self.song_layout = GridLayout(cols=2, spacing=5, size_hint_y=None)
        self.song_layout.bind(minimum_height=self.song_layout.setter('height'))

        # Verify that the file path exists and contains audio files, then make a button for each song
        found = False
        if os.path.exists(self.MUSIC_FOLDER):
            # Music folder exists, search for music files
            for file in os.listdir(self.MUSIC_FOLDER):
                if file.lower().endswith(('.mp3', '.wav')):
                    # Music is found, populate scroll box with buttons
                    found = True
                    btn = Button(text=file, size_hint_y=None, height=40)
                    btn.bind(on_press=self.play_new_song)
                    self.song_layout.add_widget(btn)


        if not found:
            # Folder exists, but contains no available audio files
            placeholder = Button(text="No songs were found", size_hint_y=None, height=40, disabled=True)
            self.song_layout.add_widget(placeholder)

        # After all the songs are loaded, the scroll widget is added to the parent layout
        self.songs_scroll.add_widget(self.song_layout)
        self.main_layout.add_widget(self.songs_scroll)


        # Initialize playback buttons
        self.playback_buttons_layout = GridLayout(cols=3, spacing=5, size_hint_y=None)

        play_btn = Button(text="Play", size_hint_y=None, height=50)
        play_btn.bind(on_press=self.start_demo_queue)
        self.playback_buttons_layout.add_widget(play_btn)

        skip_btn = Button(text="Skip Track", size_hint_y=None, height=50)
        skip_btn.bind(on_press=self.skip_track)
        self.playback_buttons_layout.add_widget(skip_btn)

        stop_btn = Button(text="Stop & Clear", size_hint_y=None, height=50)
        stop_btn.bind(on_press=self.stop_all)
        self.playback_buttons_layout.add_widget(stop_btn)


        # Adds the parent layout to the screen
        self.main_layout.add_widget(self.playback_buttons_layout)
        self.add_widget(self.main_layout)

        self.info_label.text = f"Select a Song"

    def add_to_queue(self, file_paths):
        # Add one or more audio file paths to the queue.
        self.queue.extend(file_paths)
        # Start playing immediately if nothing is currently active
        if not self.current_sound or self.current_sound.state == "stop":
            self.play_next()

    def play_next(self, *args):
        # Pop the next track from the queue and play it.
        # Ignore the on_stop trigger if the user manually cleared the queue
        if self.is_manually_stopped:
            self.is_manually_stopped = False
            return

        # Clean up the previous sound to free memory
        if self.current_sound:
            self.current_sound.unbind(on_stop=self.play_next)
            self.current_sound.unload()
            self.current_sound = None

        if not self.queue:
            print("Queue finished.")
            return

        next_file = self.queue.popleft()
        self.current_sound = SoundLoader.load(next_file)
        self.info_label.text = f"Now Playing: {next_file}"

        if self.current_sound:
            # Trigger play_next automatically when this track finishes
            self.current_sound.bind(on_stop=self.play_next)
            self.current_sound.play()
        else:
            print(f"Failed to load: {next_file}")
            self.play_next()

    def skip_track(self, *args):
        # Calling stop() ends the current_sound, which advances to the next track
        if self.current_sound and self.current_sound.state == "play":
            self.current_sound.stop()

    def stop_all(self, *args):
        # Clear the queue and stop playback without advancing.
        self.info_label.text = f"Select a Song"
        self.queue.clear()
        if self.current_sound and self.current_sound.state == "play":
            self.is_manually_stopped = True
            self.current_sound.stop()
            self.current_sound.unload()
            self.current_sound = None

    def start_demo_queue(self, *args):
        #self.add_to_queue(["track1.mp3", "track2.wav", "track3.ogg"])
        for song_file in os.listdir(self.MUSIC_FOLDER):
            if song_file.lower().endswith(('.mp3', '.wav')):
                #print(self.MUSIC_FOLDER)
                #print(song_file)
                #print(os.path.join(self.MUSIC_FOLDER, song_file))
                self.add_to_queue([os.path.join(self.MUSIC_FOLDER, song_file)])












    def open_settings_screen(self, instance):
        # Stop the audio that is currently playing and transition to settings screen
        self.stop_all()
        self.manager.transition.direction = "down"
        self.manager.current = "Settings"

    def play_new_song(self, instance):
        # Finds the file path of the song queued to play
        song_path = os.path.join(self.MUSIC_FOLDER, instance.text)

        # Stops any currently playing songs before starting another
        if self.current_sound:
            self.current_sound.stop()

        # Loads the song into the sound loader
        self.current_sound = SoundLoader.load(song_path)
        self.check_event = None

        if self.current_sound:
            # The file contains audio, play the audio, and update the info label
            self.current_sound.play()
            self.info_label.text = f"Now Playing: {instance.text}"
            # Check for when audio finishes naturally rather than manual stopping
            self.check_event = Clock.schedule_interval(self.check_playback, 0.01)
        else:
            # The file ran into an error, print a message to console
            self.info_label.text = "Error loading song"

    # Update info label when audio finishes naturally
    def check_playback(self, dt):
        try:
            if self.current_sound.state == 'stop':
                self.info_label.text = "Select a Song"
                return False
        except :
            pass

    def stop_song(self, instance):
        # If there is audio loaded in the sound loader, stop it, and update the info label
        if self.current_sound:
            self.current_sound.stop()
            #self.info_label.text = "Stopped"

    def play_pause(self, instance):
        #Initial play: No sound is loaded.
        if not self.sound:
            self.sound = SoundLoader.load(os.path.join(self.MUSIC_FOLDER, "song.mp3"))  
            if self.sound:
                self.sound.play()
                self.is_playing = True
            return
        # Pause sound is currently playing
        if self.is_playing:
            self.pause_pos = self.sound.get_pos()
            self.sound.stop()
            self.is_playing = False
        # Resumes sound that was paused and continues playing where left off.
        else:
            self.sound.play()
            Clock.schedule_once(self.do_seek, 0.1)
            self.is_playing = True
    def PlayPauseButton(Button):
        def __init__(self, **kwargs):
            super().__init__(**kwargs)
            self.text = "Play"
            self.current_sound = None
            self.is_playing = False

        def on_press(self):
            if self.current_sound:
                self.current_sound = SoundLoader.load(self.MUSIC_FOLDER)

            if self.is_playing:
                self.current_sound.stop()
                self.text = "Pause"
                self.is_playing = True
            else:
                self.current_sound.play()
                self.text = "Play"
                self.is_playing = False
    '''
    def skip_track(self):
            if self.playlist:
                return
            self.current_index = (self.current_index + 1) % len(self.playlist)
            self.load_track()
    '''
    def previous_track(self):
        if self.playlist:
            return
        self.current_index = (self.current_index - 1) % len(self.playlist)
        self.load_track()

class MainApp(MDApp):
    folder = StringProperty("")
    folder = "~/Music/"

    def build(self):
        sm = ScreenManager()
        sm.add_widget(MusicPlayerScreen(name='MusicPlayer'))
        sm.add_widget(SettingsScreen(name='Settings'))


        return sm
    


if __name__ == '__main__':
    MainApp().run()
