"""How the synthetic voice should say things (guideline 10-1): sentence splitting that survives Mr./Dr., and the pronunciation of names.
Only the sound changes; captions and scripts keep the real spelling.

  sentences(paragraph)  the sentences, in the original spelling
  spoken(sentence)      plain words any voice reads correctly: numbers, dates, initials, two-way words (read, close, lead ...) and names are respelled
  phonemes(sentence)    the same for Kokoro, as exact phonemes: kokoro.create(say.phonemes(s), ..., is_phonemes=True). Better than spoken():
                        a respelling cannot place the stress, and the symbols are the ones Kokoro was trained on (see kokoro_symbols)

A new name: run `python tools/tts_text.py --scan <script>`, then add it to SAYS, and to IPA when the respelling still sounds wrong
(`python tools/tts_text.py "Her name was ..."` shows what the voice gets)."""
import functools
import re
import threading

import tts_text

ABBR = {"Mr.": "Mister", "Mrs.": "Missis", "Dr.": "Doctor", "Ms.": "Miz", "St.": "Saint", "Sgt.": "Sergeant", "Lt.": "Lieutenant", "No.": "Number"}
SAYS = {  # name or phrase: respelling. Checked against the espeak phonemes of the respelling
    "Mount Isa": "Mount Eyeza", "São Paulo": "Sow Powloo", "Buenos Aires": "Bwaynoss Eye-riss", "Puerto Alegre": "Pwairto Alegray", "Lille Mose": "Lilla Moassa", "Aaltonen": "Ahltonen",
    "Abara": "Abahra", "Achterberg": "Akterberg", "Aas": "Orse", "Abilio": "Abeelio", "Agata": "Aggata", "Agnese": "Anyayzay", "Agustina": "Aggusteena", "Alun": "Allin",
    "Ambroise": "Ombrwahz", "Anneke": "Annecka", "Annelise": "Annaleeza", "Anthi": "Anthee", "Aparicio": "Appareeseeo", "Aquin": "Ackwin", "Arian": "Arrian", "Arne": "Arna",
    "Aslak": "Azlack", "Assumpta": "Assoompta", "Attilio": "Atteelio", "Aubert": "Ohbare", "Aubin": "Ohban", "Aune": "Owna", "Aurelia": "Orreelia", "Baburao": "Babburow", "Bae": "Bay",
    "Baek": "Beck", "Bai": "By", "Bajo": "Bahho", "Bakala": "Bakahla", "Barraza": "Barrahza", "Barreiro": "Barrayro", "Bascombe": "Baskum", "Bashir": "Basheer", "Bastien": "Bastyen",
    "Bermudez": "Bermoodez", "Behrens": "Bairens", "Bellinzona": "Bellintsona", "Beopun": "Buppoon", "Bergen": "Bairgun", "Berger": "Burgher", "Berit": "Berritt", "Beti": "Betty",
    "Beto": "Betto", "Bielik": "Byellick", "Bluey": "Blooey", "Bodil": "Boadil", "Bonfanti": "Bonfantee", "Bouillon": "Booyon", "Brede": "Brayda", "Bridie": "Brydie", "Bruckner": "Brookner",
    "Burrunjor": "Burrunjaw", "Busan": "Boosahn", "Caldeira": "Kaldayra", "Calder": "Kawlder", "Cale": "Kale", "Cales": "Kales", "Carlier": "Carlyay", "Carys": "Karris",
    "Cascais": "Kushkysh", "Celestin": "Sellestan", "Célestine": "Celestine", "Cerro": "Serro", "Chepa": "Cheppa", "Chucho": "Choocho", "Chun-sam": "Choonsahm", "Ciega": "Seeayga",
    "Cochrane": "Cockrin", "Colborne": "Coalburn", "Colm": "Collum", "Como": "Coamo", "Constancia": "Constanseea", "Corinne": "Corrin", "Courant": "Current", "Crowther": "Krowther",
    "Cwm": "Koom", "Delcourt": "Delkor", "Deok-su": "Ducksoo", "Deprez": "Depray", "Dervana": "Dairvahna", "Devaney": "Devvanee", "Dietz": "Deets", "Dolch": "Dolsh", "Dona": "Donya",
    "Doña": "Donya", "Dorje": "Dorjay", "Douai": "Dooay", "Dougie": "Duggie", "Dousso": "Doosso", "Dulce": "Doolsay", "Duluth": "Dullooth", "Dusek": "Doosheck", "Elena": "Ellayna",
    "Elenga": "Ellenga", "Eliseo": "Ellisayo", "Elqui": "Elkee", "Elég": "Ellaig", "elég": "ellaig", "Eman": "Emmun", "Embun": "Emboon", "Emlyn": "Emlin", "Enos": "Eenus",
    "Ercilia": "Airseeleea", "Ettore": "Ettoray", "Euis": "Ayoowiss", "Eulalia": "Yoolaylia", "Evaristo": "Evvareesto", "Faial": "Fyahl", "Faraj": "Farraj", "Fatou": "Fattoo",
    "Ferenc": "Ferrents", "Ferrante": "Ferranty", "Ferrer": "Fairrair", "Festy": "Festee", "Florina": "Florrina", "Friis": "Freess", "Fumi": "Foomee", "Galli": "Gallee", "Gena": "Ghenna",
    "Gennady": "Ghennahdee", "Georg": "Gayorg", "Gernot": "Gairnot", "Gi-tae": "Gheetay", "Gil-su": "Gilsoo", "Goro": "Gorro", "Granda": "Gran-dah", "granda": "gran-dah",
    "Gu-wol": "Goowall", "Guinea": "Ghinny", "Gunnar": "Goonar", "Gyeongdeok": "Gyungduck", "Győr": "Dyur", "Hadi": "Haddee", "Halasz": "Hallas", "Halim": "Haleem", "Halvard": "Hallvard",
    "Halvorsen": "Hallvorsen", "Haruo": "Harroowo", "Haugen": "Howghen", "Haupt": "Howpt", "Hendre": "Hendray", "Heo": "Huh", "Higuchi": "Higgoochee", "Hjalti": "Hyalltee",
    "Hosea": "Hozeea", "Hugh": "Hue", "Ibarra": "Ibbarra", "Ibu": "Eeboo", "Ilse": "Ilsa", "Ilunga": "Eeloonga", "Imrie": "Imree", "Ines": "Eenez", "Isa": "Eessa", "Isatou": "Issatoo",
    "Isbel": "Izbel", "Ishii": "Eeshee", "Itoua": "Eetwah", "Iturbe": "Eetoorbay", "Iturbide": "Eetoorbeeday", "Iva": "Eeva", "Ivo": "Eevo", "Jecheon": "Jaychun", "Jefa": "Hefa",
    "Jens": "Yens", "Jiwol": "Jeewall", "Joao": "Joe Wow", "Jonsdottir": "Yoansdotteer", "Joos": "Yoass", "Jordi": "Jordy", "Josefa": "Hosefa", "Josep": "Joozep", "Judit": "Yoodit",
    "Justo": "Hoosto", "Kabeya": "Kabbaya", "Kaldeyri": "Kaldayree", "Kalymnos": "Kalimnoss", "Kang": "Kahng", "Karamo": "Karrammo", "Karel": "Karrel", "Kasai": "Kassigh",
    "Kearney": "Karney", "Kelimba": "Kellimba", "Kinu": "Keenoo", "Kitahama": "Kittahahma", "Kjaer": "Care", "Knut": "Kanoot", "Kortrijk": "Kortrike", "Krakow": "Krackoff",
    "Krasna": "Krazna", "Krogh": "Kroag", "Kuroda": "Kooroda", "Lachlan": "Locklan", "Laon": "Lahn", "Latifa": "Lateefa", "Lhakpa": "Lahkpa", "Lhamo": "Lahmo", "Licata": "Leekahta", "Lien": "Leen",
    "Liesl": "Leezel", "Lisle": "Lyle", "Litsa": "Leetsa", "Llanca": "Yanka", "Lorene": "Loreen", "Lorimer": "Lorrimer", "Lucho": "Loocho", "Luchos": "Loochose", "Lucia": "Looseea",
    "Lucía": "Looseea", "Luis": "Looeess", "Lunghi": "Loonghee", "Lwanyi": "Loo-ahn-yee", "Lyon": "Leeon", "Lyudochka": "Lyoodotchka", "Maes": "Mahss", "Mair": "Mire", "Mal-ja": "Mahljah",
    "Malinina": "Maleeneena", "Maman": "Mammon", "Man-sik": "Mahnshick", "Mansu": "Mahnsoo", "Manuel": "Manwel", "Manuela": "Manwella", "Marchand": "Marshond", "Margriet": "Margreet",
    "Marisol": "Marrisol", "Martí": "Martee", "Mateo": "Mattayo", "Mavrolithi": "Mavroleethee", "Michio": "Meecheeo", "Mi-ja": "Meejah", "Milena": "Millayna", "Mina": "Meena",
    "Minase": "Meenahsay", "Miya": "Meeya", "Modou": "Modoo", "Moline": "Moaleen", "Montes": "Montess", "Moraz": "Morraz", "Mrak": "Murrack", "Mubarak": "Moobarrack", "Mudo": "Moodo",
    "Mukjin": "Mookjin", "Musya": "Moossya", "Nair": "Nire", "Nayar": "Nyar", "Ndaya": "Undya", "Nelida": "Nellida", "Nerys": "Nerriss", "Neul": "Nool", "Nicolas": "Nicolahss",
    "Nils": "Nilss", "Nives": "Neevess", "Nour": "Noor", "Nuala": "Nooala", "Nurhayati": "Noorhyahtee", "Nyima": "Neema", "Oceanario": "Oshyanahrio", "Oda": "Oada", "Odile": "Odeel",
    "Ok-hee": "Ockhee", "Okafor": "Okkahfor", "Okemba": "Okkemba", "Oli": "Ollie", "Olvera": "Olvaira", "Onitsha": "Ohnitcha", "Orzo": "Ordzo", "Osinga": "Ohsinga", "Oslo": "Ozlo",
    "Pacheco": "Patchecko", "Paiute": "Pie-yoot", "Papou": "Pappoo", "Papá": "Papah", "Paredes": "Parraydess", "Parnu": "Parnoo", "Patras": "Patrass", "Patrice": "Patreece",
    "Pauwels": "Powels", "Pavel": "Pahvel", "Peigi": "Peggy", "Peniche": "Peneesh", "Perchta": "Pairkta", "Pere": "Pairra", "Pereira": "Perrayra", "Phebe": "Feeby", "Pichler": "Pickler",
    "Pichlers": "Picklers", "Pieter": "Peeter", "Pillai": "Pill-eye", "Pinuccia": "Pinootcha", "Pirie": "Pirrie", "Placide": "Plasseed", "Prewitt": "Prooit", "Pugh": "Pew",
    "Punta": "Poonta", "Pyo": "Pyaw", "Quade": "Kwaid", "Quaife": "Kwaif", "Quentin": "Kwentin", "Quim": "Keem", "Quintana": "Keentahna", "Raeburn": "Rayburn", "Ravasi": "Ravahzee",
    "Ravenel": "Ravvenel", "Reg": "Redge", "Regina": "Rejighna", "Rehn": "Rain", "Reina": "Rayna", "Remo": "Raymo", "Renee": "Renay", "Renée": "Renay", "Resi": "Rayzee", "Reyes": "Rayez",
    "Riba": "Reeba", "Rifaat": "Riffaht", "Rosa": "Roza", "Rosaria": "Rozahria", "Rosina": "Rozeena", "Roubaix": "Roobay", "Rourke": "Roark", "Ruelas": "Rwellass", "Runa": "Roona",
    "Ruza": "Roozha", "Sahar": "Sahhar", "Saldias": "Saldeeas", "Salim": "Saleem", "saligia": "saleejia", "Sarrat": "Sarrah", "Sankt": "Zankt", "Scollay": "Skolly", "Seiji": "Sayjee",
    "Senhor": "Senyore", "senhor": "senyore", "Senora": "Senyora", "Señora": "Senyora", "Señor": "Senyore", "Serah": "Sarah", "Serku": "Sairkoo", "Sethi": "Saytee",
    "Uno, due, tre": "Oono, doo-ay, tray", "sette": "settay", "Sgarr": "Skar", "Shafik": "Shaffeek", "Sidonie": "Siddonee", "Silas": "Sighlus", "Skarvhavn": "Skarvhoun",
    "Socorro": "Sokorro", "Soemun": "Sohmoon", "Stavros": "Stavross", "Steinar": "Stynar", "Strnad": "Stirnad", "Suhendra": "Soohendra", "Sulabha": "Soolabba", "Sulay": "Soolay",
    "Sun-i": "Soonee", "Sun-ok": "Soonock", "Surabaya": "Soorabyah", "Suresh": "Sooresh", "Sverre": "Svairra", "Tae-shik": "Tayshick", "Talang": "Tahlang", "Teles": "Telless",
    "Teofilo": "Tayoffeelo", "Terje": "Tairya", "Thaler": "Tahler", "Theresia": "Terayzia", "Thibault": "Teebo", "Tighe": "Tie", "Tiit": "Teet", "Tikhaya": "Teekhighya", "Tobin": "Tobyn",
    "Tolley": "Tolly", "Tolleys": "Tollies", "Tomas": "Tomahss", "Tomasz": "Tommash", "Tomic": "Tommitch", "Tommaso": "Tommahzo", "Tomás": "Tomahss", "Tourcoing": "Toorkwan",
    "Trieste": "Treeest", "Tromso": "Tromsa", "Turi": "Tooree", "Turid": "Toorid", "Una": "Oona", "Valls": "Valss", "Varesco": "Varressko", "Vasic": "Vassitch", "Vautrin": "Voatran",
    "Vincenzo": "Vinchenzo", "Voight": "Voyt", "Wattrelos": "Wattralo", "Wassef": "Wasseff", "Weil": "While", "Whitcombe": "Whitcum", "Wonju": "Wonjoo", "Yeosu": "Yuhsoo", "Yun": "Yoon",
    "Yusuf": "Yoosoof", "Zabala": "Zabbahla", "Zijlweg": "Zylevek", "Zsófia": "Zhofeea", "Zwolle": "Zwolla", "Bapaume": "Bappoam", "Bun-nam": "Boonahm", "Cambrai": "Kombray", "Chae": "Chay",
    "Lille": "Leel", "Mbumbi": "Umboombee", "Rocha": "Rosha", "Kalala": "Kalahla", "Signor": "Seenyor", "Maret": "Mahret", "Karin": "Karrin", "gula": "goola", "ira": "eera",
    "tristitia": "tristeetia", "avaritia": "avareetia", "Superbia": "Soopairbia", "chupacabras": "choopacahbrass", "bolong": "bohlong", "emela-ntouka": "emmela entooka",
}
IPA = {  # exact phonemes (British, espeak symbols, the stress mark stands before the vowel) where no respelling gets the stress or the vowels right
    "São Paulo": "sˌaʊ pˈaʊləʊ", "Buenos Aires": "bwˌeɪnɒs ˈaɪɹɪz", "Puerto Alegre": "pwˈeətəʊ ɐlˈɛɡɹeɪ", "Lille Mose": "lˈɪlə mˈəʊsə", "Aaltonen": "ˈɑːltənən", "Abara": "ɐbˈɑːɹə",
    "Achterberg": "ˈaktəbɜːɡ", "Abilio": "ɐbˈiːlɪəʊ", "Agata": "ˈaɡətə", "Agnese": "ɐnjˈeɪzeɪ", "Agustina": "ˌaɡʊstˈiːnə", "Amarillo": "ˌaməɹˈɪləʊ", "Ambroise": "ɒmbɹwˈɑːz",
    "Annelise": "ˈanəlˌiːzə", "Antofagasta": "ˌantəfəɡˈastə", "Aparicio": "ˌapəɹˈiːsɪəʊ", "Arian": "ˈaɹiən", "Attilio": "ɐtˈiːlɪəʊ", "Aubert": "ˈəʊbeə", "Aubin": "ˈəʊban", "Aune": "ˈaʊnə",
    "Aurelia": "ɔːɹˈiːliə", "Baburao": "bˈɑːbʊɹaʊ", "Bae": "bˈɛ", "Bakala": "bɐkˈɑːlə", "Barraza": "bɐɹˈɑːzə", "Bastien": "bˈastɪən", "Bermudez": "bɜːmˈuːdɛz", "Behrens": "bˈeəɹənz",
    "Beopun": "bˈʌpʊn", "Bergen": "bˈeəɡən", "Berger": "bˈeəɡə", "Bielik": "bjˈɛlɪk", "Bonfanti": "bɒnfˈanti", "Bouillon": "bˈuːjɒn", "Bridie": "bɹˈaɪdi", "Burrunjor": "bˈʌɹəndʒɔː",
    "Busan": "buːsˈɑːn", "Caldeira": "kaldˈeɪɹə", "Calder": "kˈɔːldə", "Carlier": "kˈɑːlɪeɪ", "Carys": "kˈaɹɪs", "Cascais": "kɐʃkˈaɪʃ", "Celestin": "sˈɛləstan", "Celestine": "sˈɛləstiːn",
    "Célestine": "sˈɛləstiːn", "Ciega": "sɪˈeɪɡə", "Colm": "kˈɒləm", "Constancia": "kɒnstˈansiə", "Corinne": "kɒɹˈɪn", "Crowther": "kɹˈaʊðə", "Cwm": "kˈʊm", "Delcourt": "dˈɛlkɔː",
    "Deprez": "dəpɹˈeɪ", "Dervana": "deəvˈɑːnə", "Devaney": "dˈɛvəni", "Dietz": "dˈiːts", "Dolch": "dˈɒltʃ", "Dona": "dˈɒnjə", "Doña": "dˈɒnjə", "Dougie": "dˈʌɡi", "Duluth": "dəlˈuːθ",
    "Elena": "ˈɛlənə", "Elenga": "ɛlˈɛŋɡə", "Eliseo": "ˌɛlɪsˈeɪəʊ", "Elqui": "ˈɛlki", "Elég": "ˈɛleɪɡ", "elég": "ˈɛleɪɡ", "Eman": "ˈɛmən", "Embun": "ˈɛmbʊn", "Emlyn": "ˈɛmlɪn",
    "Enos": "ˈiːnɒs", "Ercilia": "eəsˈiːliə", "Ettore": "ˈɛtəɹeɪ", "Euis": "ˈeɪwɪs", "Evaristo": "ˌɛvəɹˈiːstəʊ", "Faial": "faɪˈɑːl", "Faraj": "fˈaɹadʒ", "Ferrante": "fɛɹˈanteɪ",
    "Ferrer": "fɛɹˈeə", "Festy": "fˈɛsti", "Florina": "flˈɒɹɪnə", "Galli": "ɡˈali", "Gennady": "ɡɛnˈɑːdi", "Gi-tae": "ɡˈiːtɛ", "Granda": "ɡɹˈandɑː", "granda": "ɡɹˈandɑː",
    "Gu-wol": "ɡˈuːwɒl", "Gunnar": "ɡˈʊnɑː", "Gyeongdeok": "ɡjˈʌŋdʌk", "Győr": "djˈɜː", "Hadi": "hˈɑːdi", "Halasz": "hˈaləs", "Halim": "hɐlˈiːm", "Halvard": "hˈalvɑːd",
    "Halvorsen": "hˈalvɔːsən", "Hammerfest": "hˈaməfɛst", "Haruo": "hˈaɹuːəʊ", "Hendre": "hˈɛndɹə", "Heo": "hˈʌ", "Higuchi": "hɪɡˈuːtʃi", "Hjalti": "jˈalti", "Hollesund": "hˈɒləsʊnd",
    "Hosea": "həʊzˈeɪə", "Ibarra": "ɪbˈɑːɹə", "Ilunga": "ɪlˈʊŋɡə", "Imrie": "ˈɪmɹi", "Ines": "ɪnˈɛz", "Isatou": "ˈɪsətuː", "Isbel": "ˈɪzbəl", "Ishii": "ˈiːʃiː", "Itoua": "ɪtwˈɑː",
    "Iturbe": "ɪtˈʊəbeɪ", "Iturbide": "ˌɪtʊəbˈiːdeɪ", "Iva": "ˈiːvə", "Iyengar": "ˈaɪjɛŋɡə", "Jecheon": "dʒˈɛtʃʌn", "Jefa": "hˈɛfə", "Jiwol": "dʒˈiːwɒl", "Joao": "ʒuːˈaʊ",
    "Jonsdottir": "jˈəʊnsdɒtə", "Joos": "jˈəʊs", "Josefa": "həʊsˈɛfə", "Josep": "ʒuːzˈɛp", "Kabeya": "kɐbˈeɪə", "Kaldeyri": "kˈaldeɪɹi", "Kalymnos": "kˈalɪmnɒs", "Karamo": "kˈaɹəməʊ",
    "Kasai": "kɐsˈaɪ", "Kelimba": "kɛlˈɪmbə", "Kitahama": "kˌɪtəhˈɑːmə", "Kjaer": "kjˈeə", "Knut": "knˈuːt", "Kuroda": "kʊɹˈəʊdə", "Kyoto": "kɪˈəʊtəʊ", "Lachlan": "lˈɒklən", "Laon": "lˈɒn", "Lavelle": "ləvˈɛl",
    "Latifa": "lɐtˈiːfə", "Licata": "lɪkˈɑːtə", "Lorene": "lɔːɹˈiːn", "Lucia": "lˈuːsiə", "Lucía": "luːsˈiːə", "Luis": "luːˈiːs", "Lunghi": "lˈʊŋɡi", "Lwanyi": "lwˈɑːnji", "Lyon": "lˈiːɒn",
    "Lyudochka": "ljˈuːdətʃkə", "Mair": "mˈaɪə", "Malinina": "mɐlˈiːnɪnə", "Maman": "mɐmˈɒn", "Manuela": "manwˈɛlə", "Marchand": "mˈɑːʃɒn", "Margriet": "mɑːɡɹˈiːt", "Marisol": "mˈaɹɪsˌɒl",
    "Martí": "mɑːtˈiː", "Mateo": "mɐtˈeɪəʊ", "Mavrolithi": "mˌavɹəlˈiːθi", "Michio": "mˈiːtʃɪəʊ", "Milena": "mɪlˈeɪnə", "Minase": "mɪnˈɑːseɪ", "Modou": "mˈɒduː", "Moline": "məʊlˈiːn",
    "Montes": "mˈɒntɛs", "Mrak": "mɹˈak", "Mubarak": "muːbˈaɹək", "Musya": "mˈuːsjə", "Nair": "nˈaɪə", "Nasser": "nˈasə", "Nayar": "nˈaɪə", "Ndaya": "əndˈaɪə", "Nelida": "nˈɛlɪdə",
    "Neul": "nˈʊl", "Nicolas": "nˈɪkələs", "Nour": "nˈʊə", "Nurhayati": "nˌʊəhaɪˈɑːti", "Nyima": "njˈiːmə", "Oceanario": "ˌəʊsɪənˈɑːɹɪəʊ", "Odessa": "əʊdˈɛsə", "Odile": "əʊdˈiːl",
    "Okafor": "əʊkˈɑːfɔː", "Okemba": "əʊkˈɛmbə", "Oli": "ˈɒli", "Olvera": "ɒlvˈeəɹə", "Onitsha": "əʊnˈɪtʃə", "Osinga": "əʊsˈɪŋɡə", "Pacheco": "pɐtʃˈɛkəʊ", "Paiute": "pˈaɪuːt",
    "Palermo": "pɐlˈɜːməʊ", "Papou": "pɐpˈuː", "Papá": "pɐpˈɑː", "Paredes": "pɐɹˈeɪdɛs", "Patagonia": "pˌatəɡˈəʊniə", "Patras": "pɐtɹˈas", "Patrice": "pɐtɹˈiːs", "Pekin": "pˈiːkɪn",
    "Peniche": "pənˈiːʃ", "Pere": "pˈɛɹə", "Pereira": "pəɹˈeɪɹə", "Perpetua": "pəpˈɛtjuə", "Petrovna": "pətɹˈɒvnə", "Pillai": "pˈɪlaɪ", "Pinuccia": "pɪnˈuːtʃə", "Placide": "plɐsˈiːd",
    "Punta": "pˈʊntə", "Pyo": "pjˈəʊ", "Quintana": "kɪntˈɑːnə", "Rafael": "ɹˌafaɪˈɛl", "Ravasi": "ɹɐvˈɑːzi", "Ravenel": "ɹˈavənɛl", "Ravenna": "ɹəvˈɛnə", "Regina": "ɹɪdʒˈaɪnə",
    "Reznik": "ɹˈɛznɪk", "Rifaat": "ɹɪfˈɑːt", "Rosa": "ɹˈəʊzə", "Roubaix": "ɹuːbˈeɪ", "Ruelas": "ɹuːˈeɪləs", "Sahar": "sɐhˈɑː", "Saldias": "saldˈiːəs", "Salim": "sɐlˈiːm",
    "Scollay": "skˈɒli", "Senhor": "sɛnjˈɔː", "senhor": "sɛnjˈɔː", "Senora": "sɛnjˈɔːɹə", "Señora": "sɛnjˈɔːɹə", "Señor": "sɛnjˈɔː", "Serah": "sˈeəɹə", "Serku": "sˈɜːkuː",
    "Uno, due, tre": "ˈuːnəʊ, dˈuːeɪ, tɹˈeɪ", "sette": "sˈɛteɪ", "Shafik": "ʃɐfˈiːk", "Sidonie": "sˈɪdəni", "Silas": "sˈaɪləs", "Skarvhavn": "skˈɑːvhaʊn", "Sowerby": "sˈaʊəbi",
    "Solem": "sˈuːləm", "Socorro": "səkˈɒɹəʊ", "Stavros": "stˈavɹɒs", "Sulabha": "sˈʊləbə", "Surabaya": "sˌʊəɹəbˈaɪə", "Suresh": "sʊɹˈeɪʃ", "Teles": "tˈɛləs", "Teofilo": "teɪˈɒfɪləʊ",
    "Terje": "tˈɛəjə", "Theresia": "təɹˈeɪziə", "Tikhaya": "tˈiːkəjə", "Tobin": "tˈəʊbɪn", "Tolley": "tˈɒli", "Tolleys": "tˈɒliz", "Tolliver": "tˈɒlɪvə", "Toller": "tˈɒlə",
    "Tomas": "tɒmˈɑːs", "Tommaso": "təmˈɑːzəʊ", "Tomás": "tɒmˈɑːs", "Tourcoing": "tʊəkwˈan", "Trieste": "tɹɪˈɛst", "Tromso": "tɹˈʊmsə", "Turi": "tˈʊəɹi", "Turid": "tˈʊəɹɪd",
    "Vautrin": "vˈəʊtɹan", "Wattrelos": "wˈɒtɹələʊ", "Weil": "wˈaɪl", "Whitcombe": "wˈɪtkəm", "Wonju": "wˈɒndʒuː", "Yeosu": "jˈʌsuː", "Zabala": "zɐbˈɑːlə", "Zijlweg": "zˈaɪlvɛx",
    "Zsófia": "ʒˈəʊfiə", "Zwolle": "zvˈɒlə", "Bapaume": "bɐpˈəʊm", "Cambrai": "kɒmbɹˈeɪ", "Chae": "tʃˈɛ", "Mbumbi": "əmbˈuːmbi", "Kalala": "kɐlˈɑːlə", "Signor": "sˈiːnjɔː",
    "Maret": "mˈɑːɹɛt", "Karin": "kˈɑːɹɪn", "gula": "ɡˈuːlə", "ira": "ˈɪəɹə", "luxuria": "lʌksˈʊəɹiə", "tristitia": "tɹɪstˈɪtiə", "avaritia": "ˌavəɹˈɪtiə", "Superbia": "suːpˈɜːbiə",
    "chupacabras": "tʃˌuːpəkˈɑːbɹəs", "bolong": "bˈəʊlɒŋ", "emela-ntouka": "ɛmˈɛlə əntˈuːkə",
}
WORDS = {  # ordinary words that espeak itself misreads
    "boathook": "boat-hook", "anklebone": "ankle-bone", "anklebones": "ankle-bones", "cabinetmaker": "cabinet-maker", "goatherd": "goat-herd", "suppertime": "supper-time",
    "subsurface": "sub-surface", "ultraviolet": "ultra-violet", "cine": "sinny", "pergola": "purgulla", "verandah": "veranda", "rebar": "reebar", "cagoule": "cagool", "buffet": "boofay",
    "mama": "mahma", "Mama": "Mahma",
}
WORDS_IPA = {
    "boathook": "bˈəʊthʊk", "anklebone": "ˈaŋkəlbəʊn", "anklebones": "ˈaŋkəlbəʊnz", "cabinetmaker": "kˈabɪnətmˌeɪkə", "goatherd": "ɡˈəʊthɜːd", "suppertime": "sˈʌpətaɪm",
    "subsurface": "sˈʌbsɜːfɪs", "ultraviolet": "ˌʌltɹəvˈaɪələt", "re-cord": "ɹɪkˈɔːd", "pergola": "pˈɜːɡələ", "respirator": "ɹˈɛspəɹeɪtə", "respirators": "ɹˈɛspəɹeɪtəz",
    "cagoule": "kəɡˈuːl", "persimmon": "pəsˈɪmən", "buffet": "bˈʊfeɪ", "autumn": "ˈɔːtəm", "welcome": "wˈɛlkəm", "vinegar": "vˈɪnɪɡə", "fortune": "fˈɔːtʃən", "overman": "ˈəʊvəmən",
    "mama": "mˈɑːmə", "Mama": "mˈɑːmə",
}
SAYS.update(WORDS)
IPA.update(WORDS_IPA)


