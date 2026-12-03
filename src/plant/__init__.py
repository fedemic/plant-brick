import os


class Plant:
    """Reminds you to water your plant, using the brick settings."""

    def __init__(self):
        self.name = os.getenv("PLANT_NAME", "Basil")
        self.days = os.getenv("WATER_EVERY_DAYS", "3")
        print(f"Settings -> PLANT_NAME: {self.name} | WATER_EVERY_DAYS: {self.days}")

    def reminder(self):
        return f"🌱 Remember to water your {self.name} every {self.days} days!"
