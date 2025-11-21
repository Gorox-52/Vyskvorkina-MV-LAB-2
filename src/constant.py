"""
Модуль с константами для оболочки.
Содержит поддерживаемые команды, сообщения о возможных ошибках.
"""

ALL_COMMANDS = ['ls', 'cd', 'cat', 'cp', 'mv', 'rm', 'exit', 'help']

ERROR_MESSAGE = {
    'command_not_found': "Команда не найдена: {command}",
    'file_not_found': "Файл не найден: {filename}",       
    'unknown_error': "Неизвестная ошибка: {error}",    
    'directory_not_found': "Директория не найдена: {path}",      
    'source_not_found': "Источник не найден: {source}", 
    'too_many_args': "Слишком много аргументов",             
    'is_not_file': "Не является файлом: {filename}",      
    'read_error': "Файл не является текстовым или имеет неизвестную кодировку: {filename}",          
    'few_args': "Слишком мало аргументов",                   
    'is_directory': "Является директорией: {directory}",
    'copy_error': "Ошибка копирования {source} → {destination}: {error}",
    'protected': "Нельзя удалить защищенный каталог",
    'error': "Ошибка при удалении {}: {}"
}

DATETIME = '%Y-%m-%d %H:%M:%S'

CONFIRM_PROMPT = "Вы уверены? (y/n): "