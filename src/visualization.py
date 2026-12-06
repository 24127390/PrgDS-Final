import matplotlib.pyplot as plt
import seaborn as sns


def setup_plot_style():
    sns.set_theme(style="whitegrid", context="notebook")
    plt.rcParams["figure.figsize"] = (10, 5)
    plt.rcParams["axes.titlesize"] = 12
    plt.rcParams["axes.labelsize"] = 10


def finalize_plot(ax, title, xlabel, ylabel, legend_title=None):
    ax.set_title(title, pad=12, fontweight="bold")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if legend_title is not None and ax.get_legend() is not None:
        ax.get_legend().set_title(legend_title)
    plt.tight_layout()