"""Turns written narration into words a synthetic voice cannot misread. Independent of the voice model; say.py is the public door.

Captions keep the original spelling: nothing here is ever shown. Order of work in normalise(): typography, abbreviations, codes, dates,
times, money, units, numbers, capitals, initials. Then heteronyms() settles words with two readings, and names() respells names.
usage: tts_text.py "some text"            shows what the voice gets
       tts_text.py --scan <script.txt>    words nobody has checked yet, leftovers the normaliser did not understand   (exit 1 when there are any)
       tts_text.py --test                 the trap sentences below   (exit 1 when one is read wrongly)
       tts_text.py --learn <script.txt>   after checking: adds the words of this script to tts_words.txt"""
import os
import re
import sys

WORDS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tts_words.txt")
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
ORD = {"one": "first", "two": "second", "three": "third", "five": "fifth", "eight": "eighth", "nine": "ninth", "twelve": "twelfth"}
MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
MON = {"Jan": "January", "Feb": "February", "Mar": "March", "Apr": "April", "Jun": "June", "Jul": "July", "Aug": "August", "Sep": "September", "Sept": "September", "Oct": "October", "Nov": "November", "Dec": "December"}


# ---------- numbers ----------
def cardinal(n):
    """1920 -> one thousand nine hundred and twenty (the scripts themselves write 'hundred and')"""
    n = int(n)
    if n < 0:
        return "minus " + cardinal(-n)
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ("-" + ONES[n % 10] if n % 10 else "")
    if n < 1000:
        return ONES[n // 100] + " hundred" + (" and " + cardinal(n % 100) if n % 100 else "")
    for size, name in ((10 ** 12, "trillion"), (10 ** 9, "billion"), (10 ** 6, "million"), (1000, "thousand")):
        if n >= size:
            rest = n % size
            return cardinal(n // size) + " " + name + ((" and " if rest < 100 else " ") + cardinal(rest) if rest else "")


def ordinal(n):
    head, sep, last = re.match(r"(.*?)([ -]?)(\w+)$", cardinal(n)).groups()
    return head + sep + (ORD.get(last) or (last[:-1] + "ieth" if last.endswith("y") else last + "th"))


def digits(s):
    return " ".join(ONES[int(c)] for c in s if c.isdigit())


def pairs(s):
    """Room, route and file numbers: 312 three twelve, 305 three oh five, 4471 forty-four seventy-one, 300 three hundred"""
    if s.startswith("0") or len(s) > 4:
        return digits(s)
    if len(s) < 3 or s.endswith("00") and len(s) == 3:
        return cardinal(s)
    head, tail = s[:-2], s[-2:]
    return cardinal(head) + " " + ("hundred" if tail == "00" else "oh " + ONES[int(tail)] if tail[0] == "0" else cardinal(tail))


def year(s):
    n = int(s)
    if 2000 <= n <= 2009:
        return "two thousand" + (" and " + ONES[n % 10] if n % 10 else "")
    if n % 1000 == 0:
        return cardinal(n)
    return pairs(s)


def decade(s):
    """1740s -> seventeen forties, 90s -> nineties, 2000s -> two thousands"""
    y = year(s) if len(s) == 4 else cardinal(s)
    return y[:-1] + "ies" if y.endswith("y") else y + "s"


def plain(s):
    """a written quantity: 1,920  2.1  -5"""
    s = s.replace(",", "")
    sign, s = ("minus ", s[1:]) if s[:1] in "-−" else ("", s)
    whole, _, part = s.partition(".")
    if len(whole) > 1 and whole[0] == "0" and not part:
        return sign + digits(whole)
    return sign + cardinal(whole or 0) + (" point " + digits(part) if part else "")


def code(s):
    """number of a place, object or file: 04 zero four, 19 nineteen, 173 one seven three"""
    return digits(s) if s.startswith("0") or len(s) == 3 or len(s) > 4 else pairs(s)


NUM = r"\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?"
UNIT = {  # symbol: (one, many)
    "km/h": ("kilometer an hour", "kilometers an hour"), "kph": ("kilometer an hour", "kilometers an hour"), "mph": ("mile an hour", "miles an hour"), "m/s": ("meter a second", "meters a second"),
    "km": ("kilometer", "kilometers"), "cm": ("centimeter", "centimeters"), "mm": ("millimeter", "millimeters"), "nm": ("nanometer", "nanometers"), "m": ("meter", "meters"),
    "kg": ("kilogram", "kilograms"), "mg": ("milligram", "milligrams"), "g": ("gram", "grams"), "lbs": ("pound", "pounds"), "lb": ("pound", "pounds"), "oz": ("ounce", "ounces"),
    "ft": ("foot", "feet"), "in.": ("inch", "inches"), "yd": ("yard", "yards"), "mi": ("mile", "miles"), "ml": ("milliliter", "milliliters"), "l": ("liter", "liters"), "L": ("liter", "liters"),
    "MHz": ("megahertz",) * 2, "kHz": ("kilohertz",) * 2, "Hz": ("hertz",) * 2, "dB": ("decibel", "decibels"), "kW": ("kilowatt", "kilowatts"), "MW": ("megawatt", "megawatts"), "W": ("watt", "watts"),
    "kV": ("kilovolt", "kilovolts"), "V": ("volt", "volts"), "psi": ("pound per square inch", "pounds per square inch"), "sec": ("second", "seconds"), "min": ("minute", "minutes"), "hrs": ("hour", "hours"), "hr": ("hour", "hours"),
    "°C": ("degree Celsius", "degrees Celsius"), "°F": ("degree Fahrenheit", "degrees Fahrenheit"), "°": ("degree", "degrees"), "%": ("percent",) * 2, "kHz.": ("kilohertz",) * 2,
}
MONEY = {"$": ("dollar", "dollars", "cent", "cents"), "£": ("pound", "pounds", "penny", "pence"), "€": ("euro", "euros", "cent", "cents")}
ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
PLACE = "Room|Rooms|Route|Flight|Locker|Suite|Anomaly|Highway|Channel|Apartment|Flat|Bus|Train|File|Form|Case|Extension|Subject|Patient|Interstate"
SPELLED = set("TV MRI BBC SCP USA UK US FBI CIA DNA ID GPS CCTV UFO PA POW VHF UHF AM FM CB CPR ECG EKG XK MTF GOC HR IQ VIP DJ CD DVD PC UN EU EMT KGB MI AC DC LED BC AD RV ATV IV VCR PVC ETA SUV OK RAF HMS".split())
SAID_AS_WORD = {"NASA", "NATO", "RADAR", "SONAR", "LASER", "SWAT", "SCUBA", "AWOL"}
ABBR = {  # never ends a sentence; say.ABBR adds the titles
    "Prof.": "Professor", "Capt.": "Captain", "Gen.": "General", "Rev.": "Reverend", "Cpl.": "Corporal", "Pvt.": "Private", "Insp.": "Inspector", "Mt.": "Mount", "Ft.": "Fort", "Jr.": "Junior", "Sr.": "Senior",
    "vs.": "versus", "e.g.": "for example", "i.e.": "that is", "etc.": "et cetera", "approx.": "approximately", "dept.": "department", "Dept.": "Department", "Ave.": "Avenue", "Rd.": "Road", "Blvd.": "Boulevard", "Nos.": "Numbers", "fig.": "figure", "Fig.": "Figure", "Inc.": "Incorporated", "Ltd.": "Limited", "Co.": "Company",
}


def roman(s):
    v = [ROMAN[c] for c in s]
    return sum(-a if a < b else a for a, b in zip(v, v[1:] + [0]))


def _unit(m):
    one, many = UNIT[m["u"]]
    return plain(m["n"]) + " " + (one if m["n"] == "1" else many)


def _money(m):
    one, many, cent, cents = MONEY[m[1]]
    n, big = m[2].replace(",", ""), m[3]
    if big:
        return f"{plain(n)} {big.strip()} {many}"
    whole, _, part = n.partition(".")
    out = f"{cardinal(whole)} {one if whole == '1' else many}"
    return out + (f" and {cardinal(part)} {cent if part == '01' else cents}" if len(part) == 2 and int(part) else "")


def _clock(m):
    h, mi, half = int(m[1]), int(m[2]), (m[3] or "").replace(".", "").strip().lower()
    out = cardinal(h) + ("" if mi == 0 else " oh " + ONES[mi] if mi < 10 else " " + cardinal(mi))
    if half:
        return out + (" eh em" if half == "am" else " pee em")
    return out + (" o'clock" if mi == 0 and 0 < h <= 12 else " hundred" if mi == 0 else "")


def _code(m):
    """SCP-173, D-882, B-12, Site-49, 4B, 09-B, 512-Specular"""
    return " ".join(x for x in (m["a"] or "", code(m["n"]), m["z"] or "") if x).strip()


def _caps(m):
    w = m[0]
    if w in SPELLED or not re.search("[AEIOUY]", w) or len(w) < 3 and w not in ("NO", "ON", "UP", "GO", "TO", "IN", "IT", "WE", "HE", "ME", "MY", "DO", "IF", "IS", "OF", "OR", "SO", "AT", "BY", "AN", "AS"):
        return w if w in ("TV", "MRI", "BBC") else " ".join(w)
    return w.lower() if w not in SAID_AS_WORD else w.capitalize()


def normalise(text, abbr=()):
    t = text.replace("’", "'").replace("‘", "'").replace("ʼ", "'").replace("\u00a0", " ").replace("\u00ad", "").replace("ő", "ö")
    sub = lambda pat, to, flags=0: re.sub(pat, to, t, flags=flags)  # noqa: E731  (t is read at call time)
    # typography
    t = sub(r"[“”\"«»„*_`#](?!\d)", "")
    t = sub(r"#(?=\d)", "number ")
    t = sub(r"(?<![\w.])'(?!\d\ds?\b|em\b|til\b|cause\b|tis\b|twas\b|bout\b|round\b|n\b|im\b|er\b)(?=\w)", "")
    t = sub(r"(?<=[.,!?])'(?=\s|$)", "")
    t = sub(r"\s*(?:\.\s?){2,}\.?\s*$|\s*…\s*$", ".")
    t = sub(r"\s*(?:…|\.{2,})\s*(?=[A-Z])", ". ")
    t = sub(r"\s*(?:…|\.{2,})\s*", ", ")
    t = sub(r"\s*(?:—|--+|(?<=\s)[–-](?=\s))\s*$", ".")
    t = sub(r"(?<=\d)\s?[–—]\s?(?=\d)", "-")
    t = sub(r"\s*(?:—|–|--+|(?<=\s)-(?=\s))\s*", ", ")
    t = sub(r"\s*[(\[]\s*", ", ")
    t = sub(r"\s*[)\]]\s*(?=[.,;:!?])", "")
    t = sub(r"\s*[)\]]\s*", ", ")
    t = sub(r"([!?])[!?]+", r"\1")
    t = sub(r"\b([a-z]+)I(?='(?:d|m|ve|ll)\b)", r"\1 I")  # a lost space: andI'd
    t = t.replace("&", " and ")
    # abbreviations; "No." is Number only in front of a figure, otherwise it is the word no
    t = sub(r"\b[Nn]o\.\s?(?=\d)", "number ")
    for a, b in {**ABBR, **dict(abbr)}.items():
        if a not in ("No.", "St."):
            t = re.sub(r"(?<!\w)" + re.escape(a) + r"(?=\s+\w|,|$)", b, t)
    t = sub(r"(?<=[a-z]) St\.(?=\s|$|,)", " Street")
    t = sub(r"\bSt\.(?=\s+[A-Z])", "Saint")
    # clock, money, dates
    t = sub(r"\b(\d{1,2}):(\d\d)(\s?[ap]\.?m\b\.?)?", _clock, re.I)
    t = sub(r"\b(\d{1,2})()(\s?[ap]\.?m\b\.?)", lambda m: _clock({1: m[1], 2: "0", 3: m[3]}), re.I)
    t = sub(r"\b(0\d|1\d|2[0-3])([0-5]\d)(?= hours\b)", lambda m: ("oh " if m[1][0] == "0" else "") + cardinal(m[1]) + " " + ("hundred" if m[2] == "00" else pairs(m[2]) if m[2][0] != "0" else "oh " + ONES[int(m[2])]))
    t = sub(r"([$£€])(" + NUM + r")( (?:thousand|million|billion))?", _money)
    t = sub(r"\b(" + "|".join(MON) + r")\.? (?=\d)", lambda m: MON[m[1]] + " ")
    t = sub(r"\b(" + MONTHS + r") (\d{1,2})(?:st|nd|rd|th)?\b(?!,\d{3}|[:.]\d)", lambda m: f"{m[1]} {ordinal(m[2])}")
    t = sub(r"\b(\d{1,2}) (?=(?:" + MONTHS + r")\b)", lambda m: "the " + ordinal(m[1]) + " of ")
    t = sub(r"\b(\d+)(?:st|nd|rd|th)\b", lambda m: ordinal(m[1]))
    t = sub(r"(?<!\w)'(\d\d)s\b", lambda m: decade(m[1]))
    t = sub(r"(?<!\w)'(\d)(\d)\b", lambda m: "oh " + ONES[int(m[2])] if m[1] == "0" else cardinal(m[1] + m[2]))
    t = sub(r"\b(\d{4}|[2-9]0)'?s\b", lambda m: decade(m[1]))
    # quantities with a unit, ranges, fractions
    t = sub(r"(?P<n>" + NUM + r")\s?(?P<u>" + "|".join(sorted(map(re.escape, UNIT), key=len, reverse=True)) + r")(?![\w])", _unit)
    t = t.replace("24/7", "twenty-four seven").replace("9/11", "nine eleven")
    t = sub(r"\b1/2\b", "one half")
    t = sub(r"\b1/4\b", "one quarter")
    t = sub(r"\b3/4\b", "three quarters")
    t = sub(r"\b(\d+)/(\d+)\b", lambda m: f"{cardinal(m[1])} over {cardinal(m[2])}")
    t = sub(r"\b(\d{3})-(\d{4})\b", lambda m: digits(m[1]) + ", " + digits(m[2]))
    t = sub(r"\b((?:1[1-9]|20)\d\d)-((?:1[1-9]|20)\d\d)\b", lambda m: year(m[1]) + " to " + year(m[2]))
    t = sub(r"(?<![\w-])(" + NUM + r")-(" + NUM + r")(?![\w-])", lambda m: plain(m[1]) + " to " + plain(m[2]))
    # codes: SCP-049, D-882, Site-49, 09-B, 4B, 512-Specular, Outpost 09, Route 312
    t = sub(r"\b[A-Z]{2,}(?:-(?:\d+|[A-Z]+)){2,}\b", lambda m: " ".join(code(x) if x.isdigit() else " ".join(x) for x in m[0].split("-")))
    t = sub(r"\b(?P<a>[A-Z][A-Za-z]*)-(?P<n>\d+)(?:-?(?P<z>[A-Z])\b)?", _code)
    t = sub(r"\b(?P<a>[A-Z]{1,4})(?P<n>\d{2,})(?P<z>)\b", _code)
    t = sub(r"(?P<a>)\b(?P<n>\d+)-?(?P<z>[A-Z](?![a-z])|(?<=-)[A-Z][a-z]+)", _code)
    t = sub(r"\b(" + PLACE + r") (\d{3,4})\b", lambda m: f"{m[1]} {pairs(m[2])}")
    # what is left
    t = sub(r"(?<![\w,.])((?:1[1-9]|20)\d\d)(?![\w]|,\d|\.\d)", lambda m: year(m[1]))
    t = sub(r"(?<![\w,.])(\d{4})(?![\w]|,\d|\.\d)", lambda m: pairs(m[1]))
    t = sub(r"(?<![\w])[-−](" + NUM + r")", lambda m: "minus " + plain(m[1]))
    t = sub(NUM, lambda m: plain(m[0]))
    # Roman numerals, slashes, signs
    t = sub(r"\b(World War|Chapter|Part|Act|Section|Phase|Type|Class|Mark|Volume|Appendix|Stage|Level|Book|Article|Apollo) ([IVXLC]+)\b", lambda m: f"{m[1]} {cardinal(roman(m[2]))}")
    t = sub(r"\b([A-Z][a-z]+) ((?:X{0,3})(?:IX|IV|V?I{2,3}|VI|V|X))\b(?!\.? ?[A-Z]\b)", lambda m: f"{m[1]} the {ordinal(roman(m[2]))}" if len(m[2]) > 1 else m[0])
    t = sub(r"\band/or\b", "and or")
    t = sub(r"(?<=\w)/(?=\w)", " or ")
    for a, b in (("+", " plus "), ("=", " equals "), ("@", " at "), ("%", " percent"), ("°", " degrees"), ("~", "about ")):
        t = t.replace(a, b)
    # initials and letters: no full stop in the middle of a name, and a lone capital A is the letter ("eh" is how espeak says it; "ay" and "ey" come out as eye)
    t = sub(r"\b([A-Z])\. ?(?=[A-Z]\.)", r"\1 ") if not re.match(r"^[QA]\. ", t) else t
    t = sub(r"\b([A-Z])\.(?=,)", r"\1")
    t = sub(r"(?<![\w'])((?:[A-Z] )*[A-Z])\.(?= [A-Z][a-z])", r"\1") if not re.match(r"^[QA]\. ", t) else t
    t = sub(r"^([QA])\. ", lambda m: {"Q": "Q", "A": "Eh"}[m[1]] + ". ")
    t = sub(r"(?<![\w'-])[A-Z]{2,}(?:-[A-Z]{2,})*(?![\w'])", lambda m: "-".join(_caps(re.match(".*", p)) for p in m[0].split("-")))
    t = sub(r"(?<![\w'])([B-HJ-Z]|(?<=[A-Z] )[A-Z])\.(?= [a-z])", r"\1")
    t = sub(r"(?<=\w)-A\b", " eh")
    t = sub(r"(?<=[\w,;:]) A(?= [A-Za-z])", " eh")
    t = sub(r"^A(?= [A-Z]\b(?!'))", "Eh")
    t = sub(r"\s+([,.;:!?])", r"\1")
    t = sub(r",\s*(?=[,.;:!?])", "")
    t = sub(r"^[\s,;:]+", "")
    return sub(r"\s+", " ").strip()


# ---------- words with two readings ----------
MODAL = set("to can could will would shall should may might must do does did don't didn't doesn't can't couldn't won't wouldn't shouldn't cannot mustn't needn't let lets let's i'll you'll he'll she'll we'll they'll it'll please help mightn't daren't".split())
HAVE = set("had have has having i've you've we've they've he'd she'd i'd we'd they'd you'd who'd it'd nobody'd i'd been be being was were is are's is's it's he's she's who's hadn't haven't hasn't wasn't weren't".split())
SKIP = set("ever never always not just even hardly still only really quite simply also first then barely once twice actually finally both all".split())
PERSON = set("me him her them us it you".split())
DET = set("a an the this that these those my your his her its our their some any no every each of one two".split())


class _At:
    """a word in its sentence"""

    def __init__(self, words, i):
        self.w, self.i = words, i

    def back(self, n=1):
        return self.w[self.i - n].lower().strip("\"'(") if self.i >= n else ""

    def next(self, n=1):
        return self.w[self.i + n].lower() if self.i + n < len(self.w) else ""

    def prev(self, skip=SKIP):
        """the word before, adverbs left out; '' at the start or after punctuation"""
        j = self.i - 1
        while j >= 0 and self.w[j].lower() in skip:
            j -= 1
        return self.w[j].lower() if j >= 0 else ""

    def clause(self):
        """words back to the last punctuation mark"""
        out = []
        for j in range(self.i - 1, -1, -1):
            if re.fullmatch(r"[,.;:!?]+", self.w[j]):
                break
            out.insert(0, self.w[j].lower())
        return out


def _base_form(a):
    """True when the verb stands in its plain form: to -, would -, let her -, go and -"""
    p = a.prev()
    if p in MODAL:
        return True
    c = a.clause()
    if p in PERSON and len(c) > 1 and {"let", "make", "made", "makes", "watch", "see", "saw", "hear", "heard", "help", "helped"} & set(c[-5:-1]):
        return True
    if p in PERSON | {"anybody", "anyone", "somebody", "people", "he", "she", "i", "they", "we"} and len(c) > 1 and {"did", "do", "does", "can", "could", "would", "will"} & set(c[-4:-1]):
        return True
    if p in ("and", "or", "then"):  # go and read it; to sew, or read
        whole = [x.lower() for x in a.w[max(0, a.i - 9):a.i]]
        for x in reversed(whole[:-1]):
            if x in MODAL or x in ("go", "come", "and'"):
                return True
            if x in HAVE or re.fullmatch(r"\w+ed|i|he|she|they|we|went|got|took|came|sat|stood|put|had|said", x):
                return False
    return False


def _read(a):
    if a.prev() in DET - {"all", "one", "two", "that", "this", "her", "his", "these", "those", "no"} and a.next() in (".", ",", "of", "through", ""):
        return "reed"  # have a read
    p, c = a.prev(), a.clause()
    if _base_form(a) or p == "it'd" or p in PERSON and len(c) > 1 and c[-2] in ("had", "have", "having") and a.next() not in (".", ","):
        return "reed"  # it'd read better; she had me read it over
    if p.endswith("'d") and {"like", "way", "as"} & set(c[:-1]) or a.back() == "always" and "know" in c:
        return "reed"  # the way you'd read a register; I'd like you to know that I always read the small print
    if p in HAVE or p in ("had", "got"):
        return "red"
    if p == "you":
        return "reed" if not {"when", "had", "since", "after", "before"} & set(a.clause()) else "red"
    if p == "" or a.back() in ",;:" and a.next() in ("it", "this", "that", "them", "the") and a.i < 2:
        return "reed"  # an order: Read it again.
    if p == "they" and a.next() in ("your", "with", "our"):
        return "reed"
    return "red"


def _close(a):
    p, n = a.prev(), a.next()
    if p == "to":  # to close the door / that close to
        return "cloze" if n not in ("to", "enough", "by") and a.back(2) not in ("quite", "very", "too", "so") else None
    if p in MODAL or n == "it" and p in ("", "and", "then", "or", "please") or p.endswith("'d") and re.fullmatch(r"[,.;!?]+", n or ".") or n == "up" and re.fullmatch(r"[a-z]{3,}s", p):
        return "cloze"
    c = a.clause()
    if n in (",", ".") and len(c) > 2 and {"hear", "heard", "saw", "see", "watched", "felt"} & set(c[:-1]) and c[-2] in ("a", "the") or p == "edge":
        return "cloze"  # I heard the cupboard close
    if n in ("your", "my", "the", "his", "their", "her", "our") and p in ("and", "or", "then", "", "i", "we", "they", "you", ","):
        return "cloze"
    return None


NOUNY = DET | set("much more less good great little further own whose what in into for daily regular constant recommended everyday no".split())


def _use(a):
    return "yoose" if a.prev(SKIP - {"first"}) in NOUNY - {"that", "this", "these", "those", "one", "two", "all", "what"} or a.back() == "first" or a.next() == "of" or a.back() == "what" and a.next() in ("is", "was", "are", "were", "would") else "yooz"


def _live(a):
    after = set("feed feeds grid wire wires trace traces ammunition round rounds animal animals picture pictures ward man missile missiles welding music broadcast show shows ground infrared bait bird birds fish audience coverage current cable cables shell shells load one ones on-air specimen specimens subject subjects tissue television tv recording signal".split())
    b = a.back()
    if b in MODAL or b in ("i", "you", "we", "they", "who", "people", "you'd", "where"):
        return "livv"
    if a.next() in after or a.next(2) in after and b in DET or b in ("a", "one", "the") or b == "them" and "have" in a.clause() or b == "," and a.next() == "," or a.next() == "on" and a.next(3) == "air":
        return "lyve"
    return "livv"


def _lives(a):
    verb = set("he she it that who which what somebody nobody someone everyone everything something man woman thing one there family always still never now".split())
    return "livvs" if a.back() in verb else "lyves"


def _lead(a):
    follow = set("driller specialist chemist analyst engineer singer researcher investigator technician guard mule dog up her him them us you me to role actor vocal detective car horse man role".split())
    metal = set("box shot mesh tin tank tanks mine tray drum boots seals batteries battery pipe pipes paint lining sheet sheets bullet weight weights glass lined coffin coffins apron line in and".split())
    c = a.clause()
    if a.next() in metal and a.next() not in ("in", "and", "line") or a.next() in ("run", "down") and "put" in c:
        return "led"
    if a.next() in follow or a.back() in MODAL | {"crew", "team", "each", "its", "my", "did", "took", "take", "first"} or a.back() == "a" and a.next() in ("yet", ".", ","):
        return "leed"
    if a.back() == "the" and a.back(2) in ("had", "did", "took", "take", "in", "have", "has"):
        return "leed"
    return "led"


def _bow(a):
    if a.back() == "the" and a.back(2) in ("on", "at", "over", "off", "in", "across"):
        return "bough"
    knot = a.next() in ("tie", "ties", "window", "windows", "in") or a.back() in ("a", "that", "another", "red", "little", "big", "neat") and a.back(2) not in ("did", "made", "making", "make", "took", "gave", "deep", "she", "he") and a.prev() != "deep"
    return "beau" if knot and a.back() != "deep" else "bough"


def _tear(a):
    return "tare" if a.back() in MODAL or a.back() in ("the", "a") and a.back(2) in ("along", "of", "in", "through", "down") else None


def _wound(a):
    return "woond" if a.prev(set()) in ("a", "the", "his", "her", "my", "your", "this", "that", "head", "bullet", "open", "knife", "flesh") else "wownd"


def _wind(a):
    obj = a.next() in ("it", "him", "her", "them", "cloth", "the", "up", "back", "wool", "thread", "for", "down")
    return "wined" if obj and (a.back() in MODAL or a.back() in ("he'd", "you'd", "i'd", "she'd", "they'd", "you", "we", "they", "i")) or a.back() == "could" else None


HET = {
    "read": _read, "close": _close, "use": _use, "live": _live, "lives": _lives, "lead": _lead, "bow": _bow, "tear": _tear, "wound": _wound, "wind": _wind,
    "winds": lambda a: "wines" if a.back() in ("nobody", "he", "she", "it", "who", "somebody", "road", "path", "river") and a.next() in ("them", "it", "up", "the", "down", "through", "its") else None,
    "dove": lambda a: "dohv" if a.back() in ("i", "he", "she", "they", "we", "who", "it") else None,
    "bass": lambda a: "base" if a.next() not in ("fishing", "swim", "swam") else None,
    "excuse": lambda a: "excuze" if a.next() in ("me", "my", "us", "him", "her", "them", "myself", "the", "you") or a.back() in MODAL else None,
    "record": lambda a: "re-cord" if a.back() == "it" and {"did", "does", "will", "can"} & set(a.clause()) else "reckord" if a.back() in ("it", "the", "a") else None,
    "minute": lambda a: "my-newt" if a.back() in ("so", "very", "too", "tiny", "almost") and a.next() in (".", ",", "and", "") else None,
    "sake": lambda a: "sahky" if a.back() in ("good", "warm", "hot", "the", "of", "some", "more") and a.next() != "of" else None,
    "desert": lambda a: "dessert" if a.back() in MODAL else None,
    "row": lambda a: "rau" if a.back() in ("blazing", "flaming", "terrible", "awful", "furious") else None,
    "house": lambda a: "howze" if a.back() in MODAL and a.back(2) not in ("from", "next", "back", "close") and a.next() in ("the", "them", "it", "a", "him", "her", "us", "all") else None,
}
_TOKEN = re.compile(r"[^\W_]+(?:['-][^\W_]+)*'?|[,.;:!?]+|\s+|.")


def heteronyms(text):
    tok = _TOKEN.findall(text)
    where = [i for i, x in enumerate(tok) if not x.isspace()]
    words = [tok[i] for i in where]
    for j, i in enumerate(where):
        rule = HET.get(tok[i].lower())
        new = rule and rule(_At(words, j))
        if new:
            tok[i] = new.capitalize() if tok[i][0].isupper() else new
    return "".join(tok)


# ---------- the check for new scripts ----------
def known():
    if not os.path.exists(WORDS_FILE):
        return set()
    return set(open(WORDS_FILE, encoding="utf-8").read().split())


def words_of(text):
    """the separate words a voice has to read, without endings that never change the reading"""
    out = set()
    for w in re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)*", text.replace("’", "'")):
        out.add(re.sub(r"(?<=\w)'(?:s|d|ll|ve|re|m|t)$", "", w) if not w.lower().endswith("n't") else w)
    return out


def leftovers(spoken):
    """things the normaliser should have turned into words"""
    return re.findall(r"\S*(?:\d|[^\w\s,.;:!?'-])\S*", spoken)


def scan(paragraphs, says, abbr):
    """[(what, detail)] for one script: unknown words, unread signs"""
    have, out = known(), []
    low = {w.lower() for w in have}
    for w in sorted({w for p in paragraphs for w in words_of(p)}):
        if w not in have and w.lower() not in low and not any(w in k.split() or w in k.split("-") for k in says):
            out.append(("new word", w))
    for p in paragraphs:
        out += [("unread", x) for x in leftovers(normalise(p, abbr))]
    return out


TRAPS = [  # written | must be in what the voice gets
    ("No. He read it in 2006, and he'll read it again on May 9.", "No."), ("He read it in 2006.", "He red it in two thousand and six."), ("I can read it.", "can reed it"), ("She had me read it over.", "reed"),
    ("the way you'd read a register", "reed"), ("It was No. 5.", "number five"), ("On November 14, 1974, at 5:14 a.m. it rang.", "November fourteenth, nineteen seventy-four, at five fourteen eh em"),
    ("The 1740s, and the winter of '86.", "seventeen forties, and the winter of eighty-six"), ("It cost $5.50, or £3 million.", "five dollars and fifty cents, or three million pounds"),
    ("SCP-049 and D-882 went to Cell 4B.", "S C P zero four nine and D eight eight two went to Cell four B"), ("Site-49 had 1,920 beds, 2.1 km from 09-B.", "Site forty-nine had one thousand nine hundred and twenty beds, two point one kilometers from zero nine B"),
    ("from 10–20 of them", "ten to twenty"), ("at 0600 hours", "oh six hundred hours"), ("Room 312 in World War II, under Henry VIII.", "Room three twelve in World War two, under Henry the eighth."),
    ("DANGER, it said. He had a TV.", "danger, it said. He had a TV."), ("Signed, A. K.", "eh K"), ("Professor A. Hale.", "eh Hale"), ("It was gone... and then — nothing.", "gone, and then, nothing"),
    ("Close the door.", "Cloze the door."), ("Stay close to me.", "close to me"), ("I heard the cupboard close.", "cloze"), ("Every time they got close it was gone.", "close it"), ("He wound the handle.", "wownd"), ("The wound was red.", "woond"),
    ("A lead box for the lead chemist.", "led box for the leed chemist"), ("He took a deep bow in his bow tie.", "bough in his beau tie"), ("We live by a live wire.", "livv by a lyve wire"), ("It saved nine lives.", "lyves"), ("She lives there.", "livvs"),
    ("What use is it to use that?", "yoose is it to yooz"), ("Excuse me, what excuse is that?", "Excuze me, what excuse"), ("andI'd have told you", "and I'd have"), ("Could you wind it up against the wind?", "wined it up against the wind"),
]

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    import say
    import script_txt
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--test":
        wrong = [(a, b, heteronyms(normalise(a, say.ABBR))) for a, b in TRAPS]
        wrong = [x for x in wrong if x[1] not in x[2]]
        print("\n".join(f"WRONG {a}\n  want {b}\n  got  {c}" for a, b, c in wrong), f"{len(TRAPS) - len(wrong)} of {len(TRAPS)} traps read correctly")
        sys.exit(bool(wrong))
    if sys.argv[1] in ("--scan", "--learn"):
        bad = 0
        for path in sys.argv[2:]:
            paras = script_txt.paragraphs(script_txt.read(path))
            if sys.argv[1] == "--learn":
                new = known() | {w for p in paras for w in words_of(p)}
                open(WORDS_FILE, "w", encoding="utf-8", newline="\n").write("\n".join(sorted(new)) + "\n")
                continue
            found = scan(paras, say.SAYS, say.ABBR)
            bad += len(found)
            try:
                heard = say.ipa([w for _, w in found])
            except Exception:
                heard = [""] * len(found)
            print(os.path.basename(path), "OK" if not found else "")
            print("\n".join(f"  {k}: {w}  {h}" for (k, w), h in zip(found, heard)))
        sys.exit(bool(bad))
    for s in say.sentences(" ".join(sys.argv[1:])):
        print(say.spoken(s), "\n  ", say.phonemes(s))
