# myip — утилита для отображения IP адресов

Простая утилита, которая показывает локальные и внешний IP адреса компьютера во всплывающем окне Windows.

## Возможности
- Показывает все локальные IPv4 адреса (без IPv6 и loopback)
- Показывает внешний IP адрес (через api.ipify.org)
- Стандартное всплывающее окно Windows — без лишних консолей

## Использование
Просто запустите `myip.exe` двойным кликом.

## Сборка из исходников
Требуется Python 3.8+
```bash
pip install pyinstaller
python -m PyInstaller --onefile --windowed myip.py
```

---

# myip — IP address utility

A simple utility that displays local and external IP addresses in a Windows popup window.

## Features
- Shows all local IPv4 addresses (no IPv6, no loopback)
- Shows external IP address (via api.ipify.org)
- Standard Windows message box — no console window

## Usage
Just double-click `myip.exe`.

## Build from source
Requires Python 3.8+
```bash
pip install pyinstaller
python -m PyInstaller --onefile --windowed myip.py
```
