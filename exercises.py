
# Exercise 1

def check_letter():
    letter = input("Enter a letter: ")

    if len(letter) != 1 or not letter.isalpha():
        print("Invalid entry. Please enter one alphabetical letter.")
    elif letter.lower() in "aeiou":
        print(f"The letter {letter} is a vowel.")
    else:
        print(f"The letter {letter} is a consonant.") 




 # Exercise 2

        def check_voting_eligibility():
    try:
        age = int(input("Please enter your age: "))
        voting_age = 18

        if age < 0:
            print("Invalid age. Age cannot be negative.")
        elif age >= voting_age:
            print("You are eligible to vote.")
        else:
            print("You are not old enough to vote yet.")

    except ValueError:
        print("Invalid input. Please enter a number.") 



        # Exercise 3
def calculate_dog_years():
    try:
        dog_age = int(input("Input a dog's age: "))

        if dog_age < 0:
            print("Invalid age. Age cannot be negative.")
        elif dog_age <= 2:
            dog_years = dog_age * 10
            print(f"The dog's age in dog years is {dog_years}.")
        else:
            dog_years = 20 + (dog_age - 2) * 7
            print(f"The dog's age in dog years is {dog_years}.")

    except ValueError:
        print("Invalid input. Please enter a number.") 



        # Exercise 4
def weather_advice():
    cold = input("Is it cold? (yes/no): ").lower()
    raining = input("Is it raining? (yes/no): ").lower()

    if cold == "yes" and raining == "yes":
        print("Wear a waterproof coat.")
    elif cold == "yes" and raining == "no":
        print("Wear a warm coat.")
    elif cold == "no" and raining == "yes":
        print("Carry an umbrella.")
    elif cold == "no" and raining == "no":
        print("Wear light clothing.")
    else:
        print("Invalid input. Please answer yes or no.")


# Exercise 5
def determine_season():
    month = input("Enter the month of the year (Jan - Dec): ").title()
    
    try:
        day = int(input("Enter the day of the month: "))

        if month not in ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                         "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]:
            print("Invalid month.")
            return

        if day < 1 or day > 31:
            print("Invalid day.")
            return

        if month in ["Jan", "Feb"]:
            season = "Winter"
        elif month == "Mar":
            season = "Winter" if day <= 19 else "Spring"
        elif month in ["Apr", "May"]:
            season = "Spring"
        elif month == "Jun":
            season = "Spring" if day <= 20 else "Summer"
        elif month in ["Jul", "Aug"]:
            season = "Summer"
        elif month == "Sep":
            season = "Summer" if day <= 21 else "Fall"
        elif month in ["Oct", "Nov"]:
            season = "Fall"
        elif month == "Dec":
            season = "Fall" if day <= 20 else "Winter"

        print(f"{month} {day} is in {season}.")

    except ValueError:
        print("Invalid day. Please enter a number.")


check_letter()
check_voting_eligibility()
calculate_dog_years()
weather_advice()
determine_season()