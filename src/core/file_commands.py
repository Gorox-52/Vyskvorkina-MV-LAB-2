from pathlib import Path
import os
import shutil
from constant import ERROR_MESSAGE
from .path_utils import normalize_path, check_path_exists, is_directory
import shutil

def do_cd(args):
       if args == []:
              path = Path.home()
       else:
              path = Path(args[0])
              if str(path).startswith("~"):
                     path = path.expanduser()
              path = path.resolve()
       if not path.exists():
              raise Exception(ERROR_MESSAGE['file_not_found'].format(path))
    
       if not path.is_dir():
              raise Exception(ERROR_MESSAGE['directory_not_found'].format(path))
    
       os.chdir(str(path))
       print(f"Переход в {Path.cwd()}")

def do_ls(args):
       path = None
       for arg in args:
              if arg != "-l" and path is None:
                     path = Path(arg)

       if path is None:
              path = Path.cwd()
       else:
              if str(path).startswith('~'):
                     path = path.expanduser()
              path = path.resolve()

       if not path.exists():
              raise Exception(ERROR_MESSAGE['directory_not_found'].format(path))
    
       if not path.is_dir():
              raise Exception(ERROR_MESSAGE['directory_not_found'].format(path))

       items = list(path.iterdir())
       for item in items:
              print(item.name)

def do_cat(args):
       if not args:
              raise Exception(ERROR_MESSAGE['file_not_found'].format(args))
       
       for filename in args:
              file_path = Path(filename)
              if str(file_path).startswith("~"):
                     file_path = file_path.expanduser()
              file_path = file_path.resolve()

              if not file_path.exists():
                     raise Exception(ERROR_MESSAGE['file_not_found'].format(filename))
              
              if not file_path.is_file():
                     raise Exception(ERROR_MESSAGE['is_not_file'].format(filename))
              
              try:
                     with open(file_path, encoding='utf-8') as file:
                            print(file.read())
                     
              except UnicodeDecodeError:
                     raise Exception(ERROR_MESSAGE['read_error'].format(filename))

def do_cp(args):
       if len(args) < 2:
              raise Exception(ERROR_MESSAGE['few_args'].format(args))
    
       recursive = False
       sources = []
    
       for arg in args:
              if arg == "-r":
                     recursive = True
              else:
                     sources.append(Path(arg))
    
       destination = sources.pop()
       
       if str(destination).startswith("~"):
              destination = destination.expanduser()
       destination = destination.resolve()
    
       normalized_sources = []
       for source in sources:
              if str(source).startswith("~"):
                     source = source.expanduser()
              normalized_sources.append(source.resolve())
    
       for source in normalized_sources:
              if not source.exists():
                     raise Exception(ERROR_MESSAGE['source_not_found'].format(source))
        
              if source.is_dir() and not recursive:
                     raise Exception(ERROR_MESSAGE['is_directory'].format(source))
       
              if destination.exists() and destination.is_dir():
                     final_destination = destination / source.name
              else:
                     final_destination = destination
       
       try:
              if source.is_file():
                     shutil.copy2(source, final_destination)
              elif source.is_dir() and recursive:
                     shutil.copytree(source, final_destination)
       except Exception as e:
              raise Exception(ERROR_MESSAGE['copy_error'].format(source, final_destination, str(e)))
       
def do_mv(args):
    if len(args) < 2:
        raise Exception(ERROR_MESSAGE['few_args'])
    
    sources = []
    
    for arg in args:
        sources.append(Path(arg))
    
    destination = sources.pop()

    if str(destination).startswith("~"):
        destination = destination.expanduser()
    destination = destination.resolve()
    
    for source in sources:
        if str(source).startswith("~"):
            source = source.expanduser()
        source = source.resolve()

        if not source.exists():
            raise Exception(ERROR_MESSAGE['source_not_found'].format(source=source))

        if destination.exists() and destination.is_dir():
            final_destination = destination / source.name
        else:
            final_destination = destination

        try:
            shutil.move(str(source), str(final_destination))
        except Exception as e:
            raise Exception(ERROR_MESSAGE['move_error'].format(source=source, destination=final_destination, error=str(e)))
        
def do_rm(args):
    if not args:
        raise Exception(ERROR_MESSAGE['few_args'])
    
    recursive = False
    targets = []
    
    for arg in args:
        if arg == "-r":
            recursive = True
        else:
            targets.append(Path(arg))
    
    for target in targets:
        if str(target).startswith("~"):
            target = target.expanduser()
        
        target = target.resolve()
        
        protected_paths = ['/', '..', '.', str(Path.home())]
        if any(str(target) == path or str(target).startswith(path + '/') for path in protected_paths):
            raise Exception(ERROR_MESSAGE['protected'])
        
        if not target.exists():
            raise Exception(ERROR_MESSAGE['not_found'].format(target))
        
        if target.is_dir():
            if not recursive:
                raise Exception(ERROR_MESSAGE['is_directory'].format(target))
            
            response = input(f"Удалить директорию {target}? (y/n): ")
            if response.lower() != 'y':
                print("Отменено")
                continue
        
        try:
            if target.is_file():
                target.unlink()
                print(f"Удалён файл: {target}")
            elif target.is_dir():
                shutil.rmtree(target)
                print(f"Удалена директория: {target}")
                
        except Exception as e:
            raise Exception(ERROR_MESSAGE['error'].format(target, str(e)))
