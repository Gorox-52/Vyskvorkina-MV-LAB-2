import os
import tempfile
import shutil
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from core.file_commands import do_ls, do_cd, do_cat, do_cp, do_mv, do_rm


def test_ls_basic():
    test_dir = tempfile.mkdtemp()
    old_cwd = os.getcwd()
    os.chdir(test_dir)
    
    try:
        Path("test1.txt").write_text("content")
        Path("test2.txt").write_text("content")
        
        do_ls([])
        
        os.chdir(old_cwd)
        shutil.rmtree(test_dir)
        print("test_ls_basic: УСПЕХ")
        return True
    except Exception as e:
        os.chdir(old_cwd)
        shutil.rmtree(test_dir)
        print(f"test_ls_basic: ОШИБКА - {e}")
        return False


def test_ls_directory():
    test_dir = tempfile.mkdtemp()
    old_cwd = os.getcwd()
    os.chdir(test_dir)
    
    try:
        Path("subdir").mkdir()
        Path("subdir/file.txt").write_text("content")
        
        do_ls(["subdir"])
        
        os.chdir(old_cwd)
        shutil.rmtree(test_dir)
        print("test_ls_directory: УСПЕХ")
        return True
    except Exception as e:
        os.chdir(old_cwd)
        shutil.rmtree(test_dir)
        print(f"test_ls_directory: ОШИБКА - {e}")
        return False


def test_cd_basic():
    test_dir = tempfile.mkdtemp()
    old_cwd = os.getcwd()
    os.chdir(test_dir)
    
    try:
        Path("subdir").mkdir()
        
        do_cd(["subdir"])
        result = os.getcwd()
        
        os.chdir(old_cwd)
        shutil.rmtree(test_dir)
        
        if "subdir" in result:
            print("test_cd_basic: УСПЕХ")
            return True
        else:
            print("test_cd_basic: ОШИБКА - неправильная директория")
            return False
    except Exception as e:
        os.chdir(old_cwd)
        shutil.rmtree(test_dir)
        print(f"test_cd_basic: ОШИБКА - {e}")
        return False


def test_cat_file():
    test_dir = tempfile.mkdtemp()
    old_cwd = os.getcwd()
    os.chdir(test_dir)
    
    try:
        Path("test.txt").write_text("hello world")
        
        do_cat(["test.txt"])
        
        os.chdir(old_cwd)
        shutil.rmtree(test_dir)
        print("test_cat_file: УСПЕХ")
        return True
    except Exception as e:
        os.chdir(old_cwd)
        shutil.rmtree(test_dir)
        print(f"test_cat_file: ОШИБКА - {e}")
        return False


def test_cp_file():
    test_dir = tempfile.mkdtemp()
    old_cwd = os.getcwd()
    os.chdir(test_dir)
    
    try:
        Path("original.txt").write_text("test content")
        
        do_cp(["original.txt", "copy.txt"])
        
        if Path("copy.txt").exists() and Path("copy.txt").read_text() == "test content":
            os.chdir(old_cwd)
            shutil.rmtree(test_dir)
            print("test_cp_file: УСПЕХ")
            return True
        else:
            os.chdir(old_cwd)
            shutil.rmtree(test_dir)
            print("test_cp_file: ОШИБКА - копия не создана")
            return False
    except Exception as e:
        os.chdir(old_cwd)
        shutil.rmtree(test_dir)
        print(f"test_cp_file: ОШИБКА - {e}")
        return False


def test_cp_directory():
    test_dir = tempfile.mkdtemp()
    old_cwd = os.getcwd()
    os.chdir(test_dir)
    
    try:
        Path("dir1").mkdir()
        Path("dir1/file.txt").write_text("content")
        
        do_cp(["-r", "dir1", "dir2"])
        
        if Path("dir2").exists() and Path("dir2/file.txt").exists():
            os.chdir(old_cwd)
            shutil.rmtree(test_dir)
            print("test_cp_directory: УСПЕХ")
            return True
        else:
            os.chdir(old_cwd)
            shutil.rmtree(test_dir)
            print("test_cp_directory: ОШИБКА - директория не скопирована")
            return False
    except Exception as e:
        os.chdir(old_cwd)
        shutil.rmtree(test_dir)
        print(f"test_cp_directory: ОШИБКА - {e}")
        return False


