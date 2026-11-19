from collections import deque
from kivy.app import App
from kivy.core.audio import SoundLoader
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button


class AudioQueuePlayer(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", **kwargs)
        self.queue = deque()
        self.current_sound = None
        self.is_manually_stopped = False

        # UI Controls
        play_btn = Button(text="Start Queue")
        play_btn.bind(on_press=self.start_demo_queue)

        skip_btn = Button(text="Skip Track")
        skip_btn.bind(on_press=self.skip_track)

        stop_btn = Button(text="Stop & Clear")
        stop_btn.bind(on_press=self.stop_all)

        self.add_widget(play_btn)
        self.add_widget(skip_btn)
        self.add_widget(stop_btn)

    def add_to_queue(self, file_paths):
        """Add one or more audio file paths to the queue."""
        self.queue.extend(file_paths)
        # Start playing immediately if nothing is currently active
        if not self.current_sound or self.current_sound.state == "stop":
            self.play_next()

    def play_next(self, *args):
        """Pop the next track from the queue and play it."""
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

        if self.current_sound:
            # Trigger play_next automatically when this track finishes
            self.current_sound.bind(on_stop=self.play_next)
            self.current_sound.play()
        else:
            print(f"Failed to load: {next_file}")
            self.play_next()

    def skip_track(self, *args):
        """Calling stop() fires on_stop, which advances to the next track."""
        if self.current_sound and self.current_sound.state == "play":
            self.current_sound.stop()

    def stop_all(self, *args):
        """Clear the queue and halt playback without advancing."""
        self.queue.clear()
        if self.current_sound and self.current_sound.state == "play":
            self.is_manually_stopped = True
            self.current_sound.stop()
            self.current_sound.unload()
            self.current_sound = None

    def start_demo_queue(self, *args):
        self.add_to_queue(["track1.mp3", "track2.wav", "track3.ogg"])


class QueueApp(App):
    def build(self):
        return AudioQueuePlayer()


if __name__ == "__main__":
    QueueApp().run()
