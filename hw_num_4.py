documents = [
    {'type': 'passport', 'number': '2207 876234', 'name': 'Василий Гупкин'},
    {'type': 'invoice', 'number': '11-2', 'name': 'Геннадий Покемонов'},
    {'type': 'insurance', 'number': '10006', 'name': 'Аристарх Павлов'}
]

directories = {
    '1': ['2207 876234', '11-2'],
    '2': ['10006'],
    '3': []
}


def find_document_owner(doc_number): #Находит владельца документа по его номеру
    for doc in documents:
        if doc['number'] == doc_number:
            return doc['name']
    return None


def find_document_shelf(doc_number): #Находит полку, на которой хранится документ
    for shelf, docs in directories.items():
        if doc_number in docs:
            return shelf
    return None


def get_document_number():  #Запрашивает у пользователя номер документа
    return input("Введите номер документа: ").strip()


def show_owner():  #Обрабатывает команду 'p' - поиск владельца документа
    doc_number = get_document_number()
    owner = find_document_owner(doc_number)

    if owner:
        print(f"Владелец документа: {owner}")
    else:
        print("Документ с таким номером не найден.")


def show_shelf():  #Обрабатывает команду 's' - поиск полки документа
    doc_number = get_document_number()
    shelf = find_document_shelf(doc_number)

    if shelf:
        print(f"Документ хранится на полке: {shelf}")
    else:
        print("Документ с таким номером не найден.")


def show_help():  #Показывает доступные команды
    print("\nДоступные команды:")
    print("p - найти владельца документа по номеру")
    print("s - найти полку документа по номеру")
    print("q - выход из программы")
    print("h - помощь")


def main():  # Основная функция программы
    print("Программа для работы с документами")
    show_help()

    while True:
        try:
            command = input("\nВведите команду: ").strip().lower()

            if command == 'q':
                print("Выход из программы.")
                break
            elif command == 'p':
                show_owner()
            elif command == 's':
                show_shelf()
            elif command == 'h':
                show_help()
            else:
                print("Неизвестная команда. Введите 'h' для помощи.")

        except KeyboardInterrupt:
            print("\n\nПрограмма прервана пользователем.")
            break
        except Exception as e:
            print(f"Произошла ошибка: {e}")



if __name__ == "__main__":  #Запуск программы
    main()


