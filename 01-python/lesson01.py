text = "香蕉香蕉皮"
count = 0

for char in text:
    if char == "香":
        count = count + 1
    print(char, count)

print("香的总次数", count)
