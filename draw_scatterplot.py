# DOC: https://matplotlib.org/stable/index.html
# Prerequisite: pip install matplotlib

import matplotlib.pyplot as plt

def draw_scatterplot(x_values, y_values):

    plt.scatter(x_values, y_values, s=20)

    plt.title("Scatter Plot")

    plt.xlabel("x values")

    plt.ylabel("y values")

    plt.show()

# draw_scatterplot(20, 20) ## One dot
# draw_scatterplot(20, 10) ## One dot
draw_scatterplot([20, 20], [20, 10]) ## Two dots