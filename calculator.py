# float() converts input text to a number with decimals.
# In an f-string, a format specifier goes after the colon.

x = float(input("What's x? "))
y = float(input("What's y? "))

z = x + y

# :,.2f adds thousands separators and shows exactly two decimals
print(f"{z:,.2f}")
