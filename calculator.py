import pyttsx3

def speak(text):
    # Create a fresh engine each time so the voice always works on Windows
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    
speak("Hi User, This is a calculator. You can add, subtract, multiply or divide numbers.")

print("""
    ---------SMART CALCULATOR---------
    Press + or Add for Addition
    Press - or Subtract for Subtraction
    Press * or Multiply for Multiplication
    Press / or Divide for Division
    """)

message = ""   # what the assistant will speak at the end

try:
    a=float(input("Enter the value of a: "))
    b=float(input("Enter the value of b: "))
    
    choice = input("Enter a choice: ").lower()   # lower() so "Add" and "add" both work
    
    if choice == "add" or choice == "+":
        result = a + b
        message = f"The result is {result}"
        
    elif choice=="subtract" or choice=="-":
        result=a-b
        message = f"The result is {result}"
        
    elif choice=="multiply" or choice=="*":
        result=a*b
        message = f"The result is {result}"
        
    elif choice == "divide" or choice == "/":
            if b == 0:
                result = "Cannot divide by zero."
                message = "Cannot divide by zero."
            else:
                result = a / b
                message = f"The result is {result}"
    
    else:
        result="Invalid choice!"
        message = "Invalid choice!"
    
    print("Result:", result)
    
except ValueError:
    message = "Please enter valid numbers."
    print(message)
    
# Speak only once, after try/except is finished
speak(message)