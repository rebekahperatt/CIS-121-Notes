class Cat:
    def __init__(self, name, color, personality, size):
        self.name = name
        self.color = color
        self.personality = personality
        self.size = size
    def set_traits(self, new_name, new_color, new_personality, new_size):
        self.name = new_name
        self.color = new_color
        self.personality = new_personality
        self.size = new_size
    def get_name(self):
        return self.name
    def get_color(self):
        return self.color
    def get_personality(self):
        return self.personality
    def get_size(self):
        return self.size
    

class Cat_Cafe:
    def __init__(self, name):
        self.name = name
        self.cats = []
    def add_cat(self, cat):
        self.cats.append(cat)
    def remove_cat(self, cat_name):
        for cat in self.cats:
            if cat.get_name() == cat_name:
                self.cats.remove(cat)
    def show_cats(self):
        for cat in self.cats:
            print(cat.get_name())
    def meow(self):
        for cat in self.cats:
            if cat.get_size() == "Small":
                print("mew")
            elif cat.get_size() == "Large":
                print("meow")
    
#cat1 = Cat("Polaris", "White", "Quiet", "Small")

cafe1 = Cat_Cafe("Constellation Kitty")

#cafe1.add_cat(cat1)
cafe1.add_cat(Cat("Polaris", "White", "Quiet", "Small"))

cafe1.show_cats()
cafe1.meow()

cafe1.remove_cat("Polaris")

cafe1.show_cats()


class Bank_Account:
    def __init__(self, owner, balance = 0):
       self.owner = owner
       self.balance = balance
    def deposit_money(self, amount):
        self.balance += amount
    def withdraw_money(self, amount):
        if amount <= self.balance:
            self.balance -= amount
    def get_owner(self):
        return self.owner
    def get_balance(self):
        return self.balance
    def __str__(self):
        message = f"Owner: {self.owner}, Balance: ${self.balance}"
        return message
    def __add__(self, other):
        new_owner = f"{self.get_owner()} & {other.get_owner()}"
        new_balance = self.get_balance() + other.get_balance()
        new_account = Bank_Account(new_owner, new_balance)
        return new_account


rebekah_account = Bank_Account("Rebekah", 250)
micah_account = Bank_Account("Micah", 500)

print(rebekah_account)
print(micah_account)

joint_account = rebekah_account + micah_account
print(joint_account)

print(joint_account.get_owner())