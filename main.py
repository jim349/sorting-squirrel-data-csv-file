import pandas



data = pandas.read_csv("2018-Central-Park-Squirrel-Census-Squirrel-Data.csv.csv")
gray_squirrel_count = len(data[data["Primary Fur Color"] == "Gray"])
print(gray_squirrel_count)
cinnamon_squirrel_count = len(data[data["Primary Fur Color"] == "Cinnamon"])
print(cinnamon_squirrel_count)
black_squirrel_count = len(data[data["Primary Fur Color"] == "Black"])
print(black_squirrel_count)


data_dict = {
    "colors": ["Gray", "Cinnamon", "Black"],
    "Amount": [gray_squirrel_count, cinnamon_squirrel_count, black_squirrel_count]
}
dt = pandas.DataFrame(data_dict)
dt.to_csv("squirrel count.csv")



