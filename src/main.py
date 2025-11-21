'''
Главный модуль для оболочки.
Точка входа в приложение.
'''

import os
import sys
from constant import ALL_COMMANDS, ERROR_MESSAGE, DATETIME, CONFIRM_PROMPT
from logger import setup, log_command
from core.file_commands import do_ls, do_cd, do_cat, do_cp, do_mv, do_rm
def show_help():
    '''
    Показывает набор существующих команд и их описание
    '''
    text_help = """
СУЩЕСТВУЮЩИЕ КОМАНДЫ
--------------------
exit - выход из приложения
help - вывод этой подсказки
ls - показывает содержимое директории
cd - смена директории
cat - показывает содержимое файла
cp - копирование файла
mv - перемещение/переименование файлов
rm - удаление файла
"""
    print(text_help)

def parse_input(bro_input):
    parts = bro_input.strip().split()
    if not parts:
        return "", []
    
    command = parts[0].lower()
    args = parts[1:]

    if command not in ALL_COMMANDS:
        for arg in args:
            if arg.lower() in ALL_COMMANDS:
                command = arg.lower()
                args = [a for a in args if a.lower() != command]
                break
    
    return command, args

def main() -> None:
    '''
    Главная функция - точка входа в приложение.
    Обрабатывает пользовательский ввод и выполняет команды.
    '''
    setup()
    while True:
        try:
            bro_input = input(">>> ").strip()
            command, args = parse_input(bro_input)

            if not command:
                continue

            if command == "exit":
                print("Пока-пока!")
                break
            elif command == 'help':
                    show_help()
                    continue
            
            if command not in ALL_COMMANDS:
                print(f"Команда '{command}' не найдена")
                log_command(bro_input, success=False, error_type="command_not_found", command=command)
                continue

            if command == "ls":
                try:
                    do_ls(args)
                    log_command(bro_input, success=True)
                except Exception as e:
                    print(f"Ошибка ls: {e}")
                    log_command(bro_input, success=False, error_type="directory_not_found")
            elif command == "cd":
                try:
                    do_cd(args)
                    log_command(bro_input, success=True)
                except Exception as e:
                    print(f"Ошибка cd: {e}")
                    log_command(bro_input, success=False, error_type="directory_not_found")
            elif command == "cat":
                try:
                    do_cat(args)
                    log_command(bro_input, success=True)
                except Exception as e:
                    print(f"Ошибка cat: {e}")
                    log_command(bro_input, success=False, error_type="source_not_found")
            elif command == "cp":
                try:
                    do_cp(args)
                    log_command(bro_input, success=True)
                except Exception as e:
                    print(f"Ошибка cp: {e}")
                    log_command(bro_input, success=False, error_type="source_not_found")
            elif command == "mv":
                try:
                    do_mv(args)
                    log_command(bro_input, success=True)
                except Exception as e:
                    print(f"Ошибка mv: {e}")
                    log_command(bro_input, success=False, error_type="source_not_found")
            elif command == "rm":
                try:
                    do_rm(args)
                    log_command(bro_input, success=True)
                except Exception as e:
                    print(f"Ошибка rm: {e}")
                    target_path = args[0] if args else ""
                    log_command(bro_input, success=False, error_type="error", target=target_path)
            
        except KeyboardInterrupt:
            print("\nВыход из оболочки (Ctrl+C)")
            break

if __name__ == "__main__":
    main()