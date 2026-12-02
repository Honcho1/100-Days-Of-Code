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
exit_requested = False

while score < len(states):
    answer_state = screen.textinput(
        title=f"Guess the State ({score}/{len(states)})",
        prompt="What's another state's name? (Type 'Exit' to stop)",
    )
    if answer_state is None:
        break
    if answer_state.strip().lower() == "exit":
        exit_requested = True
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

missing_states = [state for state in states if state not in guessed_states]
with open("states-to-learn.csv", "w", newline="", encoding="utf-8") as output_file:
    csv_writer = csv.writer(output_file)
    csv_writer.writerow(["state"])
    csv_writer.writerows((state,) for state in missing_states)

if exit_requested:
    screen.bye()
else:
    screen.exitonclick()