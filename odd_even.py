name = input("Enter your name: ")
print("Welcome", name, "to the odd even game!")


while True:
  number = int(input("Enter a number: "))
  if number % 2 ==0:
    print("The number", number, "is even.")
  else:
    print("The number", number, "is odd.")
    
  play = input("Do you want to play again?(yes/no): ").strip().lower()
  if play not in ["yes", "y"]:
    print("Thank you for playing the odd even game. Goodbye!")
    break