import matplotlib
matplotlib.use("Agg") 

import matplotlib.pyplot as plt
import os

os.makedirs("static/status", exist_ok=True)



def save_img(value,total,name,ämne):


    labels = ["Vikt", "Remaining"]
    sizes = [value, total - value]

    fig, ax = plt.subplots()

    ax.pie(
        sizes,
        labels=labels,
        autopct="%1.1f%%",
        colors=["#2F6BFF", "#E6ECFF"],
        startangle=90
    )

    ax.set_title(f"{value} / {total} {ämne}")
    ax.axis("equal")

    fig.savefig(f"static/status/{name}.png", dpi=300)
    plt.close(fig)


def save_histogram_png(data, stat, namn):
    plt.hist(data, bins=10)

    if stat == "Vikt":
        plt.title(f"Histogram vikt {namn}")
        plt.xlabel("Vikt")
        filnamn = (f"static/status/hist_vikt_{namn}.png")

    elif stat == "Förtjanst":
        plt.title(f"Histogram förtjänst {namn}")
        plt.xlabel("Förtjänst")
        filnamn = (f"static/status/hist_fortjanst_{namn}.png")

    plt.ylabel("Antal paket")
    plt.savefig(filnamn)
    plt.close()


def save_fitness_curve_png(rows):
    gens = []
    fits = []
    for r in rows:
        gens.append(r["generation"])
        fits.append(r["fitness"])

    fig, ax = plt.subplots()
    ax.plot(gens, fits)
    ax.set_title("Bäst fitness per generation")
    ax.set_xlabel("Generation")
    ax.set_ylabel("Fitness")
    ax.grid(True)

    fig.savefig(f"static/status/fitness_curve.png", dpi=300)
    plt.close(fig)