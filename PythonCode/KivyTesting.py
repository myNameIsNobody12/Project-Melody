from kivy.app import App
from kivy.uix.togglebutton import ToggleButton


class TFlipFlopApp(App):

  def build(self):
    # A toggle button acts like a T-flip-flop / toggle switch
    btn = ToggleButton(text='T-FlipFlop: OFF', font_size=32)
    btn.bind(state=self.on_state_change)
    return btn

  def on_state_change(self, widget, value):
    if value == 'down':
      widget.text = 'T-FlipFlop: ON'
      # Add your 'ON' logic here
    else:
      widget.text = 'T-FlipFlop: OFF'
      # Add your 'OFF' logic here


if __name__ == '__main__':
  TFlipFlopApp().run()
