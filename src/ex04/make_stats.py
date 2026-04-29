import cProfile
import pstats
from financial import get_financial_data

# Создаем объект профилировщика
pr = cProfile.Profile()
pr.enable()

# Запускаем твою функцию (без сна!)
try:
    get_financial_data('MSFT', 'Total Revenue')
except Exception:
    pass

pr.disable()

# Сохраняем результат в файл через pstats
with open('pstats-cumulative.txt', 'w') as f:
    # Передаем поток вывода 'f' в pstats
    ps = pstats.Stats(pr, stream=f)
    # Сортируем по кумулятивному времени и печатаем топ-5
    ps.sort_stats('cumulative').print_stats(5)
