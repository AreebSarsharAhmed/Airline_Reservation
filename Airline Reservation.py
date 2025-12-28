def initialize_seating_chart():
    """
    Initializes the seating chart with all seats available.
    """
    # Create a list with 10 elements, where each element is a string 'A' representing an available seat
    seating_chart = ["A"] * 10
    return seating_chart

def display_seating_chart(seating_chart):
    """
    Displays the seating chart with available and occupied seats.
    """
    # Print the header 'Seating Chart:'
    print("Seating Chart:")
    # Loop through the seating_chart list
    for i in range(len(seating_chart)):
        # Print the row number and its status ('Available' or 'Occupied')
        print(f"Row {i + 1}: {'Available' if seating_chart[i] == 'A' else 'Occupied'}")

def firstClass(seating_chart):
    """
    Handles the reservation process for first class seats.
    """
    # Prompt the user to enter a seat number between 1 and 5
    row = int(input("Please select your seat number (1-5): "))
    # Check if the entered seat number is within the first class range (1-5)
    if 1 <= row <= 5:
        # Check if the selected seat is available
        if seating_chart[row - 1] == 'A':
            # Reserve the seat by changing its status to 'X'
            seating_chart[row - 1] = 'X'
            # Print a success message
            print("Seat reserved successfully!")
        else:
            # If the seat is not available, prompt the user to select another seat
            print("This seat is not available. Please select another seat.")
            firstClass(seating_chart)
    else:
        # If the entered seat number is not within the first class range, prompt the user to select another seat
        print("This seat is not in the First-Class section. Please select another seat.")
        firstClass(seating_chart)

def economy(seating_chart):
    """
    Handles the reservation process for economy seats.
    """
    # Prompt the user to enter a seat number between 6 and 10
    row = int(input("Please select your seat number (6-10): "))
    # Check if the entered seat number is within the economy range (6-10)
    if 6 <= row <= 10:
        # Check if the selected seat is available
        if seating_chart[row - 1] == 'A':
            # Reserve the seat by changing its status to 'X'
            seating_chart[row - 1] = 'X'
            # Print a success message
            print("Seat reserved successfully!")
        else:
            # If the seat is not available, prompt the user to select another seat
            print("This seat is not available. Please select another seat.")
            economy(seating_chart)
    else:
        # If the entered seat number is not within the economy range, prompt the user to select another seat
        print("This seat is not in the Economy section. Please select another seat.")
        economy(seating_chart)

def menu(seating_chart):
    """
    Displays the menu and handles user input.
    """
    while True:
        # Display the seating chart
        display_seating_chart(seating_chart)
        print("\nMenu:")
        # Check if the first class section is full
        if 'A' not in seating_chart[:5]:
            print("1. First Class   (Rows: 1 to 5)        Full")
        else:
            print("1. First Class   (Rows: 1 to 5)")
        # Check if the economy section is full
        if 'A' not in seating_chart[5:]:
            print("2. Economy       (Rows: 6 to 10)       Full")
        else:
            print("2. Economy       (Rows: 6 to 10)")
        print("3. Exit")

        # Prompt the user to enter their choice
        choice = input("Choice ==> ")
        
        # Handle the user's choice
        if choice == '1':
            if 'A' in seating_chart[:5]:
                # If the first class section is not full, allow the user to reserve a seat
                firstClass(seating_chart)
            else:
                print("First Class is full. Please choose another option.")
        elif choice == '2':
            if 'A' in seating_chart[5:]:
                # If the economy section is not full, allow the user to reserve a seat
                economy(seating_chart)
            else:
                print("Economy section is full. Please choose another option.")
        elif choice == '3':
            # Exit the program
            break
        else:
            print("Invalid choice. Please select again.")

def main():
    """
    Main function to run the program.
    """
    # Initialize the seating chart
    seating_chart = initialize_seating_chart()
    # Display the menu and handle user input
    menu(seating_chart)
if __name__ == "__main__":  
    main()