import customtkinter as ctk
import sqlite3
from tkinter import messagebox, simpledialog
import re
from datetime import datetime

limonade_nevek = []#['Hagyományos', 'Epres', 'Almás', 'Gyömbéres']
hozzavalok = []#["Citromlé", "Cukor", "Eper", "Alma", "Gyömbér"]
arak = []#[400, 500, 500, 600]

hagyomanyos = "Hagyományos Limonádé:\nHozzávalók: Citromlé:10 ml/dl, Cukor:10 g/dl\nÁr: 400Ft/dl"
epres = "Epres Limonádé:\nHozzávalók: Eper:15 ml/dl, Citromlé:10ml/dl, Cukor:8 g/dl\nÁr: 500Ft/dl"
almas = "Almás Limonádé:\nHozzávalók: Alma:15 ml/dl, Citromlé:10ml/dl, Cukor:8 g/dl\nÁr: 500Ft/dl"
gyomberes = "Gyömbéres Limonádé:\nHozzávalók: Gyömbér:15 ml/dl, Citromlé:10 ml/dl, Cukor:10 g/dl\nÁr: 600Ft/dl"

receptek = []

try:
    with open('limonade.txt', 'r', encoding='utf-8') as f:
        for sor in f:
            sor = sor.strip().split(',')
            limonade_nevek.append(sor[0])
            for i in sor[1:-1]:
                i = i.split(':')
                if i[0] not in hozzavalok:
                    hozzavalok.append(i[0])
            arak.append(int(sor[-1]))
            recept = f"{sor[0]} Limonádé:\nHozzávalók: {', '.join(sor[1:-1])}\nÁr: {sor[-1]}Ft/dl"
            receptek.append(recept)
except FileNotFoundError:
    with open('limonade.txt', 'w', encoding='utf-8') as f:
        data = f"""Hagyományos,Citromlé:10:ml/dl,Cukor:10:g/dl,400\nEpres,Eper:15:ml/dl,Citromlé:10:ml/dl,Cukor:8:g/dl,500\nAlmás,Alma:15:ml/dl,Citromlé:10:ml/dl,Cukor:8:g/dl,500\nGyömbéres,Gyömbér:15:ml/dl,Citromlé:10:ml/dl,Cukor:10:g/dl,600"""
        print(data, file=f)
        receptek.append(hagyomanyos)
        receptek.append(epres)
        receptek.append(almas)
        receptek.append(gyomberes)

        limonade_nevek = ['Hagyományos', 'Epres', 'Almás', 'Gyömbéres']
        hozzavalok = ["Citromlé", "Cukor", "Eper", "Alma", "Gyömbér"]
        arak = [400, 500, 500, 600]

# raktár létrehozása
penz = 0
raktar = {}

try:
    with open('raktar.txt', 'r', encoding = 'utf-8') as f:
        for sor in f:
            sor = sor.strip().split(',')
            if sor [0] == 'pénz':
                penz = int(sor[1])
            else:
                raktar[sor[0]] = float(sor[1])
except FileNotFoundError:
    with open('raktar.txt', 'w', encoding = 'utf-8') as f:
        for i in hozzavalok:
            print(f'{i},50', file=f)
            raktar[i] = 50
        print("pénz, 100000", file=f)
        penz = 100000

