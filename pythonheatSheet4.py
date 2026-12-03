 
# Null = None
 
def main() -> None:
    print("Griasti")
 
    # Tupel:
    # Exkurs INSY: Movie (1, 'Titanic', 1997, 'USA')
    einTupel : tuple = (1, "Titanic", 1997, "USA")
    print("Film-Name: ",einTupel[1])
 
 
    # einTupel[1] = "Heidi" -> Geht nicht
    print("Das TupeL: ",einTupel)
 
    #entpacken
    id, titel, jahr, land = einTupel
   
    print(f"Film mit ID {id} lautet {titel} und wurde {jahr} in {land} produziert!")
 
    #erzeuge für den film ein dictionary
    einDictonary : dict = { }
 
    einDictionary = {
        "key1" : "value1",
        "key2" : 2,
        "key3" : [None, "blablabla"]
 
    }
 
    # speichere Werte in dem Dict
    einDictonary["id"] = id
    einDictonary["titel"] = titel
    einDictonary["jahr"] = jahr
    einDictonary["land"] = land
    einDictonary["null"] = None
    print("Unser Dictionary: ", einDictonary)
 
    DATEIPFAD = "eineDatei.txt"
    datei = None
    try:
        datei = open(DATEIPFAD, "r",encoding="utf-8")
        inhalt = datei.readlines()
        print("Datei INhalt: ",inhalt)
 
        # werfe eine ausnahme
        #raise Exception("wir haben fehler produziert!!")
 
        datei.close()
    except FileNotFoundError as fehler:
        print("Ein Fehler: ")
        print(fehler)
 
    except Exception as allgemeinerFehler:
        print("ein allgemeiner Fehler ist aufgetreten")
        print(allgemeinerFehler)
 
    finally:
        if(datei != None):
            datei.close()
            print("Datei wurde erfolgreich geschlossen")
 
    #teste programm mit echo $?
    #0 = erfolg
    #1 = abgestürzt
   
 
    # wir wollen in die Datei schreiben
    # wir testen jetzt alternative zu try-except-finally
    # stattdessen nehemn wir with, kümmert sich um schließen
 
    with open(DATEIPFAD, "a", encoding=("utf-8")) as datei2:
        datei2.write("Hallo aus dem Python programm\n")
        datei2.writelines(["Hallo\n", "weitere\n", "Zeilen!!\n"])
        datei2.write(str(einDictonary))
        pass
        #hier kann ich zugreifen auf datei
 
 
 
 
 
    # Fortsetzung 03.12.2026:
    # Ziel: schreibe ein Dictionaary in eine JSON Datei
 
    import json
    #erweitern von dictionary um boolean
    einDictionary["bool"] = True
    einJSONString = json.dumps(einDictionary)
    print("Dictionary in JSON Format: ", einJSONString)


    jsonDatei = "JSONDatei.json"

    with open(jsonDatei, "w+r",encoding="UTF8") as datei3:
        datei3.write(einJSONString)

    with open(jsonDatei,"w",encoding="UTF8") as datei4:
        inhalt = datei4.readline()
        neuesDictionary = json.loads(inhalt)
        print("gelesener JSON-Inhalt", neuesDictionary)
        if neuesDictionary["bool"]:
            print("Der Boolsche-Wert ist Wahr!")

    import csv
    csvDatei = "CSVDatei.csv"

    ueberschriftszeile = ("id","titel","jahr","land")
    with open(csvDatei,"w",encoding="UTF8") as datei5:
        writer = csv.writer(datei5)
        writer.writerow(ueberschriftszeile)
        writer.writerow(einTupel)

        barbie = (2,"Barbie",2023,"USA-Wyoming")
        writer.writerow(barbie)

    with open(csvDatei,"r",encoding="UTF8") as datei6:
        reader = csv.DictReader(datei6)
        for zeile in reader:
            print("Ein Film:",zeile)


    pass
 
 
 
 
 
 
 
 
if __name__ == "__main__":
    main()
 
 