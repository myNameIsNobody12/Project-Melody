from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.core.audio import SoundLoader


class AudioApp(App):
    def build(self):
        # 1. Create a layout and a button
        layout = BoxLayout(orientation='vertical', padding=20)
        btn = Button(text="Play Audio", size_hint=(1, 0.2))

        # 2. Bind the button press to our playback function
        btn.bind(on_press=self.play_audio)

        layout.add_widget(btn)
        return layout

    def play_audio(self, instance):
        # 3. Load the audio file (Ensure 'mysound.mp3' is in your project folder)
        sound = SoundLoader.load('mysound.mp3')

        # 4. Check if the file loaded successfully before playing
        if sound:
            print(f"Playing sound. Length: {sound.length} seconds")
            sound.play()
        else:
            print("Error: Could not load the audio file.")


if __name__ == '__main__':
    AudioApp().run()