# main.py
from operation import printProductDetails, handlePurchase, handleRestock

def continuePrompt():
    choice = input("Do you want to continue? (y/n): ").strip().lower()
    return choice == 'y'

def main():
    while True:
        printProductDetails()
        print("\nOptions:\n1. Purchase\n2. Restock\n3. Exit")
        choice = input("Enter your choice: ").strip().lower()

        if choice in ['1', 'purchase']:
            handlePurchase()
            if not continuePrompt():
                break
        elif choice in ['2', 'restock']:
            handleRestock()
            if not continuePrompt():
                break
        elif choice in ['3', 'exit']:
            print("Thank you for using WeCare System.")
            break
        else:
            print("Invalid input. Please try again.")

if __name__ == "__main__":
    main()
