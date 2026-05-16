import os
import sys
import ctypes
import subprocess
import time


def is_admin():
    """Проверка запущен ли скрипт с правами администратора."""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except Exception:
        return False


def execute_cmd(command, description):
    """Безопасное выполнение системных команд с выводом статуса."""
    print(f"[ПРОЦЕСС] {description}...", end="", flush=True)
    try:
        result = subprocess.run(
            command,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        if result.returncode == 0:
            print(" -> [УСПЕШНО]")
            return True
        else:
            print(f" -> [ОШИБКА] Код: {result.returncode}")
            if result.stderr:
                print(f"   Детали: {result.stderr.strip()}")
            return False
    except Exception as e:
        print(f" -> [КРИТИЧЕСКАЯ ОШИБКА]: {str(e)}")
        return False


def run_advanced_optimization():
    print("=" * 60)
    print("   ГЛУБОКАЯ ОПТИМИЗАЦИЯ СЕТЕВОГО СТЕКА WINDOWS ДЛЯ MINECRAFT")
    print("=" * 60)
    print("[ИНФО] Скрипт устраняет таймауты и принудительные разрывы соединений.")
    print("-" * 60)

    # 1. Добавление правил брандмауэра для порта Minecraft (Входящие)
    execute_cmd(
        'netsh advfirewall firewall add rule name="Minecraft_In_TCP" dir=in action=allow protocol=TCP localport=25565 profile=any',
        "Открытие порта 25565 TCP на вход"
    )
    execute_cmd(
        'netsh advfirewall firewall add rule name="Minecraft_In_UDP" dir=in action=allow protocol=UDP localport=25565 profile=any',
        "Открытие端口 25565 UDP на вход"
    )

    # 2. Добавление правил брандмауэра для порта Minecraft (Исходящие)
    execute_cmd(
        'netsh advfirewall firewall add rule name="Minecraft_Out_TCP" dir=out action=allow protocol=TCP localport=25565 profile=any',
        "Открытие порта 25565 TCP на выход"
    )
    execute_cmd(
        'netsh advfirewall firewall add rule name="Minecraft_Out_UDP" dir=out action=allow protocol=UDP localport=25565 profile=any',
        "Открытие порта 25565 UDP на выход"
    )

    # 3. Оптимизация параметров TCP/IP под тяжелые пакеты модов
    execute_cmd(
        'netsh int tcp set global autotuninglevel=normal',
        "Включение автоподстройки размера окна TCP (Фикс зависания пакетов)"
    )
    execute_cmd(
        'netsh int tcp set global rss=enabled',
        "Включение масштабирования на стороне приема (RSS)"
    )
    execute_cmd(
        'netsh int tcp set global ecncapability=disabled',
        "Отключение ECN (Устраняет ложные потери пакетов на старых роутерах)"
    )

    # 4. Сброс сетевых кэшей (Очищает зависшие сессии Java)
    execute_cmd(
        'ipconfig /flushdns',
        "Очистка кэша DNS"
    )
    execute_cmd(
        'netsh int ip reset',
        "Сброс протокола IP в исходное состояние"
    )
    execute_cmd(
        'netsh winsock reset',
        "Полный сброс каталога Winsock (Сетевой сокет Windows)"
    )

    # 5. Принудительный перевод Java на протокол IPv4 через системный реестр
    # Это глобально решит проблему, даже если в лаунчере затерты аргументы
    execute_cmd(
        'setx _JAVA_OPTIONS "-Djava.net.preferIPv4Stack=true" /M',
        "Установка системного флага Java IPv4 в реестр ПК"
    )

    print("-" * 60)
    print("[ЗАВЕРШЕНО] Все сетевые службы перенастроены.")
    print("[КРИТИЧЕСКИ ВАЖНО] Для применения сброса Winsock необходимо перезагрузить компьютер!")
    print("=" * 60)

    # Плавный выход
    for i in range(5, 0, -1):
        print(f"Окно закроется автоматически через {i}... ", end="\r")
        time.sleep(1)


if __name__ == "__main__":
    # Установка кодировки консоли для корректного отображения кириллицы
    os.system('chcp 65001 > nul')

    if is_admin():
        run_advanced_optimization()
    else:
        print("[ДОСТУП] Запрос прав Администратора у пользователя...")
        # Перезапускаем этот же скрипт через оболочку Windows с запросом UAC прав
        script = os.path.abspath(sys.argv[0])
        params = " ".join(sys.argv[1:])
        try:
            ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, f'"{script}" {params}', None, 1)
        except Exception as e:
            print(f"[ОШИБКА] Не удалось получить права администратора: {e}")
            input("Нажмите Enter для выхода...")
