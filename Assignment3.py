def isSpecial(n):
    if n <= 0:    # requirement: negative or zero → False
        return False

    # Convert to string to access digits
    digits = str(n)

    # Compute the sum of digits
    digit_sum = 0
    for d in digits:
        digit_sum += int(d)

    # Check even divisibility
    return (n % digit_sum == 0)


# ---------------------------------------------------------
# Main Program: Check numbers 0 through 250
# ---------------------------------------------------------

print("Name: Djamaloudine Ouro Agbandjala\n")

count_special = 0

for num in range(0, 251):
    result = isSpecial(num)
    print(f"{num}: {result}")

    if result:
        count_special += 1

print("\nTotal BlahBlah numbers from 0 to 250:", count_special)
