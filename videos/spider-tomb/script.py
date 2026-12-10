# -*- coding: utf-8 -*-
# spider-tomb (Miya's Note). Script from miya (2026-10-17 file), fact-checked and rewritten per guideline 12-1 and 10-2A on 2026-12-09. Long form.
SCENES = [
 ('S01', "The Spider's Last Night", 'ill', 'hook1',
  "On its last night alive, an orb-weaving spider tears down its own hunting web and builds something strange in its place. It is a small, sturdy platform of thick silk, with no sticky threads at all. "
  "The spider is not building a home for itself. It is building a cradle for the wasp larva clinging to its body, and by morning that larva will have eaten it. "
  "Scientists described this hijack in the journal Nature in the year two thousand, after watching it unfold in the forests of Costa Rica."),
 ('S02', 'The Cocoon Web', 'ill', 'dawn1',
  "A normal orb web is a wide wheel of sticky spirals that catches flying insects. This platform is the opposite. It is only a few strong lines, built to hold a cocoon through wind and rain. "
  "The spider finishes it before dawn and settles in the middle. Then the larva ends its long meal. It sucks the spider dry, leaves the empty husk behind, and spins a cocoon that hangs from the silk the spider made. "
  "Eight legs worked all night to build that bed. So how does a wasp make a spider do this? Let's rewind to the moment it began."),
 ('S03', 'The Sting', 'ill', 'sting1',
  "It starts with a single female wasp of the genus Hymenoepimecis, hovering near an orb web. The spider sits at the hub of its web, waiting for a meal. The wasp drops in, "
  "stings the spider once, and the spider freezes. In the best-studied case, in Costa Rica, that paralysis lasts about ten to fifteen minutes. "
  "That is long enough for the wasp to glue one egg onto the spider's abdomen. Then she leaves, and she never comes back to check on it. The spider is awake the whole time, but it cannot move."),
 ('S04', 'Business as Usual', 'ill', 'usual1',
  "When the paralysis fades, the spider moves again. It checks its lines, repairs a torn thread, and goes back to hunting. To an outside observer, nothing looks wrong. "
  "Researchers who watched spiders carrying a wasp egg or a young larva saw them building ordinary webs, night after night. "
  "There is nothing in the web to show that the spider is now carrying a passenger. Flies still get caught, torn threads still get fixed, and the clock has already started."),
 ('S05', 'The Passenger', 'ill', 'larva1',
  "A few days later, the egg hatches. The larva is soft, pale, and legless, and it does not need legs. It stays on the outside of the spider and makes small holes in the spider's skin. "
  "Through those holes, it sucks hemolymph, the spider's blood. From here on, two animals share one body. One of them is feeding, and the other is paying for it."),
 ('S06', 'A Parasitoid, Not a Parasite', 'ill', 'parasitoid1',
  "Biologists have a special word for this kind of animal, a parasitoid. An ordinary parasite, like a tick, usually keeps its host alive for as long as it can. "
  "A parasitoid is different. It lives on or in a single host, and the host is always going to die. The only question is when, and what the host does for the parasitoid before that happens."),
 ('S07', 'The Tightrope', 'ill', 'tight1',
  "So the larva walks a fine line. It needs the spider alive, because a dead spider cannot build anything and a dying spider cannot hunt. "
  "The larva takes some blood, and the spider keeps eating to make more. Over days, the larva grows fat while the spider keeps up its normal routine. "
  "Like a tenant who never quite stops paying the rent, the spider carries a growing debt it cannot see."),
 ('S08', 'The Hidden Recipe', 'ill', 'chem1',
  "Here is the strange part. The larva sits outside the spider and has no wires to its brain. Yet when the time comes, the spider drops its lifelong habits. "
  "The scientist who first described it called the change fast-acting and apparently chemical. Researchers suspect the larva releases substances into the spider's blood that reach its nervous system. "
  "As far as I could find, the exact chemicals have not been identified. That is a real gap in what we know."),
 ('S09', 'A Normal Web', 'ill', 'normal1',
  "To see what changes, it helps to know what a normal night looks like. An orb weaver builds a wheel. First come the straight spokes, called radii. Then it lays a sticky spiral across them, "
  "with the gaps spaced to catch flying insects. Many orb weavers take their web down and build a fresh one on a regular schedule, which makes the final night easy to miss from the outside."),
 ('S10', 'The Final Evening', 'ill', 'eve1',
  "Now back to that last evening. The sun sets, and the spider starts to take down its web. "
  "Tonight it skips most of the usual design. The wasp larva has taken over the part of the spider that decides what to build, and the spider follows its orders with no sign of hesitation. "
  "It does not wander, and it does not stop. It builds."),
 ('S11', 'One Strange Pattern', 'ill', 'steps1',
  "What it builds looks different from a normal web. In careful studies, the spider repeats one short sequence of movements again and again. "
  "These are movements it already uses in the early stages of an ordinary orb web. The result is a few lines of thick, non-sticky silk, anchored to nearby twigs and leaves. "
  "The wasp does not teach the spider anything new. It picks one piece of the spider's own skill and sets it on repeat."),
 ('S12', 'A Bed for the Wasp', 'ill', 'bed1',
  "That simple structure does a job. Normal webs tear in the rain. This one is a durable support that can hold a cocoon while the wasp changes inside it. "
  "It protects the larva and costs the spider everything. The spider, which would never build this for itself, builds it perfectly. The spider uses its last hours and the last of its energy to build a safe place for the animal that is about to kill it."),
 ('S13', 'Borrowed Instincts', 'ill', 'molt1',
  "Why would a spider build that particular shape? Experiments on another spider-hunting wasp, a Japanese species named Reclinervellus nielseni, point to a clue. "
  "That wasp makes its host, a spider of the genus Cyclosa, build a reinforced web that looks a lot like the resting web the spider normally builds before it molts. "
  "The researchers suggest the larva may be pushing an old, built-in program, rather than inventing a new one."),
 ('S14', 'Decorations in Silk', 'ill', 'deco1',
  "That Japanese cocoon web also has extra decorations of fibrous silk, and the same decorations appear on the resting web. "
  "The researchers found that the decorations reflect ultraviolet light. They suggest this might warn off flying animals, such as birds or large insects, that could wreck the web. "
  "It is a possible explanation, not a proven one, but it fits the idea that this web is built to protect something."),

 ('S15', 'What Scientists Saw', 'ill', 'watch1',
  "Much of this comes from patient watching. In Costa Rica, the biologist William Eberhard followed spiders carrying wasp larvae and compared the webs they built with ordinary webs. "
  "On the night before the spider died, he saw a web that no healthy spider of that species builds. He described it as a cocoon web, a durable support for the wasp's cocoon. "
  "A later paper described the careful step-by-step moves in more detail."),
 ('S16', 'What We Do Not Know', 'ill', 'unknown1',
  "There is still a lot nobody can say for sure. We do not know the exact chemical signal in the wasp that Eberhard studied. "
  "We do not know how a signal from the outside of the body reaches the part of the spider that plans a web. "
  "And in most spiders, we have never watched this happen at all. Real science includes the empty spaces, and this story has several of them."),
 ('S17', 'The Last Meal', 'ill', 'meal1',
  "Dawn comes. The platform is finished and the spider is exhausted. The larva, now large, kills the spider and drinks the rest of what is inside it. "
  "What remains is a dry shell. The larva is done with the spider, and the spider has made its last gift."),
 ('S18', 'The Cocoon', 'ill', 'cocoon1',
  "Now the larva spins its own silk cocoon and hangs it in the middle of the platform, above the ground, away from rain and most hungry eyes. "
  "Inside, it changes. Over the coming weeks the larva turns into an adult wasp, protected by the structure its victim built."),
 ('S19', 'The Next Generation', 'ill', 'adult1',
  "Eventually the cocoon opens, and an adult wasp climbs out into the morning air. It dries its wings, cleans its antennae, and flies away. "
  "Somewhere nearby, another orb spider is waiting at the center of its web, and the cycle can begin again. The wasp will mate, find a spider of her own, and repeat the whole sequence from the very first sting."),
 ('S20', 'Not the Only One', 'ill', 'others1',
  "The wasp is not the only parasite that can steer a spider. Around the world, other groups have found their own way in. "
  "Worms, fungi, and wasps are not close relatives. Yet each one, separately, has learned to push a spider's behavior toward whatever helps the parasite most."),
 ('S21', 'The Worm', 'ill', 'worm1',
  "Take the mermithid worms. They are long, thin parasites found inside many animals, spiders among them. A worm grows inside the spider's body, and it can end up as long as its host or longer. "
  "To finish its life cycle, it must leave the spider and enter water."),
 ('S22', 'The Water Problem', 'ill', 'water1',
  "That is awkward for a spider that lives on land. Mermithid-infected earwigs have been shown in the lab to walk into water that healthy earwigs avoid. "
  "In spiders, water-seeking has been reported too, though the evidence is thinner. Scientists suspect the worm changes the salt balance in its host's blood, which may drive a thirst. "
  "Once in water, the worm bursts out and swims away."),
 ('S23', 'The Fungus', 'ill', 'fungus1',
  "The third kind of hijacker is a fungus. Gibellula is a genus with about thirty described species, most of them found in tropical forests. "
  "Its spores land on a spider and grow into its body. Infected spiders are often found dead, clamped onto the underside of a leaf."),
 ('S24', 'The Lighthouse', 'ill', 'light1',
  "From that spot, the fungus grows out of the dead spider in white, powdery stalks. The tiny spores fall like dust onto the leaves below, where new spiders may walk. "
  "Researchers think the high position helps the spores spread. The behavior is still poorly studied, but the pattern is clear. The spider ends up where the fungus needs it."),
 ('S25', 'Three Hijackers', 'chalk', 'three1',
  "Put the three side by side. A wasp makes a spider build a bed. A worm may send it to water. A fungus lifts it up into the air. "
  "Three very different parasites have found a way to use a spider's own body against it. Each one needs the spider to do one thing before it dies."),
 ('S26', 'Separate Inventions', 'ill', 'inv1',
  "Wasps, worms, and fungi are separated by hundreds of millions of years of evolution. None of them learned this trick from another. "
  "Each stumbled onto it alone, which tells us that steering a nervous system is a strategy evolution can find again and again, wherever there is a host worth using."),
 ('S27', 'No Villain', 'ill', 'nature1',
  "It is tempting to call the wasp cruel. But nature does not run on kindness or cruelty. The wasp is a mother whose only way to raise her young is to leave an egg on a living spider. "
  "The spider is a skilled builder doing exactly what its body tells it to. Neither one is acting out of malice."),
 ('S28', 'The Garden', 'ill', 'garden1',
  "Tomorrow morning, step outside and look at a garden. Dew sits on silk threads, and leaves curl in the breeze. It looks peaceful. "
  "But in many places, quiet contests like this one are already underway, in the soil, on the leaves, and in the corners of the window above your desk. You will almost never see them, but they are real."),
 ('S29', 'Still Wonderful', 'ill', 'close1',
  "The next time you see a spider building a web in the corner of a window, watch it for a moment. "
  "It is a small, skilled engineer in a world full of unseen rivals, and for now, every thread it spins is still its own choice."),
]
