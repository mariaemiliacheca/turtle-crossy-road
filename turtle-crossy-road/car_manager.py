from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10

#TODO: Generate random cars and move them across the screen
class CarManager:
    def __init__(self):
        self.cars = []
        self.add_car()

    def add_car(self):
        car = Turtle("square")
        car.penup()
        car.shapesize(stretch_len=2, stretch_wid=1)
        car.color(random.choice(COLORS))
        car.goto(280, random.randint(-250, 250))
        self.cars.append(car)

    def level_up(self):
        for car in self.cars:
            car.clear()
        self.cars.clear()
        global MOVE_INCREMENT
        MOVE_INCREMENT = 1.5

    def move(self):
        for car in self.cars:
            new_x = car.xcor() - MOVE_INCREMENT
            car.goto(new_x, car.ycor())

            #TODO: remove car after it reaches the edge
            # if new_x > 280:
            #     print(f"size of cars: {len(self.cars)}")
            #     self.cars.remove(car)
            #     print(f"size of cars after removal: {len(self.cars)}")

