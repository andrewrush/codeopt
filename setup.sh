#!/bin/bash
# CodeOpt — установка зависимостей в Termux

echo "[CodeOpt] Установка зависимостей..."

pkg install -y python 2>/dev/null || echo "Python уже установлен"
pip install numpy 2>/dev/null || echo "NumPy уже установлен"

echo "[CodeOpt] Готово. Запуск: python demo.py"
