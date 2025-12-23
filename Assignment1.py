import random

def main():
    print("my name is Djamaloudine OURO AGBANDJALA")

    target = int(input("enter your target number: "))
    print("\ngood luck!\n")

    roll_count = 0
    running_sum = 0


    while True:
        roll = random.randint(1, 6)
        running_sum += roll


        print(f"roll #{roll_count} = {roll}, sum = {running_sum}")


        if running_sum == target:
            print("\nyou win!")
            break
        elif running_sum > target:
            print("\nyou lose!")
            break

        roll_count += 1


main()
