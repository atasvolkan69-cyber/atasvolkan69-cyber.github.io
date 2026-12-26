# Setzt genau ein Konto als Admin. Aufruf: python3 admin.py NUTZER-UID
import json,re,subprocess,sys,time,urllib.request
u=sys.argv[1]; assert re.fullmatch(r"[A-Za-z0-9]{20,40}",u),"UID stimmt nicht"
T=subprocess.check_output(["gcloud","auth","print-access-token"],text=True).strip()
f={"name":{"stringValue":"Ahmet"},"vk":{"stringValue":"ahmet"},"role":{"stringValue":"admin"},"active":{"booleanValue":True},"at":{"integerValue":str(int(time.time()*1000))}}
r=urllib.request.Request("https://firestore.googleapis.com/v1/projects/igl-proclubs/databases/(default)/documents/v11_users/"+u,data=json.dumps({"fields":f}).encode(),method="PATCH",headers={"Authorization":"Bearer "+T,"Content-Type":"application/json","x-goog-user-project":"igl-proclubs"})
print("ADMIN GESETZT",urllib.request.urlopen(r).status)
