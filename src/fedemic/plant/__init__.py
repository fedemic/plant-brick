import datetime
import os
import time

from arduino.app_utils import Logger

__version__ = "2.1.0"

logger = Logger(name="plant")

SUMMARY_EVERY = 5


class Plant:
    """Reminds you to water your plant, using the brick settings."""

    def __init__(self):
        self.name = os.getenv("PLANT_NAME", "Basil")
        self.days = os.getenv("WATER_EVERY_DAYS", "3")
        self.reminders = 0
        self.started_at = time.monotonic()
        logger.info(f"[plant {__version__}] Brick started, loaded as {__name__}")
        logger.info(f"[plant {__version__}] Settings: PLANT_NAME={self.name!r}, WATER_EVERY_DAYS={self.days!r}")
        if not self.days.isdigit() or int(self.days) == 0:
            logger.warning(f"[plant {__version__}] WATER_EVERY_DAYS should be a positive whole number, got {self.days!r}")
        print(f"Settings -> PLANT_NAME: {self.name} | WATER_EVERY_DAYS: {self.days}")

    def reminder(self):
        self.reminders += 1
        logger.info(f"[plant {__version__}] Reminder #{self.reminders} for {self.name}")
        if self.reminders % SUMMARY_EVERY == 0:
            uptime = int(time.monotonic() - self.started_at)
            logger.info(f"[plant {__version__}] Summary: {self.reminders} reminders in {uptime} s")
        if self.days.isdigit() and int(self.days) > 0:
            next_day = datetime.date.today() + datetime.timedelta(days=int(self.days))
            logger.info(f"[plant {__version__}] Next watering for {self.name}: {next_day.isoformat()}")
        message = f"🌱 Remember to water your {self.name} every {self.days} days!"
        logger.info(f"[plant {__version__}] Message sent: {message}")
        return message
