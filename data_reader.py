from pathlib import Path


class DataReader:

    def __init__(self, filename):
        self.filename = Path(filename)

    def read(self, variant):
        for line in self.filename.read_text(encoding='utf-8-sig').splitlines():
            number, sep, values = line.partition('.')
            if not sep or number.strip() != str(variant):
                continue
            params = {}
            for item in values.split(';'):
                key, value = item.split('=', 1)
                params[key.strip()] = float(value.strip())
            d, fmin, fmax = (params[k] for k in ('D', 'fmin', 'fmax'))
            if not 0 < d or not 0 < fmin < fmax:
                raise ValueError('Некорректные исходные данные')
            return d, fmin, fmax
        raise ValueError(f'Вариант {variant} не найден')
