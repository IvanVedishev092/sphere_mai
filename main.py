from pathlib import Path
import argparse
import numpy as np
from data_reader import DataReader
from rcs_calculator import RCSCalculator
from plotter import Plotter
from result_writer import ResultWriter


def main():
    parser = argparse.ArgumentParser(description='ЭПР сферы, вариант 20')
    parser.add_argument('--no-show', action='store_true',
                        help='Не открывать окно графика')
    args = parser.parse_args()
    base = Path(__file__).resolve().parent
    diameter, fmin, fmax = DataReader(base / 'task_rcs_01.txt').read(20)
    frequencies = np.linspace(fmin, fmax, 1000)
    wavelengths, rcs = RCSCalculator(diameter).calculate(frequencies)
    ResultWriter().save(frequencies, wavelengths, rcs, base / 'result.xml')
    Plotter().plot(frequencies, rcs, base / 'rcs_plot.png',
                   show=not args.no_show)
    print('Результаты сохранены: result.xml, rcs_plot.png')


if __name__ == '__main__':
    main()
