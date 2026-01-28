from flask import Flask, render_template, Blueprint,request,redirect,url_for
from threading import Thread
import random
import csv
from .budbil import maxprofit,maxvikt,maxvolym,package,total_antal_paket, Total_straffavgift
import json
from .paket_json import analysera_paket
  
budbil_bp = Blueprint("budbil_bp", __name__)

@budbil_bp.route("/")
def budbil():
    return render_template(
        "index.html",
        maxprofit=maxprofit,
        maxvikt=maxvikt,
        maxvolym=maxvolym,  
    )


@budbil_bp.route("/billastning")
def budbilcalc():
    with open("static/bilar/budbilstatus.json", encoding="utf-8") as f:
        bilar = json.load(f) 
    with open("static/bilar/straff.json", encoding="utf-8") as s:
        straff = json.load(s) 
        straff = straff["straff"]
    return render_template("budbilar/budbilcalc.html", bilar=bilar,total_antal_paket=total_antal_paket,maxprofit=maxprofit,straff=straff,Total_straffavgift=Total_straffavgift)




@budbil_bp.route("/billastning/start", methods=["POST"])
def start_billastning():
    Thread(target=package, daemon=True).start()
    return redirect(url_for("budbil_bp.budbilcalc"))



@budbil_bp.route("/paketstatestik")
def statestik():
    utan = analysera_paket("static/bilar/paket_utan_bil.json","Utan bil")
    med = analysera_paket("static/bilar/paket_med_bil.json","Med bil")
    return render_template("budbilar/statestik.html",utan=utan,med=med)



@budbil_bp.route("/paketlista")
def paketlista():
    with open("static/bilar/paket_utan_bil.json","r",encoding="utf-8") as f:
        a = json.load(f)
    with open("static/bilar/paket_med_bil.json","r",encoding="utf-8") as fa:
        b = json.load(fa) 
    
    paket = (a + b)
    return render_template("budbilar/paket_lista.html",paket=paket)