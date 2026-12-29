
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

from IPython.display import display
from matplotlib.ticker import StrMethodFormatter, MaxNLocator


def plot_target_distribution(target_counts):
    """
    Pokazuje rozkład wartości zmiennej docelowej.
    """

    fig, ax = plt.subplots(figsize=(8, 5))

    bars = ax.bar(
        ["Spłacone (0)", "Nie spłacone (1)"],
        target_counts,
        width=0.55
    )

    ax.set_title(
        "Rozkład zmiennej docelowej (target)",
        fontsize=14,
        fontweight="bold",
        pad=15
    )
    ax.set_xlabel("Status klienta", fontsize=12)
    ax.set_ylabel("Liczba obserwacji", fontsize=12)

    ax.yaxis.set_major_formatter(
        StrMethodFormatter("{x:,.0f}")
    )

    plt.tight_layout()
    plt.show()


def plot_numerical_distribution(
    data,
    columns,
    months=None,
    variable_name="Wartość",
    bins=40,
    ncols=3
):
    """
    Rysuje histogramy dla zmiennych wraz z liniami średniej i mediany.
    """

    nrows = int(np.ceil(len(columns) / ncols))

    fig, axes = plt.subplots(
        nrows=nrows,
        ncols=ncols,
        figsize=(ncols * 5, nrows * 4)
    )

    axes = np.array(axes).reshape(-1)

    for ax, column in zip(axes, columns):
        values = data[column]
        mean_value = values.mean()
        median_value = values.median()

        ax.hist(
            values,
            bins=bins,
            edgecolor="skyblue",
            alpha=0.7
        )

        ax.axvline(
            mean_value,
            color="red",
            linestyle="--",
            label=f"Średnia: {mean_value:.2f}"
        )

        ax.axvline(
            median_value,
            color="green",
            linestyle="--",
            label=f"Mediana: {median_value:.2f}"
        )

        month = months.get(column) if months else None
        title = f"{column} - {month}" if month else column

        ax.set_title(
            title,
            fontsize=12,
            fontweight="bold"
        )
        ax.set_xlabel(variable_name, fontsize=10)
        ax.set_ylabel("Liczba obserwacji", fontsize=10)

        ax.xaxis.set_major_formatter(
            StrMethodFormatter("{x:,.0f}")
        )
        ax.xaxis.set_major_locator(MaxNLocator(nbins=5))
        ax.tick_params(axis="x", labelrotation=30)

        for label in ax.get_xticklabels():
            label.set_horizontalalignment("right")

        ax.legend(fontsize=8)

    for empty_ax in axes[len(columns):]:
        empty_ax.remove()

    sns.despine()
    plt.tight_layout()
    plt.show()


def plot_boxplots(
    data,
    columns,
    months=None,
    variable_name="Wartość",
    ncols=2
):
    """
    Rysuje wykresy pudełkowe dla wskazanych zmiennych.
    """

    nrows = int(np.ceil(len(columns) / ncols))

    fig, axes = plt.subplots(
        nrows=nrows,
        ncols=ncols,
        figsize=(ncols * 5, nrows * 4)
    )

    axes = np.array(axes).reshape(-1)

    for ax, column in zip(axes, columns):
        sns.boxplot(
            x=data[column],
            ax=ax
        )

        month = months.get(column) if months else None
        title = f"{column} - {month}" if month else column

        ax.set_title(
            title,
            fontsize=12,
            fontweight="bold"
        )
        ax.set_xlabel(variable_name, fontsize=10)

        ax.xaxis.set_major_formatter(
            StrMethodFormatter("{x:,.0f}")
        )
        ax.xaxis.set_major_locator(MaxNLocator(nbins=5))
        ax.tick_params(axis="x", labelrotation=30)

        for label in ax.get_xticklabels():
            label.set_horizontalalignment("right")

    for empty_ax in axes[len(columns):]:
        empty_ax.remove()

    sns.despine()
    plt.tight_layout()
    plt.show()


