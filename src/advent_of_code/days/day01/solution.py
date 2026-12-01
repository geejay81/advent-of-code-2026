import csv

# import the input file as an array of integers
with open('../../../../inputs/day01.txt', newline='') as f:
    reader = csv.reader(f)
    rows = list(reader)
    values = [int(row[0]) for row in rows]

counts = {}

# loop through the array and add number as key in object and increment the count of that number
for value in values:
    if value in counts:
        counts[value] += 1
    else:
        counts[value] = 1

# convert object keys to an ordered array of the largest counts using the input integer values
ordered_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)

# multiply the top three counts (input numbers)
result = ordered_counts[0][0] * ordered_counts[1][0] * ordered_counts[2][0]
print(result)