import re
from getpass import getpass

blacklist=['hello123','hello','123123','1234567890','abc123','secret','123456','111111','12345','12345678','123456789','qwerty1','qwerty123','password','iloveyou','passwordnahipata','dragon','password1']


def check_strength(password):
    score=0
    up=0
    np=0
    sl=0

    if password.lower() in blacklist:
        return "This password is **very common**. Avoid using it at all costs!"
    
    if len(password)>=8:
        score+=1
        
    if score==0:
        print("The length of your password is short.")
        
    if re.search(r"[A-Z]", password) and re.search(r"[a-z]", password):
        score += 1
        up+=1
        
    if up==0:
        print("Add a mix of uppercase and lowercase letters.")
        
    if re.search(r"\d", password):
        score += 1
        np+=1
        
    if np==0:
        print("Add numbers.")
        
    if re.search(r"[@$!%*?&]", password):
        score += 1
        sl+=1
        
    if sl==0:
        print("Add special characters.")
        
    if score <= 2:
        return "AKA\nWeak."
    elif score == 3:
        return "AKA\nMedium"
    else:
        return "AKA\nStrong"
    return


def mainf():
    while True:
        pwd = getpass("Enter password: (e to exit) ")
        if pwd in 'eE':
            print("Goodbye! :D")
            break
        print(f"Password Strength: {check_strength(pwd)}\n")

mainf()









