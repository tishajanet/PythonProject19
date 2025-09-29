import sys
import pandas as pd

def main():

    df = pd.read_csv("FAOSTAT_data_7-23-2022.csv")

    ghana = df[(df["Area"] == "Ghana") & (df["Element"].isin(["Area harvested", "Yield", "Production"]))][["Year", "Element", "Value"]]

    ghana_pivot = ghana.pivot(index="Year", columns="Element", values="Value").reset_index()

    ghana_pivot.columns.name = None
    ghana_pivot = ghana_pivot[["Year", "Area harvested", "Yield", "Production"]]

    ivory = df[(df["Area"].str.contains("Côte d'Ivoire|Ivory Coast", case=False)) & (df["Element"].isin(["Area harvested", "Yield", "Production"]))][["Year", "Element", "Value"]]

    ivory_pivot = ivory.pivot(index="Year", columns="Element", values="Value").reset_index()
    ivory_pivot.columns.name = None
    ivory_pivot = ivory_pivot[["Year", "Area harvested", "Yield", "Production"]]

    ghana_pivot = ghana_pivot.sort_values("Year")
    ivory_pivot = ivory_pivot.sort_values("Year")

    ghana_pivot.to_csv("ghana_cocoa.csv", index=False)
    ivory_pivot.to_csv("ivory_cocoa.csv", index=False)

    print("Saved ghana_cocoa.csv and ivory_cocoa.csv")
    print("\nGhana preview:\n", ghana_pivot.head())
    print("\nIvory Coast preview:\n", ivory_pivot.head())

    return 0

if __name__ == '__main__':
    sys.exit(main())
