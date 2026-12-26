# Ersetzt in den laufenden Datenbank-Regeln nur den Termine-Abschnitt am Ende.
import json,os,subprocess,sys,urllib.request
T=subprocess.check_output(["gcloud","auth","print-access-token"],text=True).strip()
def g(p): return json.load(urllib.request.urlopen(urllib.request.Request("https://firebaserules.googleapis.com/v1/"+p,headers={"Authorization":"Bearer "+T,"x-goog-user-project":"igl-proclubs"})))
r=g(g("projects/igl-proclubs/releases/cloud.firestore")["rulesetName"])["source"]["files"][0]["content"]
if not os.path.exists("alt.rules"): open("alt.rules","w").write(r)
m=[k for k in ("    // ── Anubis eSport: Termine","    // ── Volkans 11: Login") if k in r]
if len(m)!=1 or r.count(m[0])!=1: sys.exit("ABBRUCH: Abschnitt nicht eindeutig gefunden")
kopf,rest=r.split(m[0]); 
if rest.count("match /")!=(3 if "Anubis" in m[0] else 4): sys.exit("ABBRUCH: Regeln wurden inzwischen geaendert")
open("neu.rules","w").write(kopf+open("v11.rules").read()); print("Regeln vorbereitet, alte gesichert in alt.rules")
