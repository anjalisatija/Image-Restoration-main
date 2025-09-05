import random

def get_sensor_data():
    return {
        "light": random.uniform(0, 100),
        "temperature": random.uniform(-10, 40),
        "humidity": random.uniform(0, 100)
    }
