class SquatCounter:
    """Count one descent only after observing an extended knee."""

    def __init__(self):
        self.armed = False
        self.count = 0

    def update(self, angle):
        if angle > 169:
            self.armed = True
        elif angle <= 90 and self.armed:
            self.count += 1
            self.armed = False
        return self.count
