# -*- coding: utf-8 -*-
STYLE = 'cosmic'
CHALK = {5: {'title': 'How Fast It Arrives',
     'sub': 'Sun to Earth',
     'src': 'Source: NASA, NOAA space weather basics',
     'rows': [('Typical CME', '1 to 3 days', 'to reach Earth', 'y', 'one to three days'),
              ('Carrington CME', 'under a day', 'faster than usual', 'c', 'less than a day'),
              ('Travel time', 'about 17.5 hours', 'Sun to Earth', 'y', 'seventeen and a half hours')],
     'concl': ('Cleared path', 'an earlier eruption had cleared the path')},
 9: {'title': 'Quebec, 1989',
     'sub': 'March 13',
     'src': 'Source: Hydro-Quebec, NASA',
     'rows': [('Collapse time', 'about 90 seconds', 'whole grid', 'y', 'about ninety seconds'),
              ('People', 'about 6 million', 'lost electricity', 'c', 'six million people'),
              ('Outage', 'about 9 hours', 'cold winter day', 'y', 'about nine hours')],
     'concl': ('Weaker than Carrington', 'much weaker than Carrington')},
 15: {'title': 'Starlink, 2022',
      'sub': 'A minor storm, a bad moment',
      'src': 'Source: SpaceX, February 2022',
      'rows': [('Launched', '49 satellites', 'low starting orbit', 'y', 'forty-nine Starlink'),
               ('Storm', 'fairly minor', 'heated the upper air', 'c', 'fairly minor geomagnetic storm'),
               ('Lost', 'around 40', 'burned up', 'y', 'Around forty')],
      'concl': ('Wrong moment', 'exactly the wrong moment')},
 17: {'title': 'Tree Ring Spike',
      'sub': 'Miyake, 2012',
      'src': 'Source: Miyake et al., Nature, 2012',
      'rows': [('Researcher', 'Fusa Miyake', 'and colleagues', 'y', 'Fusa Miyake'),
               ('Years', '774 and 775', 'sudden carbon-14 spike', 'c', '774 and 775'),
               ('Size', 'far stronger', 'than anything modern', 'y', 'far stronger than anything')],
      'concl': ('Likely the Sun', 'the Sun was the likely source')},
 21: {'title': 'Early Warning',
      'sub': 'Lagrange point one',
      'src': 'Source: NOAA SWPC, NASA',
      'rows': [('Telescopes', 'a day or more', 'warning from the Sun', 'y', 'a day or more ahead'),
               ('Location', 'Lagrange point 1', '1.5 million km away', 'c', 'Lagrange point one'),
               ('Spacecraft', '15 to 60 minutes', 'before the storm hits', 'y', 'fifteen to sixty minutes')],
      'concl': ('Not much time', 'not much time')},
 25: {'title': 'How Likely?',
      'sub': 'A Carrington-sized storm',
      'src': 'Source: NOAA, NASA; estimates vary by method',
      'rows': [('Chance per decade', '1% to 10%+', 'estimates vary widely', 'y', 'one percent to more than ten percent'),
               ('Solar cycle', 'about 11 years', 'quiet and active phases', 'c', 'about eleven years'),
               ('Peak phase', 'October 2024', 'announced by NASA and NOAA', 'y', 'October 2024')],
      'concl': ('Peak phase now', 'peak phase of its current cycle')}}
WHOOSH = []
BG = {}
TITLE = 'The Solar Storm That Missed Earth by About Nine Days'
DESC = ["In July 2012, a Carrington-class solar eruption crossed Earth's orbit and missed us by about nine days. Here is what the 1859 storm, the 1989 Quebec blackout and the Sun's early-warning spacecraft teach us about space weather."]
HASHTAGS = '#MiyasNote #SolarStorm #SpaceWeather #Carrington #Space'
SOURCES = ['NASA Science: Near Miss, the Solar Superstorm of July 2012 (2014)', 'D. N. Baker et al., A major solar eruptive event in July 2012, Space Weather 11 (2013)', 'F. Miyake et al., A signature of cosmic-ray increase in AD 774-775 from tree rings in Japan, Nature 486 (2012)', 'NASA / Hydro-Quebec: the March 13, 1989 geomagnetic storm and Quebec blackout', 'SpaceX Updates: Starlink Launch and Geomagnetic Storm (February 2022)', 'NOAA Space Weather Prediction Center: CMEs, geomagnetic storms, L1 warning times', 'NASA and NOAA: Sun reaches solar maximum period (October 2024)', 'July 2012 solar storm (Wikipedia): "missed Earth by a margin of roughly nine days"; NASA says one week earlier']
CHAPTERS = [(1, 'A Storm You Never Feel'), (2, 'The Carrington Storm'), (4, 'Flares and CMEs'), (8, 'Quebec, 1989'), (11, 'The Slow Repair'), (12, 'The Nine-Day Miss'), (14, 'More Close Calls'), (16, 'Aurora in 2024'), (17, 'Tree Ring Clues'), (20, 'Watching the Sun'), (22, 'Preparing for Storms'), (24, 'Astronauts'), (25, 'How Likely Is It?'), (26, 'Connected to a Star'), (28, 'Look Up')]
PAL_DEFAULT = 'deepfield'
PAL = dict()
