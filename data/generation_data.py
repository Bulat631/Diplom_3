import random
from random import randint

def generation_email():
    int = randint(100, 999)
    email = f'bulatp20{int}@yandex.ru'
    return email

def generation_password():
    chars = '+-/*!&$#?=@<>abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890' 
    password = ''.join(random.sample(chars, 6)) 
    return password 