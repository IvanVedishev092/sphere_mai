import matplotlib.pyplot as plt


class Plotter:

    def plot(self, frequencies, rcs, filename, show=True):
        fig, ax = plt.subplots(figsize=(9, 5))
        ax.plot(frequencies / 1e9, rcs, linewidth=1.6)
        ax.set_xlabel('Частота, ГГц')
        ax.set_ylabel('ЭПР, м²')
        ax.set_title('ЭПР идеально проводящей сферы (вариант 20)')
        ax.set_xlim(frequencies[0] / 1e9, frequencies[-1] / 1e9)
        ax.set_ylim(bottom=0)
        ax.grid(True, alpha=0.35)
        fig.tight_layout()
        fig.savefig(filename, dpi=200)
        if show:
            plt.show()
        plt.close(fig)
