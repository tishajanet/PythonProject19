import sys
import pandas as pd
import matplotlib.pyplot as plt

def plot(ghana, ivory):
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))

    #Ghana
    axes[0, 0].scatter(ghana["Year"], ghana["Yield"])
    axes[0, 0].set_title("Ghana: Yield by Year")
    axes[0, 0].set_xlabel("Year")
    axes[0, 0].set_ylabel("Yield")

    #Ivory Coast
    axes[0, 1].scatter(ivory["Year"], ivory["Yield"])
    axes[0, 1].set_title("Ivory Coast: Yield by Year")
    axes[0, 1].set_xlabel("Year")
    axes[0, 1].set_ylabel("Yield")

    #Ghana
    axes[1, 0].bar(ghana["Year"], ghana["Area harvested"])
    axes[1, 0].set_title("Ghana: Area harvested by Year")
    axes[1, 0].set_xlabel("Year")
    axes[1, 0].set_ylabel("Area harvested")

    #Ivory Coast
    axes[1, 1].bar(ivory["Year"], ivory["Area harvested"])
    axes[1, 1].set_title("Ivory Coast: Area harvested by Year")
    axes[1, 1].set_xlabel("Year")
    axes[1, 1].set_ylabel("Area harvested")

    plt.tight_layout()
    plt.savefig("cocoa_analysis.pdf")
    print("pdf image")
    plt.show()


def main():
    df = pd.read_csv("FAOSTAT_data_7-23-2022.csv")

    #Ghana
    ghana = df[(df["Area"] == "Ghana") &
               (df["Element"].isin(["Area harvested", "Yield", "Production"]))][
        ["Year", "Element", "Value"]]
    ghana_pivot = ghana.pivot_table(index="Year", columns="Element", values="Value").reset_index()

    #Ivory Coast
    ivory = df[(df["Area"].str.contains("Côte d'Ivoire|Ivory Coast", case=False)) &
               (df["Element"].isin(["Area harvested", "Yield", "Production"]))][
        ["Year", "Element", "Value"]]
    ivory_pivot = ivory.pivot_table(index="Year", columns="Element", values="Value").reset_index()


    plot(ghana_pivot, ivory_pivot)

    return 0


if __name__ == "__main__":
    sys.exit(main())
