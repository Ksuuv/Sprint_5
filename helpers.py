import random


class HelpfullMethods:

    def generate_random_email():
        return f'test{random.randint(1000, 9999)}@test.com'
    
    def generate_random_invalid_email():
        return f'test{random.randint(1000, 9999)}@testcom'