def _finder(keys):
    return re.compile(r"(?<![\w-])(" + "|".join(sorted(map(re.escape, keys), key=len, reverse=True)) + r")(?!\w|-\w)")


_SPLIT = re.compile(r"(?<=[.!?])\s+")
_WORD = _finder(SAYS)
_EXACT = _finder(IPA)
_START = set("He She It I That They And But In At The There So Her His You We All Around Yes No Is Was If When What Then Nearly Their My Our This These Not On To For From With After Before By Who Where Why How As An Of Or Some One Two Nobody Somebody Everybody".split())


def sentences(par):
    """Split a paragraph into sentences; 'Mr. Hale', 'J. Hale' and the 'Q.' of a transcript stay with what follows."""
    out = []
    for piece in _SPLIT.split(par.strip()):
        before = out[-1].split() if out else []
        last, first = (before[-1] if before else ""), re.split(r"[\s,'.]", piece)[0]
        initial = re.fullmatch(r"[A-Z]\.", last)
        letter = len(before) > 1 and before[-2].lower() in ("a", "an", "the", "letter", "capital", "side", "wing", "exhibit", "and", "did", "was", "had", "could")
        letter = letter and not re.match(r"[A-Z]\w+,", piece)  # 'an R.' ends a sentence, 'signed by a D. Dent, from ...' does not
        name = initial and not letter and first[:1].isupper() and len(first) > 1 and first not in _START
        more = initial and re.match(r"[a-z]|[A-Z]\.(?:$|,|\s+[a-z])", piece)  # L. A. on the wax
        if (last in ABBR and last != "No." or last == "No." and first[:1].isdigit() or name or more or out and re.fullmatch(r"[QA]\.", out[-1])
                or re.search(r"\b[A-Za-z]\.[A-Za-z]\.$", last) and piece[:1].islower()):
            out[-1] += " " + piece
        else:
            out.append(piece)
    return out


