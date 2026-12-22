# Module 1, slide 12: You already use objects: text and lists
name = "pancit canton"
prices = [15.0, 9.0]

print(type(name))
print(name.title())         # a str object has actions
print(type(prices))
prices.append(28.5)         # a list object changes itself
print(prices)
print(isinstance(42, object))
