
import requests
import re
import time
import json
# config 
webhook =  "" #DISCORD WEBHOOK
webhook_placzek = "" #DISCORD WEBHOOK do log channel
nmbr = 2239 
lekcja = {}
nauczyciele = []
klasy = []
sent = False
do_sprawdzenia = ["4d LO","4c LO","4 LO (1)","4 LO (2)","2c LO"] 


with open("headers.json", "r") as f: #tom foolery zeby nie wiedziala strona ze to bot
    heads = json.loads(f.read())
    f.close()

def ostatnie():
    f = open("last.txt", "r")
    nmbr  = f.read().strip()
    f.close()
    return nmbr

def save_nmbr(num):
    f = open("last.txt", "w")
    f.write(str(num))
    f.close()

def check_g(html):
    if ('Strona nie została znaleziona.' in html):
        return False
    else:
        return True
    
def listToString(s):
    str1 = " "
    return (str1.join(s))

def get_latest_day():
    r = requests.get('https://xyz.abc/?page_id=504', headers=heads) # URL zmienione na xyz.abc zeby nie leakowac :D
    txt = r.text
    split = txt.split('https://xyz.abc/zmiany-w-planie-na-dzien')
    txt = listToString(split[1])
    split = txt.split('"')
    return split[0].replace(" ","")

def send_dcmsg(msg):
    data = {"content": msg}
    requests.post(webhook, json=data)

def send_placz(numer):
    data = {"content": f"Bot się wylał na numerze strony {numer}"}
    requests.post(webhook_placzek, json=data)

def rem_html(str):
    clean = re.compile('<.*?>')
    return re.sub(clean, '', str)

def idiot(str):
    clean = re.compile('width=".*?">')
    return re.sub(clean, '', str)

########################################################################

nmbr = get_latest_day()  
url = f'https://xyz.abc/zmiany-w-planie-na-dzien{nmbr}'
r = requests.get(url,headers=heads)
if(check_g(r.text)):
    if(not nmbr == ostatnie()):
        save_nmbr(nmbr)
        a = r.text.split("<table")
        for j in a:
            if ("<table" in j):
                pass
            else:
                a.remove(j)
                b = a[0]
                b = b.split("<tr>")
        for i in b:
            if ("<td" in i):
                pass
            else:
                pass
                b.remove(i)
        for x in b:
            if ('width="607"' in x):
                nauczyciele.append(x)
            elif('width="122"' in x):
                klasy.append(x)
        for  nazwa in do_sprawdzenia:
            zzz = f"___{nazwa}___**:** " 
            for es in klasy:
                if(nazwa in es):
                    kox = es.split('</tbody>')
                    kox = kox[0].split('<td')
                    zzz += f"**\nLekcja {idiot(rem_html(kox[1]))}**  {idiot(rem_html(kox[3]))}  **{idiot(rem_html(kox[4]))}**" 
            if (zzz !=f"___{nazwa}___**:** "):  
                send_dcmsg(zzz)  
                print(zzz)
                sent = True
    else:
        print("u already scraped")
else:
    print("page not found 404")  
    send_placz(nmbr)
if sent:
    pass 
print("closing in 5 seconds")
time.sleep(5)    

