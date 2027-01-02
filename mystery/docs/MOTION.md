# Movement of people

> Last change 2027-01-02. `pixelcore/sets/motion.js`: 104 clips of recorded or hand-keyed movement for the small 2D figure, as poses held 12 a second. `people.js` uses it; in `scene.js` one writes only `pose`, `gesture` and `act` (`docs/RUNTIME.md`). Where the data comes from: `docs/THIRD_PARTY.md`.

## Use
```js
import { clip, createPlayer, layer, mirror, solveFigure } from './motion.js';
clip('walk')                                   // { frames, fps, dur, loop, travel, keys, at(t), atDist(d) }; unknown name throws with the list
const M = createPlayer({ seed });
M.play('start', t0, { blend: 2, mirror: false, dist }); M.act('sit', t0, until);   // in, while it lasts, out
M.at(t, { dist, breath: 1, look: [yaw, nod] })                                     // the pose
```
- Who travels goes by way, not by time: `atDist(d)`, d in LEG LENGTHS (height of the hip over the floor); else feet slide. `go`, `walk`, `stop`: root x = x0 + dir * leg * way. Draw the body at x - dir * lag * leg.
- After `turn` flip `dir` and play the next clip with blend 1.
- Parts of two clips: `layer(P, clip('holdLamp').at(t), 'near')` (arms near far head trunk legs). `mirror(P)` changes the hands. One-handed clips show the near hand.
- Keep the 12 held pictures a second: smooth in-betweens look like 3D.
- Sounds belong on the `keys` of a clip: a foot strikes (near, far), a hand arrives (there grip grab hit), the fright shows (pop).
- Chains: sit = sitDown > sit > standUp; crouch = crouchDown > crouch > crouchUp; lie = lieDown > lie > getUp; phone = phoneUp > phone; listen = listenIn > listen; walk = go > walk > stop; run = run > runStop; kneelWork = kneelDown > kneelWork

## The pose
Plain numbers, 0 = near side, 1 = far side, body facing right, lengths in legs or arms, angles in radians: `hipU hipV hipZ` pelvis · `yaw bow side twist` trunk · `nod headYaw tilt` head · `hands[6] elbow[2] palm[6] curl[6]` · `feet[6] heel[2] toeOut[2] toe[2] knee[2] down[2]` (down 1 = this foot carries) · `way up lift lag lie`. `solveFigure(P, sizes)` gives the joints in px and keeps knee and elbow under 152 degrees; for `lie` above 0 always use it.

