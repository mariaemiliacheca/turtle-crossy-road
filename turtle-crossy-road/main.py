import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.title("Turtle Crossing")
screen.tracer(0)

turtle = Player()

#TODO: control turtle to move forward
screen.listen()
screen.onkey(turtle.move, "Up")

car_manager = CarManager()
scoreboard = Scoreboard()


game_is_on = True
iteration = 1
while game_is_on:
    time.sleep(0.1)
    screen.update()
    if iteration % 6 == 0:
        car_manager.add_car()

    car_manager.move()

    #TODO: When player hits a car, Game Over
    for car in car_manager.cars:

        if turtle.distance(car) < 20:
            scoreboard.game_over()
            game_is_on = False

    # TODO: When player hits the top edge, reset position and level up. Car speed increases
    if turtle.ycor() > 280:
        turtle.reset()
        scoreboard.level_up()
        car_manager.level_up()
        iteration = 0

    iteration += 1


screen.exitonclick()



