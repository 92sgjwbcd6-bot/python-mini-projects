def main():
    while True:
        x = input("Bet on a Number (1-5):").strip()
        x = int(x)
    

        y = computer_input()

        if x == y:
            print("You win!")
            break
        else:
            print(f"You Lose! The computer chose {y}")
        
        
def computer_input():
    import numpy as np 

    rng = np.random.default_rng()
    return (rng.integers(1, 6))

main()
