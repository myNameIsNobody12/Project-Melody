from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.lang import Builder

# Define the presentation and layouts in KV Lang
Builder.load_string("""
<WindowManager>:
    FirstScreen:
    SecondScreen:

<FirstScreen>:
    name: "first"
    BoxLayout:
        orientation: "vertical"
        Label:
            text: "This is the First Screen"
        Button:
            text: "Go to Next Screen"
            on_release: 
                root.manager.current = "second"
                root.manager.transition.direction = "left"

<SecondScreen>:
    name: "second"
    BoxLayout:
        orientation: "vertical"
        Label:
            text: "Welcome to the Second Screen!"
        Button:
            text: "Go Back"
            on_release: 
                root.manager.current = "first"
                root.manager.transition.direction = "right"
""")

# Define Screen classes
class FirstScreen(Screen):
    pass

class SecondScreen(Screen):
    pass

class WindowManager(ScreenManager):
    pass

class MyApp(App):
    def build(self):
        return WindowManager()

if __name__ == "__main__":
    MyApp().run()




    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        MUSIC_FOLDER = os.path.expanduser("~/Downloads")

        main_layout = BoxLayout(orientation="vertical", spacing=10, padding=10)

        self.label = Label(text="Input folder path (Default: \"~/Music/\")", size_hint_y=None, height=50)
        main_layout.add_widget(self.label)

        self.text_input = TextInput(hint_text="~/Music/", size_hint_y=None, height=50, multiline=False)
        main_layout.add_widget(self.text_input)

        submit_btn = Button(text="Submit", size_hint_y=None, height=50)
        submit_btn.bind(on_release=self.save_file_path_input(MUSIC_FOLDER))
        main_layout.add_widget(submit_btn)

        self.add_widget(main_layout)



    def save_file_path_input(self, instance):
        new_file_path = self.text_input.text
        self.MUSIC_FOLDER = os.path.expanduser(new_file_path)

        self.manager.transition.direction = "up"
        self.manager.current = "second"