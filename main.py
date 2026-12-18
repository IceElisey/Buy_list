buy_thing = []

while True:
    choose = input("Введите команду: add / remove / view / write ")
    new_buy = "".join(buy_thing)
    if choose == "add":
        buy = input("какой элемент добавить в список? ")
        buy_thing.append(buy)
    elif choose == "remove":
        remove = input("Что удалить из списка? ")
        if remove in buy_thing:
            buy_thing.remove(remove)
        else:
            print("Такого элемента в списке нет")
    elif choose == "view":
        print(new_buy)
    elif choose == "write":
        with open("list.txt", "w") as f:
            f.write(new_buy)
    else:
        print("Введите команду")