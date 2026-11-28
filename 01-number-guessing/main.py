import random

def main():
    secret = random.randint(1,100)
    attempts = 0

    print("I have picked a number between 1 and 100. Guess it!")

    while True:
        try: 
            guess = int(input("Your Guess: "))
        except ValueError:
            print("Please enter a valid number!")
            continue
            
        if guess < 1 or guess > 100: 
            print("Please enter a number between 0 and 100!")
            continue
        
        attempts += 1

        if guess < secret:
            print("You should enter a bigger number!")
        elif guess > secret:
            print("You should enter a smaller number!")
        else:
            print(f"YOU WON! You found it in {attempts} attempts.")
            break

if __name__ == "__main__":
    main()


    
