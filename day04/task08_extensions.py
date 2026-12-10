allowed = [".txt", ".csv", ".json"]
extension = input("Введите расширение файла: ")

if extension in allowed:
    print("Расширение разрешено")
else:
    print("Расширение не разрешено")