def plot_correlation_heatmap(
    data,
    method="pearson",
    title="Macierz korelacji",
    figsize=(12, 10)
):
    """
    Tworzy mapę cieplną korelacji między wskazanymi zmiennymi.
    """

    correlation_matrix = data.corr(method=method)

    mask = np.triu(
        np.ones_like(correlation_matrix, dtype=bool)
    )

    plt.figure(figsize=figsize)

    sns.heatmap(
        correlation_matrix,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        center=0,
        vmin=-1,
        vmax=1,
        mask=mask,
        square=True,
        linewidths=0.5
    )

    plt.title(
        title,
        fontsize=16,
        fontweight="bold",
        pad=15
    )

    plt.tight_layout()
    plt.show()


def plot_default_rate_by_category(
    data,
    column,
    target="default payment next month",
    labels=None
):
    """
    Pokazuje odsetek niewypłacalności
    w poszczególnych kategoriach zmiennej.
    """

    results = (
        data.groupby(column, observed=True)[target]
        .agg(["mean", "count"])
        .reset_index()
    )

    results["Odsetek niewypłacalności (%)"] = (
        results["mean"] * 100
    )

    results = results.rename(
        columns={"count": "Liczba klientów"}
    )

    # Zamiana kodów kategorii na opisy
    if labels:
        results["Opis kategorii"] = (
            results[column]
            .map(labels)
            .fillna(results[column].astype(str))
        )
    else:
        results["Opis kategorii"] = (
            results[column].astype(str)
        )

    fig, ax = plt.subplots(figsize=(9, 4.5))

    sns.barplot(
        data=results,
        x="Opis kategorii",
        y="Odsetek niewypłacalności (%)",
        ax=ax
    )

    for i, row in results.iterrows():
        ax.text(
            i,
            row["Odsetek niewypłacalności (%)"] + 0.5,
            f'{row["Odsetek niewypłacalności (%)"]:.1f}%\n'
            f'n={row["Liczba klientów"]:,}',
            ha="center",
            fontsize=9
        )

    ax.set_title(
        f"Niewypłacalność według {column}",
        fontweight="bold"
    )
    ax.set_xlabel("Kategoria")
    ax.set_ylabel("Odsetek niewypłacalności (%)")

    ax.tick_params(axis="x", rotation=20)

    for label in ax.get_xticklabels():
        label.set_horizontalalignment("right")

    sns.despine()
    plt.tight_layout()
    plt.show()

    display(
        results[
            [
                column,
                "Opis kategorii",
                "Liczba klientów",
                "Odsetek niewypłacalności (%)"
            ]
        ].round(2)
    )


def plot_default_rate_by_pay_status(
    data,
    columns,
    months,
    target="default payment next month"
):
    """
    Pokazuje odsetek niewypłacalności
    w poszczególnych kategoriach statusu płatności.
    """

    ncols = 2
    nrows = int(np.ceil(len(columns) / ncols))

    fig, axes = plt.subplots(
        nrows=nrows,
        ncols=ncols,
        figsize=(14, nrows * 4),
        squeeze=False
    )

    axes = axes.flatten()

    for ax, column in zip(axes, columns):
        results = (
            data.groupby(column, observed=True)[target]
            .agg(["mean", "count"])
            .reset_index()
            .sort_values(column)
        )

        results["default_rate"] = results["mean"] * 100

        # Zamiana kodów kategorii na opisy
        # results["Opis kategorii"] = results[column].map(pay_status_labels).fillna(results[column].astype(str))

        sns.barplot(
            data=results,
            x=column,
            y="default_rate",
            ax=ax
        )

        for i, row in results.reset_index(drop=True).iterrows():
            ax.text(
                i,
                row["default_rate"] + 0.5,
                f'{row["default_rate"]:.1f}%\n'
                f'n={row["count"]:,}',
                ha="center",
                va="bottom",
                fontsize=9
            )

        ax.set_title(
            f"{column} - {months[column]}",
            fontweight="bold"
        )
        ax.set_xlabel("Status spłaty")
        ax.set_ylabel("Odsetek niewypłacalności (%)")
        ax.tick_params(axis="x", rotation=0)

    # Usunięcie niewykorzystanych osi
    for empty_ax in axes[len(columns):]:
        empty_ax.remove()

    plt.tight_layout()
    plt.show()
