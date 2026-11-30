"""Display the normal and bright ANSI colors in a terminal."""
for start in (30, 90):
    for code in range(start, start + 8):
        print(f"\x1b[{code}m {code:3} Cappulune \x1b[0m", end="")
    print()
