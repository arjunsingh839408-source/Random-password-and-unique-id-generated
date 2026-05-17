import random
import string

for i in range(5):
    print (random.randint(5,20))
specialchar=random.choice(string.punctuation)
print(specialchar)
chars=string.ascii_letters+string.digits
result=''.join(random.choices(chars,k=12))
print(" strong password:",result)

def genrater_uniqu_id():
    return''.join(random.choices(string.ascii_uppercase + string.digits,k=6))
print("genrater unique id:",genrater_uniqu_id())