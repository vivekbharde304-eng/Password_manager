import random
import string

def get_password_length():
    """
    Prompt the user to specify the desired password length.
    
    Returns:
        int: The length of the password (minimum 4)
    """
    while True:
        try:
            length = int(input("\nEnter desired password length (minimum 4): "))
            if length < 4:
                print("Password length must be at least 4 characters.")
                continue
            return length
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def get_complexity_level():
    """
    Prompt the user to select password complexity level.
    
    Returns:
        str: The complexity level ('low', 'medium', or 'high')
    """
    print("\nSelect password complexity level:")
    print("1. Low (lowercase letters only)")
    print("2. Medium (lowercase and uppercase letters + numbers)")
    print("3. High (lowercase, uppercase, numbers, and special characters)")
    
    while True:
        choice = input("Enter your choice (1-3): ").strip()
        if choice in ['1', '2', '3']:
            return choice
        print("Invalid choice. Please enter 1, 2, or 3.")


def get_character_set(complexity):
    """
    Get the character set based on the selected complexity level.
    
    Args:
        complexity (str): The complexity level ('1', '2', or '3')
    
    Returns:
        str: A string containing all available characters for password generation
    """
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special_chars = string.punctuation
    
    if complexity == '1':
        return lowercase
    elif complexity == '2':
        return lowercase + uppercase + digits
    else:  # complexity == '3'
        return lowercase + uppercase + digits + special_chars


def generate_password(length, character_set):
    """
    Generate a random password of the specified length.
    
    Args:
        length (int): The desired length of the password
        character_set (str): The set of characters to choose from
    
    Returns:
        str: A randomly generated password
    """
    password = ''.join(random.choice(character_set) for _ in range(length))
    return password


def display_password(password):
    """
    Display the generated password to the user.
    
    Args:
        password (str): The generated password
    """
    print("\n" + "=" * 50)
    print("Generated Password:")
    print("=" * 50)
    print(f"Password: {password}")
    print(f"Length: {len(password)} characters")
    print("=" * 50)


def main():
    """
    Main function to run the password generator application.
    """
    print("\n" + "=" * 50)
    print("     PASSWORD GENERATOR APPLICATION")
    print("=" * 50)
    
    while True:
        # Get user input
        length = get_password_length()
        complexity = get_complexity_level()
        
        # Get character set based on complexity
        char_set = get_character_set(complexity)
        
        # Generate password
        password = generate_password(length, char_set)
        
        # Display password
        display_password(password)
        
        # Ask user if they want to generate another password
        while True:
            another = input("\nDo you want to generate another password? (yes/no): ").strip().lower()
            if another in ['yes', 'y']:
                break
            elif another in ['no', 'n']:
                print("\nThank you for using Password Generator. Goodbye!")
                return
            else:
                print("Please enter 'yes' or 'no'.")


if __name__ == "__main__":
    main()