#--------------------------------------függvények--------------------------------------------------
#sql adatbázis létrehozása
def sql():
    conn = sqlite3.connect("limonadek.db")  
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS bevetel (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                idopont TEXT,
                nev TEXT,
                mennyiseg INTEGER,
                ar INTEGER
                );
    """)
    cur.execute("""
       CREATE TABLE IF NOT EXISTS kiadas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                idopont TEXT,
                nev TEXT,
                mennyiseg INTEGER,
                ar INTEGER
                ); 
    """)

# alapanyagok ellenőrzése és raktárbó levétele
def recept(limonade, szorzo):
    vissza = True
    with open('limonade.txt', 'r', encoding='utf-8') as f:
        for sor in f:
            sor = sor.strip().split(',')
            if limonade == sor[0]:
                for i in sor[1:-1]:
                    i = i.split(':')
                    if raktar[i[0]] < szorzo*(int(i[1])/1000):
                        return False
                    else:
                        raktar[i[0]] -= szorzo*(int(i[1])/1000)
    return vissza

# nem szükséges widgetek eltüntetése
def eltuntet(state):
    if state == 1:
        kiadas_button.place_forget()
    if state == 2:
        bevetel_button.place_forget()
    bevetel_list_button.place_forget()
    kiadas_list_button.place_forget()
    keszlet_list_button.place_forget()
    limonade_list_button.place_forget()
    egyenleg_button.place_forget()
    bev_lista.place_forget()
    ki_lista.place_forget()
    lim_lista.place_forget()
    egyenleg_label.place_forget()
    keszlet_label.place_forget()
    hagyomanyos_label.place_forget()
    epres_label.place_forget()
    almas_label.place_forget()
    gyomberes_label.place_forget()
    uj_limonade_button.place_forget()
    torles_button.place_forget()
    torles_vegrehajtas.place_forget()
    torles_input.place_forget()
    torles_label.place_forget()
    torles_button2.place_forget()
    torles_vegrehajtas2.place_forget()
    uj_nev.place_forget()
    uj_hozzavalok.place_forget()
    uj_ar.place_forget()
    keszlet_lista.place_forget()

    uj_nev_label.place_forget()
    uj_hozzavalok_label.place_forget()
    uj_ar_label.place_forget()

    uj_mennyiseg.place_forget()
    uj_mennyiseg_label.place_forget()

    uj_limonade_mentes_button.place_forget()

# szükséges widgetek megjelenítése
def megjelenit():
    bevetel_button.place(x = 50, y = 60)
    kiadas_button.place(x = 50, y = 100)
    bevetel_list_button.place(x = 50, y = 140)
    kiadas_list_button.place(x = 50, y = 180)
    keszlet_list_button.place(x = 50, y = 220)
    limonade_list_button.place(x = 50, y = 260)
    egyenleg_button.place(x = 50, y = 300)

# bevétel gombhoz tartozó függvény
def bevetel():
    bevetel_input.place(x = 370, y = 60)
    bevetel_input2.place(x = 370, y = 100)
    bevetel_input3.place(x = 370, y = 140)
    bevetel_input4.place(x = 370, y = 180)

    submit_button_bev.place(x = 700, y = 60)

    bev_ido_label.place(x = 215, y = 60)
    bev_nev_label.place(x = 215, y = 100)
    bev_mennyi_label.place(x = 215, y = 140)
    bev_ar_label.place(x = 215, y = 180)

    eltuntet(1)

# kiadás gombhoz tartozó függvény
def kiadas():
    kiadas_input.place(x = 370, y = 100)
    kiadas_input2.place(x = 370, y = 140)
    kiadas_input3.place(x = 370, y = 180)
    kiadas_input4.place(x = 370, y = 220)

    submit_button_ki.place(x = 700, y = 100)

    ki_ido_label.place(x = 215, y = 100)
    ki_nev_label.place(x = 215, y = 140)
    ki_mennyi_label.place(x = 215, y = 180)
    ki_ar_label.place(x = 215, y = 220)

    eltuntet(2)

# bevétel listázása gombhoz tartozó függvény
def kiirasok():
    torles_button.place(x=800, y=100)
    ki_lista.place_forget()
    egyenleg_label.place_forget()
    keszlet_label.place_forget()
    hagyomanyos_label.place_forget()
    epres_label.place_forget()
    almas_label.place_forget()
    gyomberes_label.place_forget()
    uj_limonade_button.place_forget()
    torles_input.place_forget()
    torles_vegrehajtas.place_forget()
    torles_label.place_forget()
    torles_vegrehajtas2.place_forget()
    torles_button2.place_forget()
    lim_lista.place_forget()
    keszlet_lista.place_forget()
    uj_mennyiseg.place_forget()
    uj_mennyiseg_label.place_forget()

    conn = sqlite3.connect("limonadek.db")  
    cur = conn.cursor()
    cur.execute("""SELECT * FROM bevetel
                ORDER BY idopont""")
    eredmeny = cur.fetchall()

    main_label.configure(text=eredmeny)

    #Scrollable listaba helyezzük az adatot
    for i in bev_lista.winfo_children():
        i.destroy()

    for i in eredmeny:
        bev_label = ctk.CTkLabel(bev_lista, text=i)
        bev_label.pack(anchor="w")
    bev_lista.place(x=280, y=60)

#kiadások listázása gombhoz tartozó függvény
def kiirasok2():
    torles_button2.place(x=800, y=100)
    bev_lista.place()
    egyenleg_label.place_forget()
    keszlet_label.place_forget()
    hagyomanyos_label.place_forget()
    epres_label.place_forget()
    almas_label.place_forget()
    gyomberes_label.place_forget()
    uj_limonade_button.place_forget()
    torles_button.place_forget()
    torles_vegrehajtas.place_forget()
    torles_vegrehajtas2.place_forget()
    torles_input.place_forget()
    torles_label.place_forget()
    lim_lista.place_forget()
    keszlet_lista.place_forget()
    uj_mennyiseg.place_forget()
    uj_mennyiseg_label.place_forget()

    conn = sqlite3.connect("limonadek.db")  
    cur = conn.cursor()
    cur.execute("""SELECT * FROM kiadas
                ORDER BY idopont""")
    eredmeny = cur.fetchall()

    #Scrollable listaba helyezzük az adatot
    for i in ki_lista.winfo_children():
        i.destroy()

    for i in eredmeny:
        ki_label = ctk.CTkLabel(ki_lista, text=i)
        ki_label.pack(anchor="w")
    ki_lista.place(x=280, y=60)

#bevétel mentése az sql adatbázisba
def mentes():
    global penz
    megjelenit()

    #bevétel input leolvasása
    ido = bevetel_input.get()
    nev = bevetel_input2.get()
    mennyiseg = bevetel_input3.get()
    ar = bevetel_input4.get()
    helyes_adatbevitel = True

    #bevitel helyesség ellenőrzés
    pattern = r"^\d{4}-\d{2}-\d{2}$"
    if not re.match(pattern, ido):
        helyes_adatbevitel = False
        messagebox.showerror("Hibás dátum", "A dátum formátuma: ÉÉÉÉ-HH-NN.")
    else:
        try:
            datetime.strptime(ido, r"%Y-%m-%d")
        except ValueError:
            helyes_adatbevitel = False
            messagebox.showerror("Hibás dátum", "Érvénytelen dátum")
    if nev not in limonade_nevek:
        helyes_adatbevitel = False
        messagebox.showerror("Hibás limonádé név", f"Válassz: {limonade_nevek[0]}, {limonade_nevek[1]}, {limonade_nevek[2]}, {limonade_nevek[3]}")
    if not mennyiseg.isdigit():
        helyes_adatbevitel = False
        messagebox.showerror("Hibás mennyiség", "Pl: 6")
    if not ar.isdigit():
        helyes_adatbevitel = False
        messagebox.showerror("Hibás ár", "Pl: 7")
    conn = sqlite3.connect("limonadek.db")  
    cur = conn.cursor()
    if helyes_adatbevitel:
        #SQL bevétel táblába mentése
        cur.execute(f"""
            INSERT INTO bevetel (idopont, nev, mennyiseg, ar) VALUES("{ido}", "{nev}", {mennyiseg}, {ar});
        """)
        #rekord mentése és raktár módosítása
        if recept(nev, int(mennyiseg)):
            conn.commit()
            penz += int(ar)
            with open('raktar.txt', 'w', encoding = 'utf-8') as f:
                for i in raktar:
                    print(f"{i},{raktar[i]}", file=f)
                print(f"pénz, {penz}", file=f)
        else:
            messagebox.showerror("Raktár hiány!", "Nincs elég alapanyag")

    submit_button_bev.place_forget()

    bevetel_input.place_forget()
    bevetel_input.delete(0, ctk.END)
    bevetel_input2.place_forget()
    bevetel_input2.delete(0, ctk.END)
    bevetel_input3.place_forget()
    bevetel_input3.delete(0, ctk.END)
    bevetel_input4.place_forget()
    bevetel_input4.delete(0, ctk.END)

    bev_ido_label.place_forget()
    bev_nev_label.place_forget()
    bev_mennyi_label.place_forget()
    bev_ar_label.place_forget()
    submit_button_bev.place_forget()

    print(ido, nev, mennyiseg, ar)

# kiadások mentése az sql adatbázisba
def mentes2():
    global penz
    megjelenit()
    #kiadas entry-k tarolasa
    ido = kiadas_input.get()
    nev = kiadas_input2.get()
    mennyiseg = kiadas_input3.get()
    ar = kiadas_input4.get()

    helyes_adatbevitel = True
    pattern = r"^\d{4}-\d{2}-\d{2}$"
    if not re.match(pattern, ido):
        helyes_adatbevitel = False
        messagebox.showerror("Hibás dátum", "A dátum formátuma: ÉÉÉÉ-HH-NN.")
    else:
        try:
            datetime.strptime(ido, r"%Y-%m-%d")
        except ValueError:
            helyes_adatbevitel = False
            messagebox.showerror("Hibás dátum", "Érvénytelen dátum")
    if nev not in hozzavalok:
        helyes_adatbevitel = False
        messagebox.showerror("Hibás hozzávaló név", f"Válassz: {hozzavalok[0]}, {hozzavalok[1]}, {hozzavalok[2]}, {hozzavalok[3]}, {hozzavalok[4]}")
    if not mennyiseg.isdigit():
        helyes_adatbevitel = False
        messagebox.showerror("Hibás mennyiség", "Pl: 6")
    if not ar.isdigit():
        helyes_adatbevitel = False
        messagebox.showerror("Hibás ár", "Pl: 7")

    conn = sqlite3.connect("limonadek.db")  
    cur = conn.cursor()
    if helyes_adatbevitel:
        #SQL bevétel táblába mentése
        cur.execute(f"""
            INSERT INTO kiadas (idopont, nev, mennyiseg, ar) VALUES("{ido}", "{nev}", {mennyiseg}, {ar});
        """)
        #rekord mentése
        conn.commit()
        penz -= int(ar)
        raktar[nev] += int(mennyiseg)
        with open('raktar.txt', 'w', encoding = 'utf-8') as f:
                for i in raktar:
                    print(f"{i},{raktar[i]}", file=f)
                print(f"pénz, {penz}", file=f)

    submit_button_ki.place_forget()

    kiadas_input.place_forget()
    kiadas_input.delete(0, ctk.END)
    kiadas_input2.place_forget()
    kiadas_input2.delete(0, ctk.END)
    kiadas_input3.place_forget()
    kiadas_input3.delete(0, ctk.END)
    kiadas_input4.place_forget()
    kiadas_input4.delete(0, ctk.END)

    ki_ido_label.place_forget()
    ki_nev_label.place_forget()
    ki_mennyi_label.place_forget()
    ki_ar_label.place_forget()
    submit_button_ki.place_forget()
    
    print(ido, nev, mennyiseg, ar)

# egyenleg lekérdezéséhez tartozó függvény
def egyenleg():
    bev_lista.place_forget()
    ki_lista.place_forget()
    keszlet_label.place_forget()
    hagyomanyos_label.place_forget()
    epres_label.place_forget()
    almas_label.place_forget()
    gyomberes_label.place_forget()
    uj_limonade_button.place_forget()
    torles_button.place_forget()
    torles_vegrehajtas.place_forget()
    torles_input.place_forget()
    torles_label.place_forget()
    torles_vegrehajtas2.place_forget()
    torles_button2.place_forget()
    lim_lista.place_forget()
    keszlet_lista.place_forget()
    uj_mennyiseg.place_forget()
    uj_mennyiseg_label.place_forget()

    conn = sqlite3.connect("limonadek.db")
    cur = conn.cursor()
    cur.execute("""
                SELECT SUM(ar) FROM bevetel
                """)
    bev = cur.fetchall()
    cur.execute("""
                SELECT SUM(ar) FROM kiadas
                """)
    ki = cur.fetchall()
    bev = bev[0][0]
    ki = ki[0][0]

    if not bev:
        print("nem volt még bevételed")
    elif not ki:
        print("nem volt még kiadásod")
    else:
        egyenleg_label.configure(text=f"Bevétel:\t\t{bev}Ft\n\nKiadas:\t\t{ki}Ft\n\nEgyenleg:\t\t{bev-ki}Ft", justify="left", font=("Georgia", 28))
        egyenleg_label.place(x=350, y=100)

#készlet megjelenítése
def keszlet():
    bev_lista.place_forget()
    ki_lista.place_forget()
    egyenleg_label.place_forget()
    hagyomanyos_label.place_forget()
    epres_label.place_forget()
    almas_label.place_forget()
    gyomberes_label.place_forget()
    uj_limonade_button.place_forget()
    torles_button.place_forget()
    torles_vegrehajtas.place_forget()
    torles_input.place_forget()
    torles_label.place_forget()
    torles_vegrehajtas2.place_forget()
    torles_button2.place_forget()
    lim_lista.place_forget()
    uj_mennyiseg.place_forget()
    uj_mennyiseg_label.place_forget()

    #keszlet_label.configure(text=f"Raktár:\n\nAlma:\t\t{raktar['Alma']} kg\n\nEper:\t\t{raktar['Eper']} kg\n\nGyömbér:\t\t{raktar['Gyömbér']} kg\n\nCitromlé:\t\t{raktar['Citromlé']} l\n\nCukor:\t\t{raktar['Cukor']} kg", justify="left", font=("Georgia", 28))
    #keszlet_label.place(x=350, y=100)

    for i in keszlet_lista.winfo_children():
        i.destroy()
    
    for i in hozzavalok:
        if i == "Citromlé":
            kesz_label = ctk.CTkLabel(keszlet_lista, text=f"{i}: {raktar[i]}l", font=('Arial', 14))
        else:
            kesz_label = ctk.CTkLabel(keszlet_lista, text=f"{i}: {raktar[i]}kg", font=('Arial', 14))
        kesz_label.pack(anchor="w")
    keszlet_lista.place(x=250, y = 60)

# Választható limonádék megjelenítése
def limonade():
    bev_lista.place_forget()
    ki_lista.place_forget()
    egyenleg_label.place_forget()
    keszlet_label.place_forget()
    torles_button.place_forget()
    torles_vegrehajtas.place_forget()
    torles_input.place_forget()
    torles_label.place_forget()
    torles_vegrehajtas2.place_forget()
    torles_button2.place_forget()
    keszlet_lista.place_forget()
    uj_mennyiseg.place_forget()
    uj_mennyiseg_label.place_forget()

    #hagyomanyos_label.place(x=350, y=60)
    #epres_label.place(x=350, y=160)
    #almas_label.place(x=350, y=260)
    #gyomberes_label.place(x=350, y=360)

    for i in lim_lista.winfo_children():
        i.destroy()

    for i in receptek:
        lim_label = ctk.CTkLabel(lim_lista, text=f"{i}\n")
        lim_label.pack()
    lim_lista.place(x=250, y=60)
    uj_limonade_button.place(x=750, y=60)


#új limonádé felvétele

def uj_limonade():
    eltuntet(1)
    eltuntet(2)
    
    uj_nev.place(x = 500, y = 100)
    uj_hozzavalok.place(x = 500, y = 140)
    uj_mennyiseg.place(x = 500, y = 180)
    uj_ar.place(x = 500, y = 220)

    uj_nev_label.place(x = 100, y = 100)
    uj_hozzavalok_label.place(x = 100, y = 140)
    uj_mennyiseg_label.place(x = 100, y = 180)
    uj_ar_label.place(x = 100, y = 220)

    uj_limonade_mentes_button.place(x = 850, y = 100)

#új limonádé mentése

def uj_limo_mentes():
    nev = uj_nev.get()
    hozz = uj_hozzavalok.get()
    ar = uj_ar.get()
    mennyiseg = uj_mennyiseg.get()
    mennyiseg = mennyiseg.split(',')
    hozz = hozz.split(',')

    helyes_adatbevitel = True
    if not nev.isalpha():
        messagebox.showerror("Helytelen adattípus", "A limonádé neve szöveg legyen")
        helyes_adatbevitel = False
    if not hozz[0].isalpha() or not hozz[1].isalpha() or not hozz[2].isalpha():
        messagebox.showerror("Helytelen adattípus", "A hozzávalók szövegek legyenek")
        helyes_adatbevitel = False
    if not mennyiseg[0].isdigit() or not mennyiseg[1].isdigit() or not mennyiseg[2].isdigit():
        messagebox.showerror("Helytelen adattípus", "A mennyiség csak szám lehet")
        helyes_adatbevitel = False
    if not ar.isdigit():
        messagebox.showerror("Hibás ár", "Az ár egész szám legyen")
        helyes_adatbevitel = False
    if hozz[1] != 'Citromlé' or hozz[2] != "Cukor":
        messagebox.showerror("Hibás adat!", "A második adat a Citromlé, a harmadik adat a Cukor")
        helyes_adatbevitel = False
    if helyes_adatbevitel:
        for i in hozz:
            if i not in hozzavalok:
                hozzavalok.append(i)
                raktar[i] = 50
        arak.append(int(ar))
        limonade_nevek.append(nev)

        s1 = f"{hozz[0]}:{mennyiseg[0]} ml\dl, {hozz[1]}:{mennyiseg[1]} ml\dl, {hozz[2]}:{mennyiseg[2]} g\dl"
        s2 = f"{hozz[0]}:{mennyiseg[0]} ml\dl,{hozz[1]}:{mennyiseg[1]} ml\dl,{hozz[2]}:{mennyiseg[2]} g\dl"

        uj_recept = f"{nev} Limonádé:\nHozzávalók: {s1}\nÁr: {ar}Ft/dl"
        receptek.append(uj_recept)
        print(receptek)

        with open('raktar.txt', 'w', encoding = 'utf-8') as f:
            for i in raktar:
                print(f"{i},{raktar[i]}", file=f)
            print(f"pénz, {penz}", file=f)
        
        with open('limonade.txt', 'a', encoding='utf-8') as f:
            print(f"{nev},{s2},{ar}", file=f)

    eltuntet(1)

    megjelenit()

#adatsor törlése
def torles():
    torles_input.place(x=800, y=180)
    torles_label.place(x=800, y=140)
    torles_vegrehajtas.place(x=860, y=180)

def torles2():
    torles_input.place(x=800, y=180)
    torles_label.place(x=800, y=140)
    torles_vegrehajtas2.place(x=860, y=180)

def torles_mentes():
    sor = torles_input.get()
    conn = sqlite3.connect("limonadek.db")
    cur = conn.cursor()
    cur.execute("""
                SELECT id
                FROM bevetel
                """)
    id_list = [i[0] for i in cur.fetchall()]
    if not sor.isdigit() or int(sor) < 1 or int(sor) not in id_list:
        messagebox.showerror("Helytelen adat", "Helytelen sorszám!")
    else:
        cur.execute(f"""
                    DELETE FROM bevetel
                    WHERE id = {sor};
                    """)
        conn.commit()
        kiirasok()

def torles_mentes2():
    sor = torles_input.get()
    conn = sqlite3.connect("limonadek.db")
    cur = conn.cursor()
    cur.execute("""
                SELECT id
                FROM kiadas
                """)
    id_list = [i[0] for i in cur.fetchall()]
    if not sor.isdigit() or int(sor) < 1 or int(sor) not in id_list:
        messagebox.showerror("Helytelen adat", "Helytelen sorszám!")
    else:
        cur.execute(f"""
                    DELETE FROM kiadas
                    WHERE id = {sor};
                    """)
        conn.commit()
        kiirasok2()

#--------------------------------------App indítása, konfigurálása---------------------------------
#SQL függvény lehívása
sql()
#stílus beállítása
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
#fő ablak létrehozása
root = ctk.CTk()
root.title("Limonádék") 
root.geometry("1000x600")

#--------------------------------------button widgetek---------------------------------------------

bevetel_button = ctk.CTkButton(root, text="Bevétel", command=bevetel)
kiadas_button = ctk.CTkButton(root, text="Kiadás", command=kiadas)
bevetel_list_button = ctk.CTkButton(root, text="Bevétel listázása", command=kiirasok)
kiadas_list_button = ctk.CTkButton(root, text="Kiadás listázása", command=kiirasok2)
keszlet_list_button = ctk.CTkButton(root, text="Készlet listázása", command=keszlet)
limonade_list_button = ctk.CTkButton(root, text="Limonádék listázása", command=limonade)
egyenleg_button = ctk.CTkButton(root, text="Egyenleg lekérdezése", command=egyenleg)

submit_button_bev = ctk.CTkButton(root, text="Mentés", command=mentes)
submit_button_ki = ctk.CTkButton(root, text="Mentés", command=mentes2)

uj_limonade_button = ctk.CTkButton(root, text="Új limonádé felvétele", command=uj_limonade)

torles_button = ctk.CTkButton(root, text="Törlés", command=torles)
torles_vegrehajtas = ctk.CTkButton(root, text="Mentés", command=torles_mentes, width=70)
torles_button2 = ctk.CTkButton(root, text="Törlés", command=torles2)
torles_vegrehajtas2 = ctk.CTkButton(root, text="Mentés", command=torles_mentes2, width=70)

uj_limonade_mentes_button = ctk.CTkButton(root, text="Mentés", command=uj_limo_mentes)

#--------------------------------------Entry widgetek----------------------------------------------

bevetel_input = ctk.CTkEntry(root, fg_color="#B5A8D5", font=("Arial", 14), width=300)
bevetel_input2 = ctk.CTkEntry(root, fg_color="#B5A8D5", font=("Arial", 14), width=300)
bevetel_input3 = ctk.CTkEntry(root, fg_color="#B5A8D5", font=("Arial", 14), width=300)
bevetel_input4 = ctk.CTkEntry(root, fg_color="#B5A8D5", font=("Arial", 14), width=300)

kiadas_input = ctk.CTkEntry(root, fg_color="#B5A8D5", font=("Arial", 14), width=300)
kiadas_input2 = ctk.CTkEntry(root, fg_color="#B5A8D5", font=("Arial", 14), width=300)
kiadas_input3 = ctk.CTkEntry(root, fg_color="#B5A8D5", font=("Arial", 14), width=300)
kiadas_input4 = ctk.CTkEntry(root, fg_color="#B5A8D5", font=("Arial", 14), width=300)

uj_nev = ctk.CTkEntry(root, fg_color="#B5A8D5", font=("Arial", 14), width=300)
uj_hozzavalok = ctk.CTkEntry(root, fg_color="#B5A8D5", font=("Arial", 14), width=300)
uj_mennyiseg = ctk.CTkEntry(root, fg_color="#B5A8D5", font=("Arial", 14), width=300)
uj_ar = ctk.CTkEntry(root, fg_color="#B5A8D5", font=("Arial", 14), width=300)

torles_input = ctk.CTkEntry(root, fg_color="#B5A8D5", font=("Arial", 14), width=50)

#--------------------------------------Label widgetek----------------------------------------------

main_label = ctk.CTkLabel(root, text='Adatok', font=("Arial", 14))

bev_ido_label = ctk.CTkLabel(root, text='Dátum Pl(2025-01-01)', font=("Arial", 14))
bev_nev_label = ctk.CTkLabel(root, text='Limonádé neve', font=("Arial", 14))
bev_mennyi_label = ctk.CTkLabel(root, text='Mennyiség (dl)', font=("Arial", 14))
bev_ar_label = ctk.CTkLabel(root, text='Ár (Ft)', font=("Arial", 14))

ki_ido_label = ctk.CTkLabel(root, text='Dátum Pl(2025-01-01)', font=("Arial", 14))
ki_nev_label = ctk.CTkLabel(root, text='Hozzávaló neve', font=("Arial", 14))
ki_mennyi_label = ctk.CTkLabel(root, text='Mennyiség', font=("Arial", 14))
ki_ar_label = ctk.CTkLabel(root, text='Ár (Ft)', font=("Arial", 14))

egyenleg_label = ctk.CTkLabel(root, text="", font=("Arial", 14))

keszlet_label = ctk.CTkLabel(root, text="")

hagyomanyos_label = ctk.CTkLabel(root, text=hagyomanyos, font=("Georgia", 20), justify="left")
epres_label = ctk.CTkLabel(root, text=epres, font=("Georgia", 20), justify="left")
almas_label = ctk.CTkLabel(root, text=almas, font=("Georgia", 20), justify="left")
gyomberes_label = ctk.CTkLabel(root, text=gyomberes, font=("Georgia", 20), justify="left")

uj_nev_label = ctk.CTkLabel(root, text='Név:', font=("Arial", 14))
uj_hozzavalok_label = ctk.CTkLabel(root, text='Hozzávalók (Gyümölcs,Citromlé,Cukor):', font=("Arial", 14))
uj_mennyiseg_label = ctk.CTkLabel(root, text="Hozzávalók mennyiségei (Citromlé: ml/dl, minden más: g/dl)", font=("Arial", 14))
uj_ar_label = ctk.CTkLabel(root, text='Ár/dl:', font=("Arial", 14))

torles_label = ctk.CTkLabel(root, text='Melyik sort szeretnéd törölni?', font=("Arial", 14))

#--------------------------------------ListBox widgetek--------------------------------------------
bev_lista = ctk.CTkScrollableFrame(root, label_text="Bevételek", width=400, height=400)
bev_label = ctk.CTkLabel(bev_lista, text='')

ki_lista = ctk.CTkScrollableFrame(root, label_text="Kiadások", width=400, height=400)
ki_label = ctk.CTkLabel(ki_lista, text='')

lim_lista = ctk.CTkScrollableFrame(root, label_text="Limonádék", width = 400, height = 400)
lim_label = ctk.CTkLabel(lim_lista, text='')

keszlet_lista = ctk.CTkScrollableFrame(root, label_text="Raktár", width = 400, height = 400)
kesz_label = ctk.CTkLabel(keszlet_lista, text='', font=('Arial', 14))

#--------------------------------------App indítása------------------------------------------------

megjelenit()
root.mainloop()