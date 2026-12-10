#!/usr/bin/env python3

class CashRegister:
  def __init__(self, discount=0):
    self._discount = 0
    self.discount = discount
    self.total = 0
    self.items =[]
    self.previous_transactions = []
  pass

  @property
  def discount(self):
    return self._discount

  @discount.setter
  def discount(self, value):
    if isinstance(value, int) and 0 <= value <=100:
      self._discount = value
    else:
      print("Not valid discount")

  def add_item(self, item, price, quantity=1):
    self.total += price * quantity
    for _ in range(quantity):
      self.items.append(item)
    self.previous_transactions.append(
      {"item": item, "price": price, "quantity": quantity}
    )

  def apply_discount(self):
    if self.discount:
        self.total = int(self.total *(100 - self.discount)/ 100)
        print(f"After the discount, the total comes to ${self.total}.")
    else:
        print("There is no discount to apply.")

  def void_last_transaction(self):
      if not self.previous_transactions:
          print("There are no transactions to void.")
          return
      last = self.previous_transactions.pop()
      self.total -= last["price"] * last["quantity"]
      for _ in range(last["quantity"]):
          self.items.pop()
      self.total = round(self.total, 2)


register = CashRegister()
register.add_item("eggs", 0.98)
register.add_item("pizza", 5.00, 3)
register.void_last_transaction()
print(register.total, register.items)
register.void_last_transaction()
print(register.total, register.items)

plain = CashRegister()
plain.apply_discount()

good = CashRegister(20)
print(good.discount)

bad = CashRegister(150)
print(bad.discount)