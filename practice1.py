

# Base class (Parent)
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating."

# Derived class (Child) inherits from Animal
class Dog(Animal):
    def bark(self):
        return f"{self.name} says Woof!"

# --- How to use it ---

# 1. Create an instance of the child class
my_dog = Dog(name="Buddy")

# 2. Access the inherited method from the parent class
print(my_dog.eat())   # Output: Buddy is eating.

# 3. Access the unique method belonging to the child class
print(my_dog.bark())  # Output: Buddy says Woof!

def is_palindrome(text):
    # Normalize the string: convert to lowercase and remove spaces/punctuation
    clean_text = "".join(char.lower() for char in str(text) if char.isalnum())
    
    # Compare the cleaned text with its reverse
    return clean_text == clean_text[::-1]

# Examples
print(is_palindrome("racecar"))       # True
print(is_palindrome("A man a plan a canal Panama")) # True
print(is_palindrome(12321))          # True
print(is_palindrome("python"))        # False





market_value_per_share = 100  # Example: $100 per share
earnings_per_share = 5        # Example: $5 per share

if earnings_per_share != 0:
    pe_ratio = market_value_per_share / earnings_per_share
    print(f"Price-to-Earnings (P/E) Ratio: {pe_ratio:.2f}")
else:
    print("Earnings per share cannot be zero. P/E ratio is undefined.")







function multiply(num1, num2) {
  const result = num1 * num2;
  return result;
}

// Calling the function
const output = multiply(4, 5); 
console.log(output);