def test_mv_rename():
    test_dir = tempfile.mkdtemp()
    old_cwd = os.getcwd()
    os.chdir(test_dir)
    
    try:
        Path("old.txt").write_text("content")
        
        do_mv(["old.txt", "new.txt"])
        
        if not Path("old.txt").exists() and Path("new.txt").exists():
            os.chdir(old_cwd)
            shutil.rmtree(test_dir)
            print("test_mv_rename: УСПЕХ")
            return True
        else:
            os.chdir(old_cwd)
            shutil.rmtree(test_dir)
            print("test_mv_rename: ОШИБКА - файл не переименован")
            return False
    except Exception as e:
        os.chdir(old_cwd)
        shutil.rmtree(test_dir)
        print(f"test_mv_rename: ОШИБКА - {e}")
        return False


def test_mv_move():
    test_dir = tempfile.mkdtemp()
    old_cwd = os.getcwd()
    os.chdir(test_dir)
    
    try:
        Path("file.txt").write_text("content")
        Path("target_dir").mkdir()
        
        do_mv(["file.txt", "target_dir/"])
        
        if not Path("file.txt").exists() and Path("target_dir/file.txt").exists():
            os.chdir(old_cwd)
            shutil.rmtree(test_dir)
            print("test_mv_move: УСПЕХ")
            return True
        else:
            os.chdir(old_cwd)
            shutil.rmtree(test_dir)
            print("test_mv_move: ОШИБКА - файл не перемещен")
            return False
    except Exception as e:
        os.chdir(old_cwd)
        shutil.rmtree(test_dir)
        print(f"test_mv_move: ОШИБКА - {e}")
        return False


def test_rm_file():
    test_dir = tempfile.mkdtemp()
    old_cwd = os.getcwd()
    os.chdir(test_dir)
    
    try:
        Path("to_delete.txt").write_text("content")
        
        do_rm(["to_delete.txt"])
        
        if not Path("to_delete.txt").exists():
            os.chdir(old_cwd)
            shutil.rmtree(test_dir)
            print("test_rm_file: УСПЕХ")
            return True
        else:
            os.chdir(old_cwd)
            shutil.rmtree(test_dir)
            print("test_rm_file: ОШИБКА - файл не удален")
            return False
    except Exception as e:
        os.chdir(old_cwd)
        shutil.rmtree(test_dir)
        print(f"test_rm_file: ОШИБКА - {e}")
        return False


def test_error_cases():
    test_dir = tempfile.mkdtemp()
    old_cwd = os.getcwd()
    os.chdir(test_dir)
    
    tests_passed = 0
    total_tests = 3
    
    try:
        do_ls(["nonexistent_dir"])
        print("test_error_cases: ОШИБКА - должна быть ошибка для несуществующей директории")
    except Exception:
        tests_passed += 1
    
    try:
        do_cat(["nonexistent_file.txt"])
        print("test_error_cases: ОШИБКА - должна быть ошибка для несуществующего файла")
    except Exception:
        tests_passed += 1
    
    try:
        do_cp(["file1.txt"])
        print("test_error_cases: ОШИБКА - должна быть ошибка для недостаточного количества аргументов")
    except Exception:
        tests_passed += 1
    
    os.chdir(old_cwd)
    shutil.rmtree(test_dir)
    
    if tests_passed == total_tests:
        print("test_error_cases: УСПЕХ")
        return True
    else:
        print(f"test_error_cases: ОШИБКА - {tests_passed}/{total_tests} пройдено")
        return False


def run_all_tests():
    tests = [
        test_ls_basic,
        test_ls_directory,
        test_cd_basic,
        test_cat_file,
        test_cp_file,
        test_cp_directory,
        test_mv_rename,
        test_mv_move,
        test_rm_file,
        test_error_cases
    ]
    
    passed = 0
    total = len(tests)
    
    print("Запуск тестов...")
    print("=" * 50)
    
    for test in tests:
        if test():
            passed += 1
    
    print("=" * 50)
    print(f"Результаты: {passed}/{total} тестов пройдено")
    
    if passed == total:
        print("Все тесты пройдены успешно!")
        return True
    else:
        print("Некоторые тесты не пройдены!")
        return False


if __name__ == "__main__":
    run_all_tests()