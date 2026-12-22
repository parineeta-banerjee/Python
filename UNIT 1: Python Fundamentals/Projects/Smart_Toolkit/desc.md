# Smart Toolkit
 
A simple menu-driven Python program built as a mini project for Unit 1: Python Fundamentals. It combines everyday tools and number logic in one place and runs in the terminal.
 
## Features
 
1. **Calculator:** addition, subtraction, multiplication and division, with a check for division by zero
2. **BMI Calculator:** calculates BMI from weight and height and shows the adult category
3. **Number Analyzer:** sum of digits, reverse, palindrome, even and prime checks
4. **Multiplication Table:** prints the table of a number from 1 to 10
5. **Star Pyramid:** prints a pyramid with the chosen number of rows
6. **Exit:** closes the program
 
## Concepts Used
 
- Variables and data types
- Type conversion
- Input and output functions
- Operators
- Conditional statements
- `for`, `while` and nested loops
- `break`, `continue` and `range()`
 
## How to Run
 
You need Python 3.6 or later.
 
```bash
python smart_toolkit.py
```
 
On some systems, use `python3` instead of `python`. Then enter a choice from 1 to 6.
 
## Sample Output (BMI)
 
```text
Enter your choice (1-6): 2
Weight (kg): 60
Height (metres, e.g. 1.65): 1.65
Your BMI = 22.0
Category: Normal
```
 
## Limitations
 
- Entering text where a number is expected stops the program with an error.
- BMI categories are meant for adults and are only a general screening measure.
 