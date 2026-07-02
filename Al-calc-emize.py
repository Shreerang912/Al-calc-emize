R_val, G_val, A_val = 4.0, 4.5, 5.0

r = float(input("Enter Redstone amount (or 0): "))
g = float(input("Enter Glowstone amount (or 0): "))
a = float(input("Enter Aqua Regia amount (or 0): "))

bonus = 0.0

if r > 0 and g > 0:
    upgraded_amount = min(r, g)
    bonus = upgraded_amount * (G_val - R_val)

elif g > 0 and a > 0:
    upgraded_amount = min(g, a)
    bonus = upgraded_amount * (A_val - G_val)

elif r > 0 and a > 0:
    upgraded_amount = min(r, a)
    bonus = upgraded_amount * (A_val - R_val)


print(f"\n optimum strategy: mix 'em together")
print(f" max bonus: {bonus} potion mix")