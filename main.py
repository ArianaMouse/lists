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

def get_owner_by_document_number(doc_number):
    for doc in documents:
        if doc['number'] == doc_number:
            return doc['name']
    return None

def get_shelf_by_document_number(doc_number):
    for shelf, docs in directories.items():
        if doc_number in docs:
            return shelf
    return None

def process_p_command():
    doc_number = input('Введите номер документа: ')
    owner = get_owner_by_document_number(doc_number)

    if owner:
        print(f'Владелец документа: {owner}')
    else:
        print('Владелец документа: владелец не найден')

def process_s_command():
    doc_number = input('Введите номер документа: ')
    shelf = get_shelf_by_document_number(doc_number)

    if shelf:
        print(f'Документ хранится на полке: {shelf}')
    else:
        print('Документ не найден на полках')

def show_commands():
    print('\nДоступные команды:')
    print('p - найти владельца документа по номеру')
    print('s - найти полку, на которой хранится документ')
    print('q - выход из программы')

def main():
    print('Программа для работы с документами')
    show_commands()

    while True:
        command = input('\nВведите команду: ').strip().lower()

        if command == 'q':
            print('Выход из программы. До свидания!')
            break
        elif command == 'p':
            process_p_command()
        elif command == 's':
            process_s_command()
        else:
            print('Неизвестная команда.')

if __name__ == "__main__":
    main()