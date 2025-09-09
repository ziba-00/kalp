class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance
    @balance.setter
    def balance(self, amount):
        if amount < 0:
            print("bakiye nrgatif olamaz ")
        else:
            self.__balance = amount

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("yatirilacak tutar pozitif olmali ")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("yetersiz bakiye ")
        elif amount <= 0:
            print("cekilecek tutar pozitif olamli ")
        else:
            self.__balance -= amount

hesap = BankAccount(1000)
print("Başlangıç bakiyesi:", hesap.balance)
hesap.deposit(500)
print("Para yatırıldı, bakiye:", hesap.balance)
hesap.withdraw(200)
print("Para çekildi, bakiye:", hesap.balance)
hesap.withdraw(1500)  # Yetersiz bakiye
print("Bakiye:", hesap.balance)
hesap.balance = -100  # Hata mesajı
print("Bakiye:", hesap.balance)
