"""How the synthetic voice should say things (guideline 10-1): sentence splitting that survives Mr./Dr., and respellings.
Only the sound changes; captions and scripts keep the real spelling. Add a name here when espeak reads it wrong."""
import re

ABBR = {"Mr.": "Mister", "Mrs.": "Missis", "Dr.": "Doctor", "Ms.": "Miz", "St.": "Saint", "Sgt.": "Sergeant", "Lt.": "Lieutenant", "No.": "Number"}
SAYS = {
    "Miya": "Meeya", "Reyes": "Ray-ess", "Bae": "Beh", "Baek": "Beck", "Chae": "Cheh", "Gi-tae": "Ghee-teh", "Deok-su": "Duck-soo", "Ok-hee": "Ock-hee",
    "Sun-ok": "Soon-ock", "Sun-i": "Soon-ee", "Mi-ja": "Mee-jah", "Soemun": "So-moon", "Neul": "Nool", "Pyo": "Pyoh", "Busan": "Boo-sahn", "Wonju": "Wonjoo",
    "Kaldeyri": "Kal-day-ree", "Runa": "Roo-nah", "Kari": "Kah-ree", "Halldor": "Hal-dor", "Jonsdottir": "Yohns-dot-teer", "Sigga": "Sig-gah",
    "Kallis": "Kah-liss", "Kalymnos": "Kah-lim-noss", "Dubbo": "Dub-bo",
    "Nodd": "Nod", "Mabry": "May-bree", "Ferrante": "Fer-rahn-tay",
    "Ruelas": "Roo-ay-lass", "Teague": "Teeg", "Paiute": "Pie-oot", "Senora": "Senyora",
    "Licata": "Lee-kah-ta", "Rosaria Mule": "Rosaria Moo-lay", "Vincenzo": "Vin-chen-zo", "Abate": "Ah-bah-tay", "Carmela": "Car-mell-a", "Nino": "Nee-no", "Scalia": "Skah-lee-ah",
    "Okafor": "Oh-kah-for", "Onitsha": "Oh-nitch-ah",
    "Gennady": "Gen-nah-dee", "Gena": "Gay-na", "Lapshin": "Lahp-sheen", "Malinina": "Mah-lee-nee-na", "Reznik": "Rez-nick", "Zoya": "Zoy-a", "Musya": "Moos-ya", "Lyudmila": "Lyood-mee-la", "Petrovna": "Peh-trohv-na", "Lyudochka": "Lyoo-doch-ka", "Khrushchev": "Kroosh-choff",
    "Eliseo": "Eh-lee-say-oh", "Tamani": "Tah-mah-nee", "Krag": "Krahg", "Annelise": "Ah-neh-lee-za", "Manuela": "Mahn-way-la", "Nelida": "Neh-lee-da", "Keene": "Keen", "Alegre": "Ah-leh-gray",
    "Sulay": "Soo-lay", "Ewan": "You-an", "MacPhee": "Mac-fee", "Morag": "Moh-rag", "Oban": "Oh-ban", "Pryce": "Price", "Calum": "Cal-um", "Iain": "Ee-an",
    "Nagoya": "Nah-goy-ah", "Weir": "Weer", "Kearney": "Kar-nee", "Platte": "Plat", "Brandt": "Brant",
    "Lhamo": "Lah-moh", "Dawa": "Dah-wah", "Serku": "Sair-koo", "Norbu": "Nor-boo", "Pasang": "Pah-sahng", "Tashi": "Tah-shee", "Lhakpa": "Lahk-pah", "Colborne": "Coal-born",
    "Faial": "Fie-ahl", "Azores": "Ay-zores", "Manuel": "Man-well", "Rosa": "Roh-zah", "Thorne": "Thorn", "Fenn": "Fen", "Isaiah": "Eye-zay-ah", "Gideon": "Gid-ee-un", "Tobias": "Toh-bye-us",
    "Pascoe": "Pasko", "Trevannick": "Treh-vannick", "Senhor": "Senyor", "Sligo": "Slygo", "Truro": "Trooro", "Osmund": "Ozmund",
    "Dunmore": "Dunmore", "Anders": "Anders",
    "Mavrolithi": "Mavro-leethee", "Karra": "Kah-ra", "Karras": "Kah-ras", "Litsa": "Leetsa", "Stavros": "Stahv-ros", "Anthi": "An-thee", "Papou": "Pah-poo", "Florina": "Flo-ree-na", "Pavlis": "Pahv-lis", "Patras": "Pah-tras", "Zisis": "Zee-sis", "Mallas": "Mah-las", "Baba": "Bah-bah",
    "Hatano": "Hah-tah-no", "Seiji": "Say-jee", "Keiko": "Kay-ko", "Michio": "Mee-chee-oh", "Orihata": "Oh-ree-hah-tah",
    "Rosalba": "Rose-al-bah", "Strahm": "Strahm", "Saligia": "Sah-lee-jah",
    "Haddow": "Haddoe", "Pruett": "Prooit", "Kerrigan": "Kerrigun", "Burrunjor": "Burrunjore", "Halloran": "Halloran", "Dacey": "Daycy", "Mt": "Mount",
    "Lamar": "Lamarr", "Pettis": "Pettiss", "Tamsey": "Tamzee", "Weil": "Wile", "Odessa": "Odessa",
    "Isbel": "Izbel", "Rendall": "Rendle", "Harcus": "Harkus", "Moncrieff": "Moncreef", "Groat": "Grote", "Scollay": "Scolly", "Mowat": "Mowit", "Geo": "Gyo",
    "Kapanda": "Kahpanda", "Kapopo": "Kahpopo", "Chola": "Chohla", "Serah": "Sarah",
    "Heo": "Huh", "Mansu": "Mahnsoo", "Dol": "Dole", "Shim": "Shim", "Gu-wol": "Goowol", "Beopun": "Bupoon",
    "Ilaria": "Eelahria", "Bonfanti": "Bonfahnti", "Dervana": "Dairvahna", "Tommaso": "Tomahzo", "Pezzi": "Petsy", "Galli": "Gahlee", "Attilio": "Ateelyo", "Ravasi": "Rahvahzee", "Remo": "Raymo",
    "Martí": "Martee", "Soler": "Sohlair", "Assumpta": "Assoompta", "Riba": "Reeba", "Quim": "Keem", "Llorna": "Yorna", "Sarrat": "Sahraht", "Iturbe": "Eetoorbay", "Josep": "Zhoosep",
    "Lamin": "Lahmeen", "Sarjo": "Sahrjo", "Ebrima": "Ebreemah", "Sanku": "Sahnkoo", "Jatta": "Jahta", "Mariama": "Mahreeahma", "Binta": "Beenta", "Awa": "Ahwah", "Bah": "Bah",
    "Bevan": "Bevvan", "Arian": "Arry-an", "Pentre": "Pen-tray", "Sewell": "Sue-ell",
    "Vlasta": "Vlah-sta", "Hornik": "Hor-nick", "Benda": "Benda", "Lesko": "Lesko", "Tomas": "Tomahsh", "Pavol": "Pah-vol", "Anka": "Ahn-ka", "Karel": "Kah-rel", "Linz": "Lints", "Kral": "Krahl",
    "Ratna": "Raht-na", "Suhendra": "Soo-hen-dra", "Euis": "Ay-wis", "Adi": "Ah-dee", "Surabaya": "Soora-bye-a", "Ibu": "Ee-boo", "ahool": "ah-hool", "parang": "pah-rahng", "Java": "Jahva",
    "Jiwol": "Jee-wuhl",
    "Aldous": "Awl-dus", "Carys": "Kah-riss",
    "Ambroise": "Ahmbrwahz", "Lesombo": "Lehsohmboh", "Bakala": "Bahkahlah", "Vautrin": "Vohtran", "Mokoko": "Mohkohkoh", "emela-ntouka": "emmella-entooka", "Lyon": "Leeohn",
    "Arismendi": "Ahreesmendee", "Saldias": "Sahldeeahs", "Quintana": "Keentahna", "Bermudez": "Behrmoodehs", "Oceanario": "Ohsehahnahreeoh",
    "Maret": "Mahret", "Skarv": "Skahrv", "Aurelia": "Orreelia", "Sigrid": "Sigrid", "Parnu": "Pairnoo", "Ronn": "Run", "Tromso": "Troomsuh", "Hammerfest": "Hahmerfest", "Havna": "Hahvnah", "Lien": "Leen",
    "Beech": "Beech", "Hensley": "Henzlee", "Pruitt": "Prewitt", "Sipple": "Sipple", "Tull": "Tull", "Halcyon": "Halseeon",
    "Lille": "Lilla", "Mose": "Mohsa", "Bro": "Broh", "Krogh": "Krohg", "Hald": "Hahl", "Nordmose": "Nordmohsa", "Bertel": "Bairtel",
    "Samira": "Sah-meera", "Halim": "Hah-leem", "Boutros": "Boo-tross", "Rifaat": "Rif-aht", "Bey": "Bay", "Sheikh": "Shake", "Hadi": "Hah-dee", "Idris": "Ee-drees", "Nasser": "Nah-ser", "Shafik": "Shah-feek", "Amna": "Ahm-na", "Merrow": "Merroh", "piastres": "pee-asters",
    "Gyeongdeok": "Gyong-duck", "Silla": "Shilla", "Jang": "Jahng", "Toller": "Tol-ler",
    "Lusamba": "Loo-sahm-ba", "Odile": "Oh-deel", "Deprez": "Duh-pray", "Celestine": "Sell-es-teen", "Brazzaville": "Brazz-a-vill",
    "Asahino": "Ah-sa-hee-no", "Higuchi": "Hee-goo-chee", "Goro": "Go-roh", "Mizuno": "Mee-zoo-no",
    "Roose": "Rohse", "Pauwels": "Pow-ulls", "Lambert": "Lam-bert", "Wilk": "Vilk", "Krakow": "Krah-koff", "Flor": "Flore",
    "Stroud": "Strowd", "Quaife": "Kwayf", "Marlsea": "Marl-see", "Kasai": "Kah-sigh", "Kalala": "Kah-lah-lah", "Ilunga": "Ee-loong-gah", "Courant": "Koo-rahnt",
    "Nurhayati": "Noor-high-ahtee", "Yati": "Yahtee", "Loomis": "Loomiss", "Lebar": "Lebbar", "Embun": "Emboon", "Sahar": "Sahhar", "Murni": "Moornee", "Eman": "Ehmahn", "Rask": "Rahsk", "Bapak": "Bahpahk",
    "Salim": "Sahleem", "Faraj": "Fahrahj", "Ghanim": "Gahnim", "Bashir": "Basheer", "Latifa": "Lahteefah", "Rashid": "Rasheed",
    "Hjalti": "Hyalti", "Kjaer": "Kee-air", "Mrak": "Mirrack", "Mbumbi": "Umboombee", "Ndaya": "Undaya", "Lwanyi": "Loo-ahn-yee", "Strnad": "Stirnad",
    "Sgarr": "Skarr", "Sverre": "Svairy", "Ettore": "Ettoray", "Arne": "Arna", "Dorje": "Dorjay", "Dulce": "Dool-say", "Okemba": "Oh-kemba", "Itoua": "Ee-twah",
    "Paredes": "Pah-ray-dess", "Josefa": "Ho-seffa", "Pugh": "Pew", "Joao": "Zhoo-ow", "Rourke": "Roark", "Haugen": "How-ghen", "Bergen": "Bear-gun",
    "Berger": "Burgher", "Gernot": "Gair-note", "Pieter": "Peeter", "Beti": "Betty", "Beto": "Bettoe", "Resi": "Rayzee", "Bajo": "Bah-ho", "Hendre": "Hendry",
    "Cale": "Kale", "Milena": "Mill-ayna", "Perchta": "Perkta", "Agnese": "Anyay-zeh", "Anneke": "Annika", "Imrie": "Immry", "Nour": "Noor", "Lorene": "Lor-een",
    "Sethi": "Settee", "Bluey": "Bloo-ee", "Dousso": "Doo-so", "Cales": "Kales", "Minase": "Mee-nah-seh", "Fumi": "Foomee", "Ishii": "Ishee", "Haruo": "Ha-roo-oh",
    "Kuroda": "Koo-roda", "Mudo": "Moo-doe", "Quade": "Kwayd", "Rocha": "Rosha", "Phebe": "Feeby", "Ines": "Ee-ness", "Tighe": "Tie", "Tiit": "Teet", "Turi": "Too-ree",
    "Turid": "Too-rid", "Trieste": "Tree-est", "Tomasz": "Tomash", "Halasz": "Hallas", "Vasic": "Vah-sitch", "Tomic": "Tom-itch", "Una": "Oona", "Yun": "Yoon",
    "Yusuf": "Yoosoof", "Yeosu": "Yuh-soo", "Terje": "Tair-yeh", "Zwolle": "Zwolla", "Teofilo": "Tay-oh-fee-lo", "Varesco": "Va-resko", "Isa": "Eesa", "Mubarak": "Moo-barrack",
    "Guinea": "Ghinny", "Reg": "Redge", "Knut": "Kah-noot", "Kinu": "Keenoo", "Reina": "Rayna", "Pere": "Pair", "Peniche": "Pen-eesh", "Aubert": "Oh-bear", "Joos": "Yohs",
    "Sulabha": "Soo-labba", "Tikhaya": "Tee-high-ah", "Dougie": "Doogie", "Hugh": "Hue", "Nives": "Nee-vess", "Lunghi": "Loong-ghee", "Jecheon": "Jeh-chun", "Hosea": "Ho-zay-ah",
    "Aaltonen": "Ahl-toh-nen", "Abilio": "Ah-bee-lee-oh", "Abt": "Ahpt", "Achterberg": "Ahkter-berg", "Agata": "Ah-gah-ta", "Aslak": "Ahss-lahk", "Aurelio": "Ow-ray-lee-oh",
    "Bai": "Bye", "Baburao": "Bah-boo-rao", "Berit": "Beh-rit", "Bodil": "Boh-dill", "Brede": "Breh-deh", "Celestin": "Seh-less-tan", "Chepa": "Cheh-pa", "Chucho": "Choo-cho", "Chun-sam": "Choon-sahm",
    "Como": "Coh-mo", "Constancia": "Con-stahn-see-ah", "Cwm": "Koom", "Darsa": "Dar-sah", "Dolch": "Dolsh", "Domna": "Dohm-na", "Dusek": "Doo-shek", "Ebanza": "Eh-bahn-za", "Edvin": "Ed-veen",
    "Einar": "Eye-nar", "Elenga": "Eh-leng-ga", "Emlyn": "Em-lin", "Ercilia": "Air-see-lee-ah", "Evaristo": "Eva-reesto", "Fatou": "Fah-too", "Friis": "Freess", "Gareth": "Garreth", "Gethin": "Geth-in", "Ghent": "Gent",
    "Halvard": "Hahl-vard", "Halvorsen": "Hahl-vor-sen", "Hollesund": "Holla-soond", "Isatou": "Ee-sah-too", "Iquitos": "Ee-kee-tohs", "Iyengar": "Eye-en-gar", "Jefa": "Heh-fa", "Jens": "Yens", "Jordi": "Zhor-dee",
    "Judit": "Yoo-dit", "Karamo": "Kah-rah-mo", "Kask": "Kahsk", "Ketil": "Kettle", "Kitahama": "Kee-tah-hah-ma", "Kolya": "Kohl-ya", "Kranz": "Krahnts", "Lucho": "Loo-cho", "Lyuda": "Lyoo-da", "Mads": "Mahss", "Maes": "Mahss",
    "Mair": "Mire", "Man-sik": "Mahn-shick", "Marit": "Mah-rit", "Modou": "Moh-doo", "Moen": "Moh-en", "Mukjin": "Mook-jin", "Nerys": "Nerris", "Nyima": "Nyee-ma", "Olwen": "Ol-wen", "Peigi": "Peggy", "Pinuccia": "Pee-noo-cha",
    "Placide": "Plah-seed", "Rees": "Reece", "Renzo": "Rent-zo", "Ruza": "Roo-zha", "Skarvoy": "Skar-voy", "Shinji": "Shin-jee", "Sidonie": "Sid-oh-nee", "Steinar": "Stay-nar", "Talang": "Tah-lahng", "Teles": "Tellish",
    "Thea": "Tay-ah", "Justo": "Hoo-stoh", "Solem": "Soo-lem", "Borghild": "Borg-hild", "Eulalia": "Eh-oo-lah-lee-ah", "Lucia": "Loo-see-ah", "Mateo": "Mah-tay-oh", "Thorsen": "Tor-sen", "Iturbide": "Ee-toor-bee-day", "Zabala": "Zah-bah-la", "Barreiro": "Bah-ray-roh", "Aparicio": "Ah-pah-ree-see-oh", "Chela": "Cheh-la", "Tolley": "Tolly", "Valls": "Vahls", "Velin": "Vel-in", "Voight": "Voyt", "Wassef": "Wah-sef", "Zayd": "Zade", "Sayle": "Sale", "Gillies": "Gillis", "Hestray": "Hess-tray", "Aune": "Ow-neh", "Snaith": "Snayth",
}
_SPLIT = re.compile(r"(?<=[.!?])\s+")
_WORD = re.compile(r"(?<![\w-])(" + "|".join(sorted(map(re.escape, SAYS), key=len, reverse=True)) + r")(?![\w-])")


_START = set("He She It I That They And But In At The There So Her His You We All Around Yes No Is Was If When What Then Nearly Their My Our This These Not".split())


def sentences(par):
    """Split a paragraph into sentences; 'Mr. Hale' and 'J. Hale' stay whole."""
    out = []
    for piece in _SPLIT.split(par.strip()):
        last, first = (out[-1].split()[-1] if out else ""), re.split(r"[\s,'.]", piece)[0]
        if last in ABBR or re.fullmatch(r"[A-Z]\.", last) and first[:1].isupper() and len(first) > 1 and first not in _START:
            out[-1] += " " + piece
        else:
            out.append(piece)
    return out


def spoken(text):
    for a, b in ABBR.items():
        text = re.sub(r"(?<!\w)" + re.escape(a) + r"(?=\s+\w)", b, text)
    return _WORD.sub(lambda m: SAYS[m[1]], text)
