import csv
import turtle

screen = turtle.Screen()
screen.title("U.S. States Game")
image = "blank_states_img.gif"
screen.addshape(image)

turtle.shape(image)

with open("50_states.csv", newline="") as states_file:
    states = {
        row["state"]: (int(row["x"]), int(row["y"]))
        for row in csv.DictReader(states_file)
    }

guessed_states = []
score = 0
writer = turtle.Turtle()
writer.hideturtle()
writer.penup()

while score < len(states):
    answer_state = screen.textinput(
        title=f"Guess the State ({score}/{len(states)})",
        prompt="What's another state's name? (Type 'Exit' to stop)",
    )
    if answer_state is None or answer_state.strip().lower() == "exit":
        break

    answer_state = answer_state.strip().title()
    if answer_state in states and answer_state not in guessed_states:
        guessed_states.append(answer_state)
        score += 1
        writer.goto(states[answer_state])
        writer.write(answer_state)
        screen.title(
            f"U.S. States Game - Score: {score}/{len(states)}"
        )




















screen.exitonclick()