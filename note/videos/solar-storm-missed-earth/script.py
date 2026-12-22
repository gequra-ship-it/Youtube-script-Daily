# -*- coding: utf-8 -*-
# solar-storm-missed-earth (Miya's Note). Script pasted by miya 2026-12-13 (scripts/igwahyung 2026-11-22), HTML entities removed, numbers spelled out for TTS; fact table in script-check.md.

SCENES = [
 ('S01',
  'A Storm You Never Feel',
  'ill',
  'p01a',
  'The most dangerous thing about a giant solar storm is not what it would do to your body. On the ground, you would probably never feel it. '
  "Earth's magnetic field and atmosphere would protect you. What a huge solar storm threatens is the technology that modern life runs on: power "
  'grids, satellites, navigation, and communications. And in July 2012, one of the strongest solar eruptions ever measured blasted across '
  "Earth's orbit. We missed it by about nine days."),
 ('S02',
  'The Carrington Storm',
  'ill',
  'p02a',
  'To understand why that matters, go back to September first, 1859. An English astronomer named Richard Carrington was sketching sunspots when '
  'he saw two brilliant patches of white light flare up on the Sun. The next night, the sky exploded with color. Auroras, usually seen only '
  'near the poles, glowed over places as far south as the Caribbean. In some cities, the light was bright enough that people reportedly woke up '
  'and started their morning routines, thinking dawn had come.'),
 ('S03',
  'The Carrington Storm',
  'ill',
  'p03a',
  'The storm also hit the most advanced technology of the time, the telegraph. Across Europe and North America, telegraph lines went haywire. '
  'Some operators reported sparks leaping from their equipment and paper catching fire. Others found that they could disconnect their batteries '
  'and still send messages, powered only by the electric currents the storm had induced in the wires. It was the first time humans saw clearly '
  'that the Sun could reach out and disrupt their machines.'),
 ('S04',
  'Flares and CMEs',
  'ill',
  'p04a',
  'What actually happened? The Sun is a giant ball of hot, electrically charged gas, wrapped in tangled magnetic fields. Sometimes those fields '
  'snap and reconnect, releasing enormous energy. That burst of light and radiation is called a solar flare. Light from a flare reaches Earth '
  'in about eight minutes. Often, the same event also hurls a vast cloud of charged particles and magnetic field into space. That cloud is '
  'called a coronal mass ejection, or CME.'),
 ('S05',
  'Flares and CMEs',
  'chalk',
  'p05a',
  'A typical CME takes one to three days to reach Earth. The Carrington storm arrived in less than a day, about seventeen and a half hours, '
  'because an earlier eruption had cleared the path ahead of it.'),
 ('S06',
  'Flares and CMEs',
  'ill',
  'p06a',
  "When a CME strikes, it shakes Earth's magnetic field, the invisible shield that surrounds our planet. That shaking is called a geomagnetic "
  'storm. It drives charged particles into the upper atmosphere, where they make the air glow as auroras.'),
 ('S07',
  'A Different World',
  'ill',
  'p07a',
  'The same shaking creates electric currents in the ground and in any long conductor, like a telegraph wire or a power line. In 1859, there '
  'was no electrical grid, no satellites, and no internet. The damage was limited to telegraph offices and some spectacular skies. Today, '
  'almost everything we depend on is connected to long wires, orbiting satellites, or signals that pass through the upper atmosphere. The same '
  'storm would land on a very different world.'),
 ('S08',
  'Quebec, 1989',
  'ill',
  'p08a',
  'We have already had a warning. On March thirteenth, 1989, a strong geomagnetic storm hit Earth. In Quebec, Canada, the storm induced '
  'currents in the power network that tripped protective equipment.'),
 ('S09',
  'Quebec, 1989',
  'chalk',
  'p09a',
  'In about ninety seconds, the entire Hydro-Québec grid collapsed. Around six million people lost electricity, many of them for about nine '
  'hours, on a cold winter day. And the 1989 storm was much weaker than Carrington.'),
 ('S10',
  'Quebec, 1989',
  'ill',
  'p10a',
  'Why was Quebec hit so hard? Part of the answer is geology. Much of Quebec sits on ancient, hard rock that conducts electricity poorly. When '
  'the ground cannot carry the storm currents easily, more of that current flows into the power lines instead. Long transmission lines running '
  'across the region acted like giant antennas. Transformers, the devices that change voltage on the grid, can overheat and even be damaged '
  'when these unwanted currents flow through them.'),
 ('S11',
  'The Slow Repair',
  'ill',
  'p11a',
  'That last point worries engineers most. The largest transformers on a national grid are huge, custom-built machines. Many weigh hundreds of '
  'tons, and replacing one can take many months, sometimes more than a year, because they are made to order and hard to transport. A storm that '
  'damaged dozens of them at once could leave some regions with weak or rationed power for a long time. The blackout itself is not the deepest '
  'danger. The slow repair afterward is.'),
 ('S12',
  'The Nine-Day Miss',
  'ill',
  'p12a',
  "So what would a truly giant storm do today? That question stopped being theoretical in July 2012. NASA's STEREO-A spacecraft, positioned far "
  'from Earth in its orbit around the Sun, recorded a pair of enormous eruptions racing outward. Scientists later calculated that the cloud was '
  "about as powerful as the Carrington storm, and possibly stronger. It crossed the path of Earth's orbit. But Earth had already moved on."),
 ('S13',
  'The Nine-Day Miss',
  'ill',
  'p13a',
  'Had that eruption happened about nine days earlier, Earth would have been in the line of fire. Researchers led by Daniel Baker at the '
  'University of Colorado studied the event and concluded that a direct hit could have caused widespread damage to power grids and satellites. '
  'NASA described it as a close call. Most people on Earth never heard about it at all, because nothing happened. It simply sailed through space our planet had just passed.'),
 ('S14',
  'More Close Calls',
  'ill',
  'p14a',
  'Other strong storms have reached us in recent decades. In late October and early November 2003, a series of powerful eruptions known as the '
  'Halloween storms struck Earth. One flare on November fourth was so strong that it overwhelmed the sensors measuring it. It was rated at '
  'least X twenty-eight, among the most powerful flares ever recorded. During those storms, a power outage hit part of southern Sweden, '
  'airplanes changed routes, and several satellites had problems.'),
 ('S15',
  'More Close Calls',
  'chalk',
  'p15a',
  'Even modest storms can cause trouble in space. In February 2022, SpaceX launched forty-nine Starlink internet satellites into a low orbit. '
  "Shortly afterward, a fairly minor geomagnetic storm heated and expanded Earth's upper atmosphere. That increased the drag on the newly "
  'launched satellites, slowing them down. Around forty of them fell back and burned up in the atmosphere. The storm was not dramatic by space '
  'weather standards. It just came at exactly the wrong moment.'),
 ('S16',
  'Aurora in 2024',
  'ill',
  'p16a',
  'Have you ever seen an aurora yourself? In May 2024, a powerful geomagnetic storm, the strongest in more than twenty years, painted the night '
  'sky across much of the world. People photographed auroras in places that rarely see them, including parts of southern Europe and even Korea, '
  'where faint auroral glows were captured by cameras. The display was beautiful. Behind the scenes, grid operators and satellite teams were '
  'watching their systems closely and taking precautions.'),
 ('S17',
  'Tree Ring Clues',
  'chalk',
  'p17a',
  "Earth's history holds even bigger events. In 2012, a Japanese researcher named Fusa Miyake and her colleagues studied tree rings and found a "
  'sudden spike in a form of carbon called carbon fourteen in wood from the years 774 and 775. Carbon fourteen is produced when high-energy '
  'particles hit the atmosphere. The size of the spike suggested a burst of particles far stronger than anything seen in modern times. Most '
  'scientists think the Sun was the likely source.'),
 ('S18',
  'Tree Ring Clues',
  'ill',
  'p18a',
  'Similar spikes have since been found for a few other years over the past several thousand years. These are now called Miyake events. They '
  'tell us that the Sun is capable of outbursts larger than the Carrington storm. Back then, those events left only a chemical fingerprint in '
  'trees and ice. Today, a storm of that size would test every satellite, power network, and communication system we have.'),
 ('S19',
  'Tree Ring Clues',
  'ill',
  'p19a',
  'Why does the tree ring record matter so much? Because modern instruments have only watched the Sun closely for a few decades, and even '
  'sunspot records go back only about four hundred years. Trees and polar ice cores stretch the record back thousands of years. They show that '
  'the worst storms we have measured are not the worst the Sun can do. They also help scientists estimate how often giant outbursts happen, '
  'which is exactly what power companies and governments need to know when they decide how much to spend on protection.'),
 ('S20',
  'Watching the Sun',
  'ill',
  'p20a',
  'So how does humanity protect itself? The first step is watching. Several spacecraft sit about one point five million kilometers from Earth, '
  'at a spot between Earth and the Sun called Lagrange point one. From there, they measure the solar wind before it reaches us. Missions such '
  "as NASA's ACE, the joint NOAA and NASA DSCOVR, and the European and NASA SOHO observatory watch the Sun and its outbursts around the clock."),
 ('S21',
  'Watching the Sun',
  'chalk',
  'p21a',
  'Those spacecraft give us early warning. Telescopes can spot a CME leaving the Sun and estimate when it might arrive, usually a day or more '
  'ahead. Then, as the cloud passes the spacecraft at Lagrange point one, they can measure its strength and magnetic direction. That gives '
  'forecasters roughly fifteen to sixty minutes of more precise warning before the storm hits Earth. It is not much time, but it is enough for '
  'some important actions.'),
 ('S22',
  'Preparing for Storms',
  'ill',
  'p22a',
  'Power companies can use those warnings to prepare. They can bring more generators online, reduce the load on vulnerable lines, and delay '
  'maintenance that would leave the grid weaker. After 1989, Hydro-Québec and other utilities added equipment and procedures to make their '
  'networks more resilient. In some countries, new standards now require power companies to plan for strong geomagnetic storms.'),
 ('S23',
  'Preparing for Storms',
  'ill',
  'p23a',
  'Satellite operators can also act. They can switch sensitive spacecraft into a protective safe mode, delay launches, or adjust orbits. '
  'Airlines can change routes for flights that pass near the poles, where radiation levels and radio blackouts are worse during storms. GPS '
  'users and radio operators can expect problems and switch to backup methods. None of this stops the storm. But it can greatly reduce the '
  'damage.'),
 ('S24',
  'Astronauts',
  'ill',
  'p24a',
  "Astronauts face a more personal risk. Outside the protection of Earth's atmosphere and magnetic field, a strong burst of solar particles "
  'could deliver a dangerous dose of radiation. In August 1972, a major solar storm erupted between the Apollo sixteen and Apollo seventeen '
  'missions. If astronauts had been walking on the Moon at that moment, they could have been exposed to serious radiation. Future missions to '
  'the Moon and Mars are being designed with shelters for exactly this reason.'),
 ('S25',
  'How Likely Is It?',
  'chalk',
  'p25a',
  'How likely is another Carrington-sized storm? Nobody can say exactly. Estimates vary widely depending on the method, from around one percent '
  'to more than ten percent chance per decade. The Sun also follows a cycle of about eleven years, swinging between quiet periods and active '
  'ones. NASA and NOAA announced in October 2024 that the Sun had entered the peak phase of its current cycle, when large eruptions are more '
  'common.'),
 ('S26',
  'Connected to a Star',
  'ill',
  'p26a',
  "Isn't it strange that something a hundred and fifty million kilometers away can switch off the lights in a city? It shows how connected our "
  'planet is to its star. The Sun gives us the warmth and light that make life possible. It also produces violent weather of its own, and that '
  'weather reaches us across empty space. Learning to forecast space weather is now as important for modern society as forecasting rain or '
  'snow.'),
 ('S27',
  'Connected to a Star',
  'ill',
  'p27a',
  'The good news is that we are far better prepared than in 1859, or even in 1989. We have spacecraft watching the Sun, forecasters on duty '
  'around the clock, and engineers who understand the risks. A giant storm would still cause problems, perhaps serious ones. But with warning '
  'and preparation, many of the worst outcomes can be avoided, and the damage can be repaired faster.'),
 ('S28',
  'Look Up',
  'ill',
  'p28a',
  'So the next time you check a map on your phone, send a message, or switch on a light, remember the invisible connection between your devices '
  'and the Sun. Somewhere far out in space, a few spacecraft are keeping watch. And if a big storm does arrive, the first sign many people '
  'notice may not be a blackout at all. It may be a glow of red and green across the night sky, the same sight that amazed the world in 1859.')]
