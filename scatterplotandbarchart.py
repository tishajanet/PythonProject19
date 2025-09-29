import sys
import pandas as pd
import matplotlib.pyplot as plt

def main():
    ghana = pd.read_csv("ghana_cocoa.csv")
    ivory = pd.read_csv("ivory_cocoa.csv")

#scatter plot for Ghana
    plt.scatter(ghana["Year"], ghana["Yield"])
    plt.title("Ghana: Yield against Year")
    plt.xlabel("Year")
    plt.ylabel("Yield")
    plt.grid(True)
    plt.show()

#scatter plot for ivory coast
    plt.scatter(ivory["Year"], ivory["Yield"])
    plt.title("Ivory Coast: Yield against Year")
    plt.xlabel("Year")
    plt.ylabel("Yield")
    plt.grid(True)
    plt.show()

# bar chart for ghana
    plt.bar(ghana["Year"], ghana["Area harvested"])
    plt.title("Ghana: Area Harvested by Year")
    plt.xlabel("Year")
    plt.ylabel("Area Harvested")
    plt.show()

#bar chart for ivory coast
    plt.bar(ivory["Year"], ivory["Area harvested"])
    plt.title("Ivory Coast: Area Harvested by Year")
    plt.xlabel("Year")
    plt.ylabel("Area Harvested")
    plt.show()
    return 0
if __name__ == "__main__":
    sys.exit(main())
