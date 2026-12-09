import os

from arduino.app_utils import Logger

__version__ = "1.1.0"

logger = Logger(name="plant")


class Plant:
    """Reminds you to water your plant, using the brick settings."""

    def __init__(self):
        self.name = os.getenv("PLANT_NAME", "Basil")
        self.days = os.getenv("WATER_EVERY_DAYS", "3")
        self.reminders = 0
        logger.info(f"[plant {__version__}] Brick started")
        print(f"Settings -> PLANT_NAME: {self.name} | WATER_EVERY_DAYS: {self.days}")

    def reminder(self):
        self.reminders += 1
        logger.info(f"[plant {__version__}] Reminder #{self.reminders} for {self.name}")
        return f"🌱 Remember to water your {self.name} every {self.days} days!"