def _words(text):
    return tts_text.heteronyms(tts_text.normalise(text, ABBR))


def spoken(text):
    return _WORD.sub(lambda m: SAYS[m[1]], _words(text))


# ---------- exact phonemes for Kokoro ----------
STAND_IN = ("Zebra", "Ozone")  # a plain noun takes the place of the name, so that espeak links the words around it normally
_lock = threading.Lock()


@functools.lru_cache(1)
def _tokenizer():
    from kokoro_onnx.tokenizer import Tokenizer
    return Tokenizer()


@functools.lru_cache(4096)
def _espeak(text, lang="en-gb"):
    with _lock:
        return " ".join(_tokenizer().phonemize(text, lang).split())


def ipa(words):
    """what espeak makes of single words"""
    return [_espeak(w) for w in words]


def _ending(text, sound):
    """(written ending, its sound) after a respelled name: Zsofia's, the Keefes'"""
    if not re.match(r"'s\b", text):
        return 0, ""
    return 2, "ɪz" if sound[-1] in "szʃʒ" else "s" if sound[-1] in "ptkfθ" else "z"


_VOWELS = re.compile(r"ɑː|æ|aɪ|aʊ|a")
_SHORT = ("plast", "elast", "drast", "gymnast", "trans", "mass")  # these keep the short vowel


