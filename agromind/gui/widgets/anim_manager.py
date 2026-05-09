"""Animation scheduler for Canvas widgets."""
import time

class AnimationScheduler:
    def __init__(self, widget):
        self.widget = widget
        self._jobs = []

    def animate(self, duration_ms, callback, easing='ease_out_cubic'):
        start = time.time()
        def step():
            elapsed = (time.time() - start) * 1000
            t = min(1.0, elapsed / duration_ms)
            if easing == 'ease_out_cubic':
                t = 1 - pow(1 - t, 3)
            callback(t)
            if t < 1.0:
                self.widget.after(16, step)
        self.widget.after(16, step)

    def after(self, delay_ms, callback):
        self.widget.after(delay_ms, callback)
