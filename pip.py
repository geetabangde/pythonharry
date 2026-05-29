# pip kya hai ?
# pip python ka package manager hai jiske through hum python ke 
# packages install kar sakte hai.
# pip ka full form hai "Pip Installs Packages".
# pip ke through hum python ke packages install kar 
# sakte hai jo ki python ke ecosystem me available hote hain.

# pip install package_name
# example 
# pip install requests
# requests ek popular python package hai jiska use hum http requests bhejne ke liye karte hai.  

#  build in module
user_input = input("Enter a number: ")
try:
    number = int(user_input)
    print(f"You entered the number: {number}")
except ValueError:
    print("Invalid input. Please enter a valid number.")
    if number == 0:
        print("The number is zero.")
    elif number > 0:
        print("The number is positive.")
    else:
        print("The number is negative.")

