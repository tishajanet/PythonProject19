import sys
import pandas as pd
import matplotlib.pyplot as plt

def plot(ghana, ivory):
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))

    #TITLE
    fig.suptitle("Cocoa Production in Ghana and Ivory Coast")

    #Ghana;Scatter plot
    axes[0, 0].scatter(ghana["Year"], ghana["Yield"], color="g")
    axes[0, 0].set_title("Ghana: Yield by Year")
    axes[0, 0].set_xlabel("Year")
    axes[0, 0].set_ylabel("Yield")

    #Ivory Coast;Scatter plot
    axes[0, 1].scatter(ivory["Year"], ivory["Yield"], color="b")
    axes[0, 1].set_title("Ivory Coast: Yield by Year")
    axes[0, 1].set_xlabel("Year")
    axes[0, 1].set_ylabel("Yield")

    #Ghana;Bar chart
    axes[1, 0].bar(ghana["Year"], ghana["Area harvested"], color="k")
    axes[1, 0].set_title("Ghana: Area Harvested by Year")
    axes[1, 0].set_xlabel("Year")
    axes[1, 0].set_ylabel("Area harvested")

    #Ivory Coast; Bar chart
    axes[1, 1].bar(ivory["Year"], ivory["Area harvested"], color="r")
    axes[1, 1].set_title("Ivory Coast: Area Harvested by Year")
    axes[1, 1].set_xlabel("Year")
    axes[1, 1].set_ylabel("Area harvested")

    plt.tight_layout()

    #PDF
    plt.savefig("cocoa_analysis_annotated.pdf")
    plt.show()


def main():

    df = pd.read_csv("FAOSTAT_data_7-23-2022.csv")

    #Ghana
    ghana = df[(df["Area"] == "Ghana") &
               (df["Element"].isin(["Area harvested", "Yield", "Production"]))][
        ["Year", "Element", "Value"]
    ]

    ghana_pivot = ghana.pivot_table(
        index="Year",
        columns="Element",
        values="Value"
    ).reset_index()

    #Ivory Coast
    ivory = df[(df["Area"].str.contains("Côte d'Ivoire|Ivory Coast", case=False)) &
               (df["Element"].isin(["Area harvested", "Yield", "Production"]))][
        ["Year", "Element", "Value"]
    ]

    ivory_pivot = ivory.pivot_table(
        index="Year",
        columns="Element",
        values="Value"
    ).reset_index()

    ghana_pivot.to_csv("ghana_cocoa.csv", index=False)
    ivory_pivot.to_csv("ivory_cocoa.csv", index=False)

    plot(ghana_pivot, ivory_pivot)

    return 0


if __name__ == '__main__':
    sys.exit(main())
