# Plant

Reminds you to water your plant. A test brick for the Arduino App Bricks registry.

## Overview

The brick reads the name of your plant and how often to water it from the brick settings, and builds a reminder message.

## Features

- Plant name and watering interval set from the App Lab brick settings
- No containers, no extra Python packages
- Logs the brick version at start and a counter for every reminder (since 1.1.0)
- Logs the settings at start, a warning when `WATER_EVERY_DAYS` is not a positive whole number, and a summary every 5 reminders (since 1.2.0)
- Logs the next watering date with every reminder (since 1.3.0)
- Logs the text of every reminder message (since 1.4.0)
- Imported as `fedemic.plant`, in the namespace layout of the registry (since 2.0.0)
- Logs the module name the brick is loaded as, at start (since 2.1.0)

## Prerequisites

None.

## Code example and usage

```python
from arduino.app_utils import App
from fedemic.plant import Plant

plant = Plant()
print(plant.reminder())

App.run()
```

## Configuration

| Variable | Description | Default |
| --- | --- | --- |
| `PLANT_NAME` | The name of your plant | `Basil` |
| `WATER_EVERY_DAYS` | How often to water it, in days | `3` |

## Methods

- `Plant()`: reads the settings.
- `reminder() -> str`: the reminder message.

## Errors

None.

## License

MIT
