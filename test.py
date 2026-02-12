def armstrong_up_to(limit):
    for number in range(1, limit + 1):

        digits = [int(n) for n in str(number)]
        power = len(digits)

        total = sum(d ** power for d in digits)

        if total == number:
            yield number


while True:
    get_limit = int(input("Enter a limit: "))
    if not get_limit:
        print("Please enter at least one number.")
        continue
    for arm_num in armstrong_up_to(get_limit):
        print(arm_num)
    break