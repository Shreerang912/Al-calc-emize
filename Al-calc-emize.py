R_val, G_val, A_val = 4.0, 4.5, 5.0

r = float(input("Enter Redstone amount (or 0): "))
g = float(input("Enter Glowstone amount (or 0): "))
a = float(input("Enter Aqua Regia amount (or 0): "))

bonus = 0.0

if r > 0 and g > 0 and a > 0:
    chunk = min(r, g, a)
    
    bonus += (chunk * (A_val - R_val)) + (chunk * (A_val - G_val))
    r -= chunk
    g -= chunk
    a -= chunk


if r > 0 and g > 0:
    chunk = min(r, g)
    bonus += chunk * (G_val - R_val)
    r -= chunk
    g -= chunk

if g > 0 and a > 0:
    chunk = min(g, a)
    bonus += chunk * (G_val - A_val)
    g -= chunk
    a -= chunk

if r > 0 and a > 0:
    chunk = min(r, a)
    bonus += chunk * (R_val - A_val)
    r -= chunk
    a -= chunk

print(f"Max bonus: {bonus} potion mix")