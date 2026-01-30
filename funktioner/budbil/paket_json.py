import json
import pandas as pd
from ..data.png import save_histogram_png

def analysera_paket(filnamn,name):
    with open(filnamn, encoding="utf-8") as f:
        data = json.load(f)

    df = pd.DataFrame(data)

    vikt = df["vikt"]
    fortjanst = df["fortjanst"]

    save_histogram_png(vikt, "Vikt", name)
    save_histogram_png(fortjanst, "Förtjanst", name)

    statistik = {
        "medel_vikt": vikt.mean(),
        "varians_vikt": vikt.var(),
        "std_vikt": vikt.std(),

        "medel_fortjanst": fortjanst.mean(),
        "varians_fortjanst": fortjanst.var(),
        "std_fortjanst": fortjanst.std(),
    }

    return statistik


if __name__ == '__main__':
    utan = analysera_paket("static/bilar/paket_utan_bil.json","Utan bil")
    med = analysera_paket("static/bilar/paket_med_bil.json","Med bil")

