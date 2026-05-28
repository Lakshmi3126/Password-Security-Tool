import getpass
import random
import string
import math

def generate_password():
    all_char = (
        string.ascii_uppercase
        + string.ascii_lowercase
        + string.digits
        + string.punctuation
    )
    while True:
        length = int(input("Enter the desired length of your password: "))
        if length < 4:
            print("Password length should be at least 4.")
            continue
        else:
            break
    password_chars = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]
    for i in range(length - 4):
        password_chars.append(random.choice(all_char))
    random.shuffle(password_chars)
    password = ''.join(password_chars)
    print("Generated Password:", password)
def check_pass():    
    while True:
        password=getpass.getpass("Enter your password: ")
        #print(password)
        if len(password)<8:
            print("Your password is too short. It should be at least 8 characters long.")
            continue
        else:
            break
    score=0
    has_upper=False
    for char in password:
        if char.isupper():
         has_upper=True
         break
    if not has_upper:   
      print("Add upper case letter.")
    has_lower=False
    for char in password:
        if char.islower():
          has_lower=True
          break
    if not has_lower:
        print("Add lower case letter.")

    has_digit=False
    for char in password:
        if char.isdigit():
            has_digit=True
            break
    if not has_digit:
        print("Add a digit.") 

    has_special=False
    special_chars = "!@#$%^&*()-+=_[]{}|;:'\",.<>?/"
    for char in password:
        if char in special_chars:
         has_special=True
         break
    if not has_special:
        print("Add a special character.")

    pool_size=0
    if has_upper:
        pool_size+=26
    if has_lower:
        pool_size+=26
    if has_digit:
        pool_size+=10
    if has_special:
        pool_size+=len(special_chars)
    entropy=math.log2(pool_size**len(password))

    print(f"Password entropy: {entropy:.2f} bits")
    if entropy<=28:
        print("Your password is very weak.")    
    elif entropy>28 and entropy<=35:
        print("Your password is weak.")
    elif entropy>35 and entropy<=59:
        print("Your password is medium.")
    elif entropy>=60 and entropy<=127:
        print("Your password is strong.")
    
    #TIME-TO-CRACK ESTIMATOR
    guesses_per_second= 1000000000
    combinations = pool_size ** len(password)
    time_to_crack_seconds = combinations / guesses_per_second
    if time_to_crack_seconds < 60:
        print(f"Estimated time to crack: {time_to_crack_seconds:.2f} seconds (very weak)")
    elif time_to_crack_seconds < 3600:
        print(f"Estimated time to crack: {time_to_crack_seconds/60:.2f} minutes (weak)")
    elif time_to_crack_seconds < 31536000:
        print(f"Estimated time to crack: {time_to_crack_seconds/3600:.2f} hours (medium)")
    elif time_to_crack_seconds < 3153600000:
        print(f"Estimated time to crack: {time_to_crack_seconds/31536000:.2f} years (strong)")
    else:
        print(f"Estimated time to crack: {time_to_crack_seconds/3153600000:.2f} centuries (very strong)")

while True:
    print("Enter your choice: 1. Generate a random password \n2. Check the strength of your password\n3. Exit")
    choice=int(input())
    if choice==2:
        check_pass();
    elif choice==1:
        generate_password()
    elif choice==3:
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")