## Clips
| clip | pictures | way a cycle, legs | keys |
|---|---|---|---|
| idle | 33, loop |  |  |
| idle2 | 48, loop |  |  |
| idle3 | 79, loop |  |  |
| idleNervous | 90, loop |  |  |
| idleOld | 47, loop |  |  |
| idleDark | 59, loop |  |  |
| idleHunted | 49, loop |  |  |
| lookUp | 43, loop |  |  |
| walk | 12, loop | 1.64 | near 9, far 3 |
| walkSlow | 17, loop | 1.33 | near 13, far 5 |
| walkHurried | 11, loop | 1.75 | near 2, far 9 |
| walkTired | 19, loop | 0.97 | near 1, far 9 |
| walkOld | 22, loop | 0.40 | near 0, far 10 |
| walkDark | 14, loop | 0.66 | near 0, far 7 |
| walkHunted | 12, loop | 1.31 | near 1, far 7 |
| walkStick | 17, loop | 1.29 | near 1, far 9 |
| tiptoe | 14, loop | 0.94 | near 1, far 7 |
| walkCrouched | 14, loop | 0.80 | near 0, far 8 |
| walkLookUp | 16, loop | 0.73 | near 1, far 8 |
| limp | 15, loop | 0.73 | near 0, far 10 |
| walkCareful | 21, loop | 0.77 | near 13, far 1 |
| sneak | 18, loop | 0.85 | near 10, far 0 |
| walkHurt | 30, loop | 2.00 | near 11, near2 24, far 3, far2 18 |
| run | 8, loop | 2.58 | near 7, far 3 |
| runFast | 8, loop | 3.67 | near 4, far 0 |
| carryWalk | 18, loop | 1.37 | near 9, far 0 |
| stop | 21 | 0.91 | near 6, far 9 |
| runStop | 16 | 1.66 | near 7, far 3, far2 10 |
| go | 13 | 0.61 | near 8 |
| turn | 29 |  |  |
| turnAway | 28 |  |  |
| turnFront | 26 |  |  |
| turnNorth | 26 |  |  |
| lookBack | 42 |  |  |
| lookAway | 44 |  |  |
| lookRound | 97 |  |  |
| listenIn | 31 |  | there 12 |
| listen | 24, loop |  |  |
| crouchDown | 29 |  |  |
| crouch | 46, loop |  |  |
| crouchUp | 26 |  |  |
| kneelDown | 25 |  |  |
| kneelWork | 24, loop |  |  |
| sitDown | 33 |  | seat 17 |
| sit | 45, loop |  |  |
| standUp | 28 |  |  |
| sitNervous | 49, loop |  |  |
| sitWrite | 43, loop |  |  |
| sitFloor | 36, loop |  |  |
| sitCry | 30, loop |  |  |
| reach | 15 |  | there 5 |
| openDoor | 74 |  | grip 8, leave 46 |
| openDoorIn | 69 |  | grip 8, leave 49 |
| openDoorEasy | 41 |  | grip 9, leave 18 |
| knock | 38 |  | hit1 12, hit2 15, hit3 18 |
| knockHard | 61 |  | hit1 24, hit2 27, hit3 32 |
| pickUp | 25 |  | grab 10 |
| putDown | 25 |  | leave 14 |
| pickTable | 13 |  |  |
| push | 40, loop | 0.76 | near 23, far 38 |
| pull | 16, loop |  |  |
| holdLamp | 28, loop |  |  |
| write | 19, loop |  |  |
| text | 49, loop |  |  |
| phoneUp | 31 |  | there 25 |
| phone | 50, loop |  |  |
| work | 42, loop |  |  |
| photo | 49 |  |  |
| coverMouth | 19 |  | there 7 |
| cough | 38 |  |  |
| scratchHead | 58 |  |  |
| think | 45 |  | there 15 |
| wave | 32 |  |  |
| waveBig | 57 |  |  |
| talk | 77, loop |  |  |
| talkNervous | 63, loop |  |  |
| refuse | 24 |  | there 8 |
| fall | 25 |  | ground 16 |
| fallForward | 35 |  | ground 25 |
| getUp | 24 |  |  |
| lieDown | 32 |  |  |
| sleep | 18, loop |  |  |
| lie | 42, loop |  |  |
| dizzy | 28, loop |  |  |
| crawl | 20, loop | 0.61 |  |
| climb | 14, loop | up 0.79 |  |
| holdLampHigh | 28, loop |  |  |
| point | 11 |  | there 5 |
| carry | 32, loop |  |  |
| type | 24, loop |  |  |
| start | 26, loop from 17 |  | pop 2 |
| startSmall | 13 |  | pop 2 |
| freeze | 33, loop from 21 |  | pop 2 |
| recoil | 24, loop from 12 |  | pop 2 |
| cower | 22, loop from 10; the arms over the head, the head drawn before them so that it stays readable |  | pop 2 |
| coverEars | 31, loop from 7 |  |  |
| gasp | 27, loop from 14 |  | pop 2 |
| handsUp | 19, loop from 7 |  |  |
| hug | 41, loop from 16 |  |  |
| stagger | 19 | -0.95 | near 5, far 9 |
| crawlKnees | 14, loop | 0.50 |  |
| sigh | 31 |  |  |
| shrug | 15 |  |  |
| shiver | 2, loop |  |  |

Not there: children, two people touching (the other one is set by distance; lifting and dragging are in `people.js`), faces.
