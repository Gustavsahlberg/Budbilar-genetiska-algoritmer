from flask import render_template, Blueprint,redirect,url_for
from threading import Thread
from collections import defaultdict
import json
from funktioner.budbil.paket_json import analysera_paket
from funktioner.budbil.budbil import maxfortjanst,maxvikt,maxvolym,package,total_antal_paket, Total_straffavgift
  
budbil_bp = Blueprint("budbil_bp", __name__)

@budbil_bp.route("/")
def budbil():
    return render_template(
        "index.html",
        maxfortjanst=maxfortjanst,
        maxvikt=maxvikt,
        maxvolym=maxvolym,  
    )


@budbil_bp.route("/billastning")
def budbilcalc():
    with open("static/bilar/budbilstatus.json", encoding="utf-8") as f:
        bilar = json.load(f) 
    with open("static/bilar/fitness.json", encoding="utf-8") as s:
        fitness_data = json.load(s) 
    
    fitness = fitness_data["fitness"]
    straff_kvar_lager = fitness_data.get("straff_lager", 0)

    with open("static/bilar/paket_utan_bil.json","r",encoding="utf-8") as f:
        paket_utan_bil = json.load(f)
    with open("static/bilar/paket_med_bil.json","r",encoding="utf-8") as fa:
        b = json.load(fa)
    paket_med_bil = defaultdict(list)
    for bil in b:
        paket_med_bil[bil["bil"]].append(bil)
        
    return render_template(
        "budbilar/budbilcalc.html", 
        bilar=bilar,
        total_antal_paket=total_antal_paket,
        maxfortjanst=maxfortjanst,
        fitness=fitness,
        Total_straffavgift=Total_straffavgift,
        paket_utan_bil=paket_utan_bil,
        paket_med_bil=paket_med_bil,
        straff_kvar_lager=straff_kvar_lager
        )




@budbil_bp.route("/billastning/start", methods=["POST"])
def start_billastning():
    Thread(target=package, daemon=True).start()
    return redirect(url_for("budbil_bp.budbilcalc"))



@budbil_bp.route("/paketstatestik")
def statestik():
    utan = analysera_paket("static/bilar/paket_utan_bil.json","Utan bil")
    med = analysera_paket("static/bilar/paket_med_bil.json","Med bil")
    return render_template("budbilar/statestik.html",utan=utan,med=med)