def _long_a(ps, other):
    """bath, last, glass: espeak's en-gb gives the northern short vowel, a voice trained on southern English has the long one"""
    a, b = ps.split(" "), other.split(" ")
    if len(a) != len(b):
        return ps
    for i, (x, y) in enumerate(zip(a, b)):
        u, v = _VOWELS.findall(x), _VOWELS.findall(y)
        if len(u) == len(v) and u != v:
            it = iter(v)
            a[i] = _VOWELS.sub(lambda m: "ɑː" if next(it) == "ɑː" and m[0] == "a" else m[0], x)
    return " ".join(a)


def kokoro_symbols(ps):
    """espeak symbols -> the alphabet Kokoro was trained on (misaki, British): one symbol for a diphthong or an affricate.
    kokoro-onnx passes the two-symbol forms through; they are in the vocabulary, but the model hardly ever saw them in that role."""
    for a, b in (("eɪ", "A"), ("aɪ", "I"), ("aʊ", "W"), ("ɔɪ", "Y"), ("əʊ", "Q"), ("dʒ", "ʤ"), ("tʃ", "ʧ"), ("eə", "ɛː"), ("iə", "ɪə"), ("ɐ", "ə"), ("æ", "a"), ("ç", "k"), ("x", "k"), ("\u0329", "")):
        ps = ps.replace(a, b)
    ps = re.sub(r"(?<!\S)I(?=$|[\s,.;:!?])", "ˌI", ps)  # "I" without a stress is swallowed: 10 of 150 sentences lost it, with the mark none (qa/voice/asr/itest.py)
    return re.sub(r"(?<=[^\sˈˌ])əl(?=$|[\s,.;:!?zd])", "ᵊl", ps)


