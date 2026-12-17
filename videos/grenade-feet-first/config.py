# -*- coding: utf-8 -*-
CHALK = {5: {'concl': ('Fragments fly fast', 'at tremendous speed'),
     'rows': [('Weight', 'about 400 g', 'a little smaller than a baseball', 'y', 'about four hundred grams'),
              ('Explosive', 'about 180 g', 'Composition B filler', 'c', 'roughly one hundred eighty grams'),
              ('Fuse delay', '4 to 5.5 s', 'after the lever is released', 'y', 'four to five and a half seconds')],
     'src': 'Source: U.S. Army grenade manuals',
     'sub': 'Standard U.S. Army grenade',
     'title': 'M67 Fragmentation Grenade'},
 10: {'concl': ('Pressure fades fast', 'does not travel far for its size'),
      'rows': [('Charge', 'doubled', 'twice the explosive', 'y', 'doubling the size of the charge'),
               ('Same pressure', '+26%', 'farther away', 'c', 'twenty-six percent'),
               ('To double distance', '8x charge', 'eight times the explosive', 'y', 'eight times as much explosive')],
      'src': 'Source: Hopkinson-Cranz blast scaling',
      'sub': 'Charge size vs. blast distance',
      'title': 'The Cube-Root Rule'},
 12: {'concl': ('Take cover', 'take cover after throwing a grenade'),
      'rows': [('Killing radius', 'about 5 m', 'very likely killed', 'y', 'about five meters'),
               ('Casualty radius', 'about 15 m', 'likely wounded', 'c', 'about fifteen meters'),
               ('Farthest pieces', 'up to 230 m', 'some fragments', 'y', 'two hundred thirty meters')],
      'src': 'Source: U.S. Army',
      'sub': 'U.S. Army figures',
      'title': 'M67 Danger Zones'},
 13: {'concl': ('Distance helps', 'only enough distance'),
      'rows': [('Start speed', 'over 1,000 m/s', 'faster than most rifle bullets', 'y', 'well over a thousand meters per second'),
               ('Deadly range', 'about 5 m', 'minor wound at 30 m', 'c', 'deadly at five meters'),
               ('Air drag', 'slows them fast', 'small, irregular shapes', 'y', 'Air resistance slows them down quickly')],
      'src': 'Source: ballistics, values vary by design',
      'sub': 'At the moment of the blast',
      'title': 'Fragment Speed'}}
WHOOSH = []
BG = {}
TITLE = 'Why Your Feet Should Point at a Grenade'
DESC = ['In a grenade blast, the real danger is flying steel, not a movie fireball. Here is the physics of the shock wave, the fragments, and why lying flat with your feet toward the blast changes your odds.']
HASHTAGS = '#MiyasNote #Grenade #Physics #Explosion #Science'
SOURCES = ['U.S. Army: M67 fragmentation grenade specifications and effects (FM 3-23.30 Grenades and Pyrotechnic Signals)', 'M67 grenade (Wikipedia): 400 g, about 180 g Composition B, M213 fuze, 5 m killing and 15 m casualty radii, fragments to 230 m', 'Medal of Honor Summary of Action, Kyle Carpenter, November 21, 2010 (U.S. Marine Corps, DVIDS)', 'Hopkinson-Cranz cube-root scaling for blast waves; primary blast injury to air-filled organs (ears, lungs, bowel)', 'Kragh et al., Survival with emergency tourniquet use to stop bleeding in major limb trauma, Annals of Surgery (2009)', 'Etymology of grenade (French for pomegranate); Mills bomb, 1915']
CHAPTERS = [(1, 'A Surprising Safe Position'), (2, 'Kyle Carpenter'), (4, 'What Hollywood Gets Wrong'), (5, 'The M67 Grenade'), (7, 'Two Ways to Hurt'), (8, 'The Shock Wave'), (10, 'The Cube-Root Rule'), (11, 'The Real Killer'), (14, 'Running Away'), (16, 'Lying Flat'), (17, 'Why Feet First'), (20, 'Cover Changes Everything'), (22, 'After the Blast'), (23, 'A Word From a Fruit'), (26, 'Beating the Instinct')]
PAL_DEFAULT = 'storm'
PAL = dict()
FROG_TONE = 'serious'
