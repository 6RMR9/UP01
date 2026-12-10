ticket_price = float(input("Стоимость одного билета: "))
people = int(input("Количество человек: "))
extra_price = float(input("Дополнительная услуга на человека: "))

tickets_total = ticket_price * people
extra_total = extra_price * people
total = tickets_total + extra_total

print("Стоимость билетов:", tickets_total)
print("Стоимость услуг:", extra_total)
print("Общая сумма:", total)
