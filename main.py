meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "ROLF":"una respuesta a una broma",
            "SHEESH":"ligera desaprobación",
            "CREEPY": "aterrador, siniestro",
            "XD": "Una respuesta común a algo gracioso",
            "AGGRO": "ponerse agresivo/enojado",
            "NEREA": "algo que luce descuidado o barato",
            "BYNEREA": "algo que luce descuidado o barato",
            "DESCANSABLE": "cuando haces o llevas algo que no combina o es ridiculo",
            "DESCANSO": "cuando haces o llevas algo que no combina o es ridiculo",
            "TROLEAR": "mentir sobre algo en forma de broma"
            }

print("hola, bienvenido, bienvenida al diccionario de nuevas palabras")

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("no tenemos esa palabra en el diccionario")
