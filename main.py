from pyscript import document, display
import numpy as np

# Suppress matplotlib font logs
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)

import matplotlib.pyplot as plt
# days of the week
days = ["Mon", "Tue", "Wed", "Thu", "Fri"]

# store absences for each day
absences_data = {day: 0 for day in days}


def add_data(event):
    try:
        # get selected day
        day = document.getElementById("day").value

        # get number input
        value = int(document.getElementById("absences").value)

        # no negative numbers allowed
        if value < 0:
            raise ValueError

        # save data
        absences_data[day] = value

        # update graph
        update_graph()

    except:
        # error message if input is wrong
        document.getElementById("output").innerHTML = "Enter a valid number!"


def update_graph():
    # clear old graph
    plt.clf()

    # get values in order of days
    values = [absences_data[d] for d in days]

    # make graph
    plt.figure(figsize=(6,4))
    plt.plot(days, values, marker='o', linewidth=2, color="#fd8c99")

    # labels
    plt.title("Weekly Attendance (Absences)")
    plt.xlabel("Day")
    plt.ylabel("Number of Absences")

    # grid lines
    plt.grid(True)

    # show graph on page
    display(plt, target="output", append=False)

def reset_data(event):
    # reset all values to 0
    for day in days:
        absences_data[day] = 0

    # clear input box
    document.getElementById("absences").value = ""

    # clear graph output area
    output_div = document.getElementById("output")
    output_div.innerHTML = ""

    # close matplotlib figure (important)
    plt.close('all')