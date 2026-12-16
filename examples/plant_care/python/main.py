import time

from arduino.app_utils import App

from fedemic.plant import Plant

plant = Plant()


def loop():
    print(plant.reminder())
    time.sleep(5)


App.run(user_loop=loop)
