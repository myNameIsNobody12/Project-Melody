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
from plyer import filechooser
import sqlite3  # WE NEED SQL
import tempfile  # The audios are blobs so we need to temporarily write them to mp3s so kivy is a happy camper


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
        self.music_folder_label = Label(text=f"Current Database: \n{App.get_running_app().db_path}",
                                        size_hint_y=None, height=50)
        self.settings_layout.add_widget(self.music_folder_label)

        # Initialize music folder button
        self.change_music_folder_btn = Button(text="Change Database", size_hint_y=None, height=50)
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
            App.get_running_app().folder = self.native_file_system_selector_path[0]
            self.music_folder_label.text = f"Current Database: \n{App.get_running_app().db_path}"
        else:
            pass

    def go_to_main_screen(self, instance=None):
        self.manager.transition.direction = "up"
        self.manager.current = "MusicPlayer"


# Primary app screen that handles playback and main features
class MusicPlayerScreen(Screen):
    def on_pre_enter(self, *largs):
        ''' Folder method, please disregard
        # Gets the music folder from the path and makes it local var that can be accessed by python
        #App.get_running_app().folder = "~/Music/"
        self.MUSIC_FOLDER = os.path.expanduser(App.get_running_app().folder)

        # Clears the layout to refresh text values and placements of widgets
        # Try/Except because on the first execution on run, these widgets will not exist yet
        try:
            self.song_layout.clear_widgets()
        except AttributeError:
            pass
        '''
        # Initialize layout of screen as a whole
        self.main_layout = BoxLayout(orientation="vertical", spacing=10, padding=10)

        # Initialize sound loader
        self.sound = None

        # Parent layout of screen
        self.main_layout = BoxLayout(orientation="vertical", spacing=10, padding=10)

        # Initialize settings button
        self.settings_btn = Button(text="Settings", size_hint_y=None, height=50)
        self.settings_btn.bind(on_release=self.open_settings_screen)
        self.main_layout.add_widget(self.settings_btn)

        # Initialize info label
        self.info_label = Label(text="Select a Song", size_hint_y=None, height=50)
        self.main_layout.add_widget(self.info_label)

        # Initialize music scrollbox widget
        self.songs_scroll = ScrollView(size_hint=(1, 0.7))
        self.song_layout = GridLayout(cols=2, spacing=5, size_hint_y=None)
        self.song_layout.bind(minimum_height=self.song_layout.setter('height'))
        ''' Folder method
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
        '''
        db_path = App.get_running_app().db_path

        self.songs = []
        # get the songs
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            # songlist is a view of song with everything in it, so upon a failure if we add to songlist, we still are functional
            cursor.execute("""
                SELECT SongName, Artist, Audio
                FROM SongList
                ORDER BY SongName
            """)
            # loaded everything from songlist into self
            self.songs = cursor.fetchall()
            cursor.close()
            conn.close()
        # if the database doesn't work properly, fail
        except sqlite3.Error as e:
            print(f"Database error: {e}")

        if self.songs:
            # for each song we have, mmake a button for it
            for song in self.songs:
                song_name = song[0]
                artist = song[1]
                btn = Button(
                    text=f"{song_name} - {artist}",
                    size_hint_y=None,
                    height=40
                )
                btn.bind(
                    on_press=lambda instance, s=song:
                    self.play_new_song(instance, s)
                )

                self.song_layout.add_widget(btn)

        else:
            # if we don't have the database, we don't die, we have a button
            placeholder = Button(
                text="No songs were found",
                size_hint_y=None,
                height=40,
                disabled=True
            )

            self.song_layout.add_widget(placeholder)
        # After all the songs are loaded, the scroll widget is added to the parent layout
        self.songs_scroll.add_widget(self.song_layout)
        self.main_layout.add_widget(self.songs_scroll)

        # Initialize stop button
        stop_btn = Button(text="Stop", size_hint_y=None, height=50)
        stop_btn.bind(on_press=self.stop_song)
        self.main_layout.add_widget(stop_btn)

        # Adds the parent layout to the screen
        self.add_widget(self.main_layout)

    def open_settings_screen(self, instance):
        # Stop the audio that is currently playing and transition to settings screen
        self.stop_song(self.sound)
        self.manager.transition.direction = "down"
        self.manager.current = "Settings"

    def play_new_song(self, instance, song):
        ''' OS file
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
            self.info_label.text = "Error loading song"
        '''
        # Get the songs data from song
        song_name, artist, audio_data = song
        try:
            # Stop currently playing music
            if self.sound:
                self.sound.stop()
                self.sound = None
            # Cancel previous playback checking event
            if hasattr(self, 'check_event') and self.check_event:
                self.check_event.cancel()
                self.check_event = None
            # Remove previous temporary audio file
            self.cleanup_temp_audio()
            # Check that audio actually exists
            if not audio_data:
                self.info_label.text = "No audio data found"
                return
            # Convert SQLite BLOB into bytes
            audio_data = bytes(audio_data)
            # Create temporary audio file
            temp_file = tempfile.NamedTemporaryFile(
                suffix=".mp3",
                delete=False
            )
            #loading the temporary file
            temp_file.write(audio_data)
            temp_file.close()

            self.temp_audio_path = temp_file.name

            # Load audio into Kivy
            self.sound = SoundLoader.load(self.temp_audio_path)

            if self.sound:
                self.sound.play()

                self.info_label.text = (
                    f"Now Playing: {song_name} - {artist}"
                )

                self.check_event = Clock.schedule_interval(
                    self.check_playback, 0.1
                )

            else:
                self.info_label.text = "Error loading song"
                self.cleanup_temp_audio()

        except Exception as e:
            print(f"Playback error: {e}")
            self.info_label.text = f"Playback error: {e}"
            self.cleanup_temp_audio()
    # Update info label when audio finishes naturally
    def cleanup_temp_audio(self): #we use this to stop temp files from accumulating.

        if hasattr(self, 'temp_audio_path'):

            if os.path.exists(self.temp_audio_path):
                os.remove(self.temp_audio_path) #we made an audio file on the computer locally, if we are gonna stop it we need to remove the bad file

            self.temp_audio_path = None

    def check_playback(self, dt):
        '''
        try:
            if self.sound.state == 'stop':
                self.info_label.text = "Select a Song"
                return False
        except:
            pass
        '''
        try:
            if self.sound and self.sound.state == 'stop':
                self.info_label.text = "Select a Song"
                self.cleanup_temp_audio()
                return False
        except:
            pass

    def stop_song(self, instance):
        # If there is audio loaded in the sound loader, stop it, and update the info label
        if self.sound:
            self.sound.stop()
            # self.info_label.text = "Stopped"

    def PlayPauseButton(Button):
        def __init__(self, **kwargs):
            super().__init__(**kwargs)
            self.text = "Play"
            self.sound = None
            self.is_playing = False

        def on_press(self):
            if self.sound:
                self.sound = SoundLoader.load(self.temp_audio_path)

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
    ''' this is for folder search, not sql like we plan :)
    folder = StringProperty("")
    folder = "~/Music/"

    def build(self):
        sm = ScreenManager()
        sm.add_widget(MusicPlayerScreen(name='MusicPlayer'))
        sm.add_widget(SettingsScreen(name='Settings'))


        return sm
    '''
    # welcome to database land
    # WE WILL NEED TO FIND A WAY TO HAVE A UNIFORM FILE PATH SO IT WORKS FOR EVERYONE
    # This is a file path directly to my sqlite database, it will not work for anyone else
    # likely we will have it in the folder w/ everything else
    db_path = StringProperty(r"C:/Users/jorda/AppData/Roaming/DBeaverData/workspace6/MelodySampleIdea/Scripts/Melody")

    def build(self):
        sm = ScreenManager()
        sm.add_widget(MusicPlayerScreen(name='MusicPlayer'))
        sm.add_widget(SettingsScreen(name='Settings'))

        return sm


if __name__ == '__main__':
    MainApp().run()
