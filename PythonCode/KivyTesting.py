from kivy.app import App
from kivy.uix.button import Button
from kivy.core.window import Window


class MyApp(App):
    def build(self):
        # 1. Create the button
        self.button = Button(text="Press Me (or press 'Enter')")

        # 2. Bind the standard on_press event (for mouse clicks/touches)
        self.button.bind(on_press=self.on_button_click)

        # 3. Bind the global keyboard listener
        Window.bind(on_key_down=self.on_keyboard_down)

        return self.button

    def on_button_click(self, instance):
        """The core action you want to trigger."""
        print("Button was activated!")

    def on_keyboard_down(self, window, key, scancode, codepoint, modifiers):
        """Listens for specific key presses."""
        # '13' is the keycode for the Enter key
        if key == 13:
            # Trigger the button's behavior visually and functionally
            self.button.trigger_action()
            return True  # Consumes the key press so it doesn't propagate

        return False  # Lets other widgets handle different keys


if __name__ == "__main__":
    MyApp().run()
