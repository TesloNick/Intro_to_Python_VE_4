import sys
import os
import pytest

# ЗАПУСК -> pytest financial_test.py

# Короткая вставка для связи с ex03
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'ex03')))

from financial import get_financial_data

# 1. Проверка: является ли тип возвращаемого значения кортежем?
def test_return_type():
    result = get_financial_data('MSFT', 'Total Revenue')
    assert isinstance(result, tuple), "Результат должен быть кортежем (tuple)"

# 2. Проверка: будет ли возвращен общий доход для указанного тикера?
def test_revenue_content():
    result = get_financial_data('AAPL', 'Total Revenue')
    # Проверяем, что кортеж содержит название поля и данные (больше 1 элемента)
    assert result[0] == field
    assert len(result) > 1

# 3. Проверка: возникает ли исключение при недопустимом тикере?
def test_invalid_ticker_exception():
    with pytest.raises(Exception) as excinfo:
        get_financial_data('NON_EXISTENT_TICKER_123', 'Total Revenue')
    # Проверяем наличие ключевой фразы в ошибке
    assert "не существует" in str(excinfo.value)
