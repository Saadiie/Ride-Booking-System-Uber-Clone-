class Payment:
    def __init__(self, user):
        self.user = user   # 👈 link to User object

    def pay(self, amount):
        if self.user.balance >= amount:
            self.user.balance -= amount
            return True
        return False

    def get_balance(self):
        return self.user.balance