def phonemes(text, symbols=True):
    """The sentence as phonemes, names exactly as in IPA. symbols=False: plain espeak symbols."""
    words, sounds, out, at = _words(text), [], "", 0
    clash = any(s.lower() in words.lower() for s in STAND_IN)
    if not clash:
        for m in _EXACT.finditer(words):
            sound = IPA[m[1]]
            skip, extra = _ending(words[m.end():], sound)
            out += words[at:m.start()] + STAND_IN[sound.lstrip("ˈˌ")[0] in "aeiouɑɒɔəɛɪʊʌæ"]
            at = m.end() + skip
            sounds.append(sound + extra)
    plain = _WORD.sub(lambda m: SAYS[m[1]], out + words[at:])
    ps, rp = _espeak(plain), _espeak(plain, "en-gb-x-rp")
    ps = _long_a(ps, rp)
    marks = [_espeak(s) for s in STAND_IN]
    spots = list(re.finditer("|".join(marks), ps))
    if len(spots) != len(sounds):  # never guess: fall back to respellings
        plain = spoken(text)
        ps, sounds, spots = _long_a(_espeak(plain), _espeak(plain, "en-gb-x-rp")), [], []
    for m, s in reversed(list(zip(spots, sounds))):
        ps = ps[:m.start()] + s + ps[m.end():]
    if not symbols:
        return ps
    for w in set(re.findall(r"\w+t(?=sh)\w+", plain)):  # lightship, nutshell: t and sh stay apart
        s = _espeak(w)
        ps = ps.replace(s, s.replace("tʃ", "t\0ʃ"))
    return kokoro_symbols(ps).replace("\0", "")
