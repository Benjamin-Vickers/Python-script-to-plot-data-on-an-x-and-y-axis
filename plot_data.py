import csv
import matplotlib.pyplot as plt

#test csv file
viral_data = "testing.csv"

def read_data():
    """Read the file and organize into lists"""
    x = []
    y = []

    with open("testing.csv") as my_data:
        data = csv.reader(my_data)
        count = 0
        for row in data:
            count += 1
            if count == 1:
                # incase i have problems with the file
                x.append(row[0][3:])
                y.append(row[1][3:])
            else:
                x.append(row[0])
                y.append(row[1])
    return (x, y)
x_y_data = read_data()


def plotting(x_y_data):
    """Plotting and labeling the file"""
    plt.plot(x_y_data[0], x_y_data[1])
    plt.title("X and Y columns plotted using matplotlib.")
    plt.xlabel("X - Axis")
    plt.ylabel("Y - Axis")
    plt.show()
plotting(x_y_data)



