import threading
import time
from pynput.mouse import Button, Controller
from pynput.keyboard import Key, KeyCode, Listener

DELAY = 120           # seconds between clicks (tweak if you want)
BUTTON = Button.left
TOGGLE_KEY = KeyCode.from_char('1')    # start/stop
EXIT_KEY = KeyCode.from_char('0')      # quit

mouse = Controller()

class AutoClicker(threading.Thread):
    def __init__(self, delay, button):
        super().__init__(daemon=True)
        self.delay = delay
        self.button = button
        self.running = False
        self.alive = True

    def run(self):
        while self.alive:
            if self.running:
                mouse.click(self.button)
                time.sleep(self.delay)
            else:
                time.sleep(0.05)


clicker = AutoClicker(DELAY, BUTTON)
clicker.start()


def on_press(key):
    if key == TOGGLE_KEY:
        clicker.running = not clicker.running
        print("Clicking" if clicker.running else "Paused")
    elif key == EXIT_KEY:
        clicker.alive = False
        return False  # stops the listener


print("1 = start/stop, 0 = quit")
with Listener(on_press=on_press) as listener:
    listener.join()