# Password Generator Application

A Python-based password generator that creates strong, random passwords with customizable length and complexity levels.

## Features

- **User-Friendly Interface**: Simple command-line prompts for easy interaction
- **Customizable Length**: Specify desired password length (minimum 4 characters)
- **Complexity Levels**: Choose from 3 complexity options:
  - **Low**: Lowercase letters only
  - **Medium**: Lowercase + Uppercase letters + Numbers
  - **High**: Lowercase + Uppercase + Numbers + Special characters
- **Strong Randomization**: Uses Python's `random` module for secure password generation
- **Multiple Generations**: Generate multiple passwords in one session
- **Clear Output**: Well-formatted password display with character count

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only Python standard library)

## How to Run

1. Open your terminal/command prompt
2. Navigate to the project directory:
   ```bash
   cd "d:\project-3-password manager"
   ```
3. Run the application:
   ```bash
   python password_generator.py
   ```

## Usage

1. **Enter Password Length**: When prompted, enter the desired password length (minimum 4 characters)
2. **Select Complexity Level**: Choose a complexity level:
   - Enter `1` for Low complexity
   - Enter `2` for Medium complexity
   - Enter `3` for High complexity
3. **View Generated Password**: The application will display your generated password
4. **Generate Another**: Enter `yes` or `y` to generate another password, or `no` or `n` to exit

## Example Session

```
==================================================
     PASSWORD GENERATOR APPLICATION
==================================================

Enter desired password length (minimum 4): 16
Select password complexity level:
1. Low (lowercase letters only)
2. Medium (lowercase and uppercase letters + numbers)
3. High (lowercase, uppercase, numbers, and special characters)
Enter your choice (1-3): 3

==================================================
Generated Password:
==================================================
Password: aB3$xY9@kL2!mN4&
Length: 16 characters
==================================================

Do you want to generate another password? (yes/no): no
```

## Password Complexity Levels

### Low Complexity
- **Characters Used**: a-z
- **Use Case**: Simple passwords, low-security applications
- **Example**: `abcdefghijklmnop`

### Medium Complexity
- **Characters Used**: a-z, A-Z, 0-9
- **Use Case**: Standard passwords for most applications
- **Example**: `aB3xY9kL2mN4sT7w`

### High Complexity
- **Characters Used**: a-z, A-Z, 0-9, Special characters (!@#$%^&*...)
- **Use Case**: Critical accounts, sensitive applications
- **Example**: `aB3$xY9@kL2!mN4&`

## Project Structure

```
password_generator.py  - Main application file with all functions
README.md             - This documentation file
```

## Code Structure

The application is organized into several functions:

- **`get_password_length()`**: Prompts and validates user input for password length
- **`get_complexity_level()`**: Shows options and gets user's complexity choice
- **`get_character_set(complexity)`**: Returns the appropriate character set based on complexity
- **`generate_password(length, character_set)`**: Creates a random password
- **`display_password(password)`**: Formats and displays the generated password
- **`main()`**: Controls the flow of the entire application

## Tips for Strong Passwords

1. Use the **High complexity** option for sensitive accounts
2. Use passwords with **minimum 12 characters** for better security
3. Different passwords should be used for different accounts
4. Change passwords periodically for critical accounts
5. Avoid sharing generated passwords through unsecured channels

## Notes

- The password generator uses Python's `random` module with the standard library
- Generated passwords are completely random and don't follow dictionary patterns
- No passwords are stored; new password is generated each time
- The application can be run repeatedly without limitations

## License

This project is free to use and modify for personal use.

---

**Enjoy secure password generation!** 🔐
