import pandas as pd

data = pd.read_csv("4. 2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
fur_colors = ["Gray", "Cinnamon", "Black"]
fur_color_counts = data["Primary Fur Color"].value_counts().reindex(
    fur_colors, fill_value=0
)
squirrel_count = pd.DataFrame(
    {"Primary Fur Color": fur_colors, "Count": fur_color_counts.values}
)
squirrel_count.to_csv("squirrel_count.csv", index=False)
print(squirrel_count)