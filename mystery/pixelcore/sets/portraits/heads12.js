// @ts-check
// heads12 — THE HEADS OF THE SMALL FIGURES, dot by dot: 13 wide, 12 high from crown to chin, on a body of 50 to 92 px; eight high for who stands far off. s from the side (to the right),
// f from the front, b from behind. First a face, over it beard and glasses, then hair, then a hat (hats begin some rows higher: up). Letters: d skin in shadow · s in light · n its folds ·
// o ink · e the white of an eye · a hair · h its light · p P Q hat, its light, its shade · w W white cloth · x accent · g G metal.

/** @type {Record<string, { s: string, f: string }>} */
export const FACE12 = {
  lean: {
    s: '............./...dddddd..../..ddddddds.../..dddddddss../..dddddddss../..ddddddoos../..ddddddeos../..dddddddsss./..dddddddss../...ddddddoo../....dddddss../......dddd...',
    f: '............./...ddddsss.../..dddddssss../..dddddssss../..dddddssss../..doodsooss../..deodsoess../..dddddssss../..ddddnssss../...ddnnss.../...dddsss..../....ddss.....',
  },
  square: {
    s: '............./...dddddd..../..ddddddds.../..dddddddss../..dddddddss../..dddddoooss./..ddddddeos../..dddddddsss./..dddddddsss./..dddddddoo../..ddddddsss../...dddddsss..',
    f: '............./...ddddsss.../..dddddssss../..dddddssss../..dddddssss../..dooodooos../..deodsoess../..dddddssss../..ddddnssss../..dddnnoss../..dddddssss../...ddddsss...',
  },
  hook: {
    s: '............./...dddddd..../..ddddddds.../..dddddddss../..ddddddnss../..ddddddoos../..ddddddeoss./..dddddddssss/..dddddnd.ss./...ddddddoo../...dddddsss../.....ddddss..',
    f: '............./...ddddsss.../..dddddssss../..dddddssss../..ddnndnnss../..doodsooss../..deodsoess../..dddddssss../..dnddnssns../...ddnnss.../...dddssss.../....ddss.....',
  },
  soft: {
    s: '............./...dddddd..../..ddddddds.../..dddddddss../..dddddddss../..dddddddss../..dddddoeos../..ddddddoss../..dddddddsss./...ddddddxx../....dddddss../......ddd....',
    f: '............./...ddddsss.../..dddddssss../..dddddssss../..dddddssss../..dddddssss../..oeddsseos../..dooddsoos../..dddddssss../...ddxxss.../....dddss..../.....dds.....',
  },
  round: {
    s: '............./...dddddd..../..ddddddds.../..dddddddss../..dddddddss../..ddddddoos../..ddddddeos../..dddddddssss/..ddddddssss./..dddddddoo../..ddddddssss./...ddddddss..',
    f: '............./...ddddsss.../..dddddssss../..dddddssss../..dddddssss../..doodsooss../..deodsoess../.dddddssssss./.ddddddnsssss/.ddddnnnosss./..dddddssss../...ddddsss...',
  },
  child: {
    s: '............./...ddddddd.../..ddddddddd../..dddddddss../..dddddddsss./..dddddddsss./..dddddddsss./..dddddoeoss./..ddddddoeoss/..dddddddsss./...dddddoos../.....dddd....',
    f: '............./...ddddsss.../..dddddssss../..dddddssss../..dddddssss../..dddddssss../..dddddssss../..oeddsseos../..ooddsooss../..dddddssss../...ddnnsss.../....ddss.....',
  },
};
/** what a fright makes of eyes and mouth: laid over a face, [row, rows …] */
export const WIDE12 = { s: [4, '........oo.../........eee../.......eeoe../........ee.../............./.........oo../........ooo../.........oo..'], f: [4, '...oo..oo..../..eee.seee../..eoe.seoe../............./............./.....ooo...../.....ooo...../.....ooo.....'] };
export const FEAR12 = { s: [4, '........oo.../........eee../.......eeoe'], f: [4, '...oo..oo..../..eee.seee../..eoe.seoe.'] };
export const SHUT12 = { s: [5, '............./.......ooo...'], f: [5, '............./..ooo..ooo...'] };

/** hair @type {Record<string, { s: string, f: string, b: string }>} */
export const HAIR12 = {
  swept: {
    s: '....aaaaaa.../..aaahhhaaa../.aahhhaaahaa./.ahhaaaaaaaa./.ahaaaaada.../.aaaaaad..../.aaaad....../..aaad....../..aaa......./...aa......../............./.............',
    f: '....aaaaaa.../..aaahhhaaa../.aahhhaaahaa./.ahhaaaaaaaa./.aaaa.aa.aaa./.aa......a.a./..a.......a../............./............./............./............./.............',
    b: '....aaaaaa.../..aaahhhaaa../.aahhhaaahaa./.ahhaaaaaaaa./.ahaaaaaaaaa./.aaaahaaaaaa./.aaaahaaaaaa./..aaaaaahaa../..aaaaaaaaa../...aaaaaaa.../....a.aa...../.............',
  },
  crop: {
    s: '...aaaaaa..../..aahhhhaa.../..ahhaaaaaa../.aahaaaaaaa../.aaaaaaa....../.aaaaaa....../.aaaaad....../..aaaa......./..aaa......../............./............./.............',
    f: '...aaaaaaa.../..aahhhaaaa../..ahhaaaaaa../..aaaaaaaaa../..aa.....aa../..a.......a../..a.......a../............./............./............./............./.............',
    b: '...aaaaaaa.../..aahhhaaaa../..ahhaaaaaa../..aaaaaaaaa../..aaaaaaaaa../..aaaaaaaaa../..aaaaaaaaa../..aaaaaaaaa../...aaaaaaa.../...ddddddd.../....ddddd..../.............',
  },
  side: {
    s: '..aaaaaaaa.../.aahhhhhhaa../.ahhaaaaaaaa./.aahaaaaaaaa./.ahaaaa......./.ahaaad....../.aaaaad....../.aaaaa......./..aaaa......./..aaa......../............./.............',
    f: '...aaaaaaa.../..ahhhhhaaaa./..ahhaaaaaaa./..aahaaaaaaa./..a.haaa..aa./..a.......aa./..a.......a../............./............./............./............./.............',
    b: '...aaaaaaa.../..ahhhhaaaa../..ahhaaaaaa../..ahaaaaaaa../..ahaaahaaa../..aaaaahaaa../..aaaaahaaa../..aaaaaaaaa../..aaaaaaaaa../...aaaaaaa.../....ddddd..../.............',
  },
  bob: {
    s: '...aaaaaa..../..aahhhhaa.../.aahhaaaaaaa./.ahhaaaaaaaa./.ahaaaaaaaaa./.ahaaaaaa..../aahaaoaaa..../aahaaoaaa..../aaaaaoaaaa.../aaaaaoaaaa.../aaaaaaaaaa.../.aaaaaaaa....',
    f: '...aaaaaaa.../..aahhhaaaa../.aahhaaaaaaa./.ahhaaaaaaaa./.ahaaaaaaaaa./.ahaaaaaaaaa./.aa.......aa./.aa.......aa./.aa.......aa./.aaa.....aaa./.aaa.....aaa./..aa.....aa..',
    b: '...aaaaaaa.../..aahhhaaaa../.aahhaaaaaaa./.ahhaaaaaaaa./.ahaaaaaaaaa./.ahaaaoaaaaa./.aaaaaoaaaaa./.aaaaaoaaaaa./.aaaaaoaaaaa./.aaaaaoaaaaa./.aaaaaaaaaaa./..aaaaaaaaa..',
  },
  bun: {
    s: '....aaaaa..../..oaahhhaaa../aaoahaaaaaa../ahaoaaaaaaa../aaaoaaaaa..../.aaoaaaa...../...aaaa....../...aaa......./...a........./............./............./.............',
    f: '....aahaa..../...aaaaaaa.../..aahhaaaaa../..ahaaaaaaa../..aaa...aaa../..aa.....aa../..a.......a../............./............./............./............./.............',
    b: '....aaaaa..../...aahhaaa.../..aaaaaaaaa../..aaoooooaa../..aoaahaaoa../..aoahaaaoa../..aoaaaaaoa../..aaoooooaa../...aaaaaaa.../....ddddd..../....ddddd..../.............',
  },
  long: {
    s: '...aaaaaa..../..aahhhhaa.../.aahhaaaaaa../.ahhaaaaaaaa./.ahaaaaaaa.../aahaaaaaa..../aahaaoaa...../ahhaaoaa...../ahaaaoaaa..../aaaaaoaaa..../aaahaoaaa..../aaahaaaaa..../aahaaaaa...../aahaaaaa...../.aaaaaa....../..aaaa.......',
    f: '...aaaaaaa.../..aahhhaaaa../.aahhaaaaaaa./.ahhaaoaaaaa./.ahaao...aaa./.ahao.....aa./.aaa......aa./.aaa......aa./.aaa......aa./.aaaa....aaa./.ahaa....aaa./.ahaa....aha./.ahaa....aha./.aaaa....aaa./..aa......a../.............',
    b: '...aaaaaaa.../..aahhhaaaa../.aahhaaaaaaa./.ahhaaaaaaaa./.ahaaaoaaaaa./.ahaaaoaaaaa./.aaaaaoaaaaa./.aaaaaoaahaa./.aaahaoaahaa./.aaahaoaahaa./.aaahaaaahaa./.aaaaaaaaaaa./.ahaaaaaaaaa./.aaaaaaaaaaa./..aa.aaaa.a../.............',
  },
  mop: {
    s: '..a.aaaaa.a../.aaahhhaaaa../..ahhaaahaaa./aaahaaahaaaaa/.ahaaaaaaaaa./aahaaaaaaaa../.aaaaaaa.a.../aaaaaad....../.aaaaa......./..aaa......../..a........../.............',
    f: '..a.aaaaa.a../.aaahhhaaaaa./..ahhaaahaaa./aaahaaahaaaaa/.ahaaaaaaaaa./.aaaaaaaaaaa./.aa.a.a.a.aa./.a.........a./............./............./............./.............',
    b: '..a.aaaaa.a../.aaahhhaaaaa./..ahhaaahaaa./aaahaaahaaaaa/.ahaaaaaaaaa./.aahaaaahaaa./.aaaaaaaaaaa./.aaahaaaaaaa./..aaaahaaaa../...aa.aaa.a../....ddddd..../.............',
  },
  ring: {
    s: '....ddddd..../...ddddsss.../..ddddddsss../..dddddddss../.hddddddd..../.ahhhhd....../.aaahhd....../.aaaah......./..aaaa......./...aa......../............./.............',
    f: '....dddss..../...ddddsss.../..dddddssss../..dddddssss../.a.........a./.ah.......ha./.ah.......ha./..a.......a../............./............./............./.............',
    b: '....ddddd..../...ddddddd.../..ddddddddd../..ddddddddd../.addddddddda./.ahhhhhhhhha./.aaahhahhaaa./.aaaaaaaaaaa./..aaaaaaaaa../...aaaaaaa.../....ddddd..../.............',
  },
  slick: {
    s: '....aaaaaa.../..aaahhhhaa../.aahhaaaaaa../aaahaahhha.../aahaahaa...../.ahaahad...../.aahaad....../.aaaaa......./..aaaa......./...aa......../............./.............',
    f: '....aaaaa..../...ahahaha.../..aahahahaa../..ahaahaaha../..aa.....aa../..a.......a../..a.......a../............./............./............./............./.............',
    b: '....aaaaa..../...ahahaha.../..aahahahaa../..ahaahaaha../..ahaahaaha../..ahaahaaha../..aahahahaa../..aaaaaaaaa../...aaaaaaa.../....ddddd..../....ddddd..../.............',
  },
  plaits: {
    s: '...aaaaaa..../..aahhhhaaa../.aahhaaaaaaa./.ahhaaaaaaaa./.ahaaaaaaaaa./.aaaaaaa....../.aaaaad....../.aaaad......./..aaa......../..aaa......../..aoa......../..aaa......../..oaa......../..aaa......../..xxx......../...a.........',
    f: '...aaaaaaa.../..aahhohaaa../.aahhaohaaaa./.ahhaaoaaaaa./.ahaaaaaaaaa./.aa.......aa./.aa.......aa./..a.......a../.aa.......aa./.aa.......aa./.ao.......oa./.aa.......aa./.xx.......xx./.aa.......aa./............./.............',
    b: '...aaaaaaa.../..aahhohaaa../.aahhaohaaaa./.ahhaaoaaaaa./.ahaaaoaaaaa./.aaaaaoaaaaa./.aaaaaoaaaaa./..aaaaoaaaa../..aaa.d.aaa../.aaa.ddd.aaa./.aoa.....aoa./.aaa.....aaa./.xxx.....xxx./..a.......a../............./.............',
  },
  none: { s: '', f: '', b: '............./...ddddddd.../..ddddddddd../..ddddddddd../..ddddddddd../..ddddddddd../..ddddddddd../..ddddddddd../...ddddddd.../...ddddddd.../....ddddd..../.............' },
  bald: { s: '....ddddd..../...dddddss.../..ddddddsss../..dddddddss../..dndddd...../..dnnddd...../..ddnddd...../............./............./............./............./.............', f: '....dddss..../...ddddsss.../..dddddssss../..dddddssss../.n.........n./.n.........n./............./............./............./............./............./.............', b: '....ddddd..../...ddddddd.../..ddddddddd../..ddddddddd../.nddddddddd n/.nddddddddd.n/..ddddddddd../..ddddddddd../...ddddddd.../...dnnnnnd.../....ddddd..../.............' },
};
/** hats; up: rows over the crown where the drawing begins @type {Record<string, { up: number, s: string, f: string, b: string }>} */
export const HAT12 = {
  peak: { up: 2, s: '...ppppppp.../..pPPPPPPPp../.ppPpppppppp./.ppppppppgppp./..QQQQQQgQQ../..QQQQQQQQQ../.......ooooo./.........oooo', f: '...ppppppp.../..pPPPPPPPp../.pPPpppppppp./.pppppgggpppp/..QQQQgQQQQ../..QQQQQQQQQ../..ooooooooo../...ooooooo...', b: '...ppppppp.../..pPPPPPPPp../.pPPpppppppp./.ppppppppppp./..QQQQQQQQQ../..QQQQQQQQQ..' },
  helmet: { up: 1, s: '....ppppp..../..ppPPPPppp../.ppPPppppppp./.pPPpppppppp./.pPppppppppp./.ppppppppppQ./QQQQQQQQQQQQQ/.Q.....Q...../.......n...../........n..../.........n...', f: '....ppppp..../..ppPPPpppp../.ppPPppppppp./.pPPpppppppp./.pPppppppppp./.ppppppppppp./QQQQQQQQQQQQQ/..n.......n../..n.......n../...n.....n.../....nnnnn....', b: '....ppppp..../..ppPPPpppp../.ppPPppppppp./.pPPpppppppp./.pPppppppppp./.ppppppppppp./.ppppppppppp./QQQQQQQQQQQQQ' },
  hard: { up: 1, s: '....pQQpp..../...pPPpQpp.../..pPPpppQpp../.ppPppppQppp./.ppppppppppp./.ppppppppppp./.QQQQQQQQQQQQ', f: '....pQQQp..../...pPQQQpp.../..pPPQQQppp../..pPpQQQppp../..pppQQQppp../..ppppppppp../.QQQQQQQQQQQ.', b: '....pQQQp..../...pPQQQpp.../..pPPQQQppp../..pPpQQQppp../..pppQQQppp../..ppppppppp../..QQQQQQQQQ..' },
  knit: { up: 1, s: '....ppppp..../...pPPPppp.../..pPPpppppp../..pPppppppp../.QPQPQPQPQPQ./.QPQPQPQPQPQ./.QQQQQQ.......', f: '....ppppp..../...pPPPppp.../..pPPpppppp../..pPppppppp../.QPQPQPQPQPQ./.QPQPQPQPQPQ.', b: '....ppppp..../...pPPPppp.../..pPPpppppp../..pPppppppp../.QPQPQPQPQPQ./.QPQPQPQPQPQ./.QQQQQQQQQQQ.' },
  sou: { up: 1, s: '....pppp...../...pPPppp..../..pPPppppp.../..pPpppppp.../.pppppppppp../pPPPPPPPPPPP./pQQQQQQQQQQQp/pQQ........../QQ.........../Q............', f: '....ppppp..../...pPPPppp.../..pPPpppppp../..pPppppppp../.ppppppppppp./PPPPPPPPPPPPP/pQQQQQQQQQQQp/pQ.........Qp/Q...........Q', b: '....ppppp..../...pPPPppp.../..pPPpppppp../..pPppppppp../.ppppppppppp./PPPPPPPPPPPPP/ppppppppppppp/pppppQppppppp/.pppQpppppp../..QQQQQQQQQ..' },
  straw: { up: 2, wide: 4, s: '.......pppppp......../......pPPPPppp......./......pPpppppp......./......pppppppp......./......xxxxxxxx......./.PPPPPPPPPPPPPPPPPPP./.QQQQQQQQQQQQQQQQQQQ.', f: '.......ppppppp......./......pPPPPpppp....../......pPppppppp....../......ppppppppp....../......xxxxxxxxx....../PPPPPPPPPPPPPPPPPPPPP/QQQQQQQQQQQQQQQQQQQQQ', b: '.......ppppppp......./......pPPPPpppp....../......pPppppppp....../......ppppppppp....../......xxxxxxxxx....../PPPPPPPPPPPPPPPPPPPPP/QQQQQQQQQQQQQQQQQQQQQ' },
  veil: { up: 0, s: '....ppppp..../..ppPPPpppp../.ppPPppppWWw./.pPPpppppWd../.pPppppWWd.../.pPpppWWd..../.pPpppWWd..../ppPpppWWd..../ppPpppWWW..../pppppppWWWWw./pPpppppWWWW../pPpppppppWW../pPpppppppp.../ppppppppp..../.pppppppp..../..ppppp......', f: '....ppppp..../..pppPPpppp../.ppPwwwwwppp./.pPwwwwwwwpp./.pPw.....wpp./.pPw.....wpp./.pPw.....wpp./.ppw.....wpp./.ppw.....wpp./.ppww...wwpp./pppwwwwwwwppp/ppp.wwwww.ppp/ppp..www..ppp/ppp.......ppp/.pp.......pp./.............', b: '....ppppp..../..pppPPpppp../.ppPPppppppp./.pPPpppppppp./.pPppppppppp./.pPpppQppppp./.pPpppQppppp./.ppppppppQpp./.ppQpppppQpp./.ppQpppppQpp./pppQppppppppp/ppppppppppppp/ppppppppppppp/ppppppppppppp/.ppppppppppp./...ppppppp...' },
  hood: { up: 1, s: '....ppppp..../..ppPPPpppp../.ppPPpppppppp/.pPPpppppooop/ppPpppppooooQ/ppppppppoo.Q./pPppppppo..../pPpppppQo..../pPpppppQo..../pppppppQo..../.pppppppQoo../.ppppppppQQ../.pppppppppp..', f: '....ppppp..../..ppPPPpppp../.ppPPppppppp./.pPPoooooppp./.pPooooooopp./.pPoo...oopp./.ppo.....opp./.ppo.....opp./.ppo.....opp./.ppo.....opp./.ppoo...oopp./.pppoooooppp./..ppppppppp..', b: '....ppppp..../..ppPPPpppp../.ppPPppppppp./.pPPpppppppp./.pPppppQpppp./.pPppppQpppp./.ppppppQpppp./.ppppppQpppp./.ppppppppppp./.ppppppppppp./.ppppppppppp./..ppppppppp../...ppppppp...' },
  toque: { up: 5, s: '....wwwww..../..wwwwwwwww../.WwwwwWwwwww./.WWwwwWwwwww./.WWwwwwwwwww./..WWwwwwwww../..Wwwwwwwww../..WWwwwwwww../..WWwwwwwww..', f: '....wwwww..../..wwwwwwwww../.WwwwwWwwwww./.WWwwwWwwwww./.WWwwwwwwwww./..WWwwwwwww../..Wwwwwwwww../..WWwwwwwww../..WWwwwwwww..', b: '....wwwww..../..wwwwwwwww../.WwwwwWwwwww./.WWwwwWwwwww./.WWwwwwwwwww./..WWwwwwwww../..Wwwwwwwww../..WWwwwwwww../..WWwwwwwww..' },
  flat: { up: 0, s: '...pppppp..../..pPPPPpppp../.pPPPppppppp./.pppppppppppp/..QQQQQQQQQQQ', f: '...ppppppp.../..pPPPPpppp../.pPPpppppppp./.ppppppppppp./..QQQQQQQQQ..', b: '...ppppppp.../..pPPPPpppp../.pPPpppppppp./.ppppppppppp./..QQQQQQQQQ..' },
  nurse: { up: 2, s: '...w......w../...wwwwwwww../...Wwwwwxww../...WWwwxxxw../....WWwwxww..', f: '...w.....w.../...wwwxwww.../...Wwxxxww.../....WwxwwW...', b: '...w.....w.../...wwwwwww.../...Wwwwwww.../....WwwwwW...' },
  scrub: { up: 0, s: '....pppp...../..ppPPpppp.../.ppPPpppppp../.pPPpppppppp./.pPpppQQQ..../.ppQQQ......./..QQW......../...a.WWpPPP../...d..pPPPPP./......pPPPPP./.......pPPPP./........ppp..', f: '....ppppp..../..ppPPPpppp../.ppPPppppppp./..pPppppppp../..pQQQQQQQp../............./............./..WppPPPPPW../..dppPPPPPs../...ppPPPPP.../....pPPPP..../.....ppP.....', b: '....ppppp..../..ppPPPpppp../.ppPPppppppp./..pPppppppp../..ppppppppp../..QQQQQQQQQ../...aappaaa.../..WWWpWpWWW../...ddpdpdd...' },
  headset: { up: 1, s: '.....QQ....../....QPp....../............./............./............./....QQQ....../....QPQ....../....QQQ....../......Q....../.......QQ..../.........oo..', f: '....QQQQQ..../...Q.....Q.../............./............./............./.QQ.......QQ./.QP.......QP./.QQ.......QQ./...Q........./....Qoo......', b: '....QQQQQ..../...Q.....Q.../............./............./............./.QQ.......QQ./.QP.......QP./.QQ.......QQ.' },
  /** closed helmets */
  copper: { up: 2, s: '....ppppp..../..ppPPPpppp../.QpPPppppppp./.QpPppoooopp./Qppppooooooop/Qppoopo.Wo.op/Qppoopooooopp/Qppppo.oo.opp/Qppppoooooopp/.QpppppooooP./.QpppppppppP./.QQpppppppp../..QQQQQQQQQ../.QPPPPPPPPPP./QpgppppgpppgP/QpppppppppppP', f: '....ppppp..../..ppPPPpppp../.QpPPppppppp./.Qpppooooopp./Qpppooopooopp/Qppoo.opo.oop/Qpopppppppppp/Qppoo.opo.oop/Qpppooopooopp/.Qpppooooopp./.Qppppppppp../.QQpppppppp../..QQQQQQQQQ../.QPPPPPPPPPP./QpgppppgpppgP/QpppppppppppP', b: '....ppppp..../..ppPPPpppp../.QpPPppppppp./.Qpppppppppp./Qpppppppppppp/Qpppppppppppp/Qpppppppppppp/Qpppppppppppp/QppppQQQppppp/.QpppQQQpppp./.Qppppppppp../.QQpppppppp../..QQQQQQQQQ../.QPPPPPPPPPP./QpgppppgpppgP/QpppppppppppP' },
  bubble: { up: 2, s: '....PPPPP..../..pPPPPPPPP../.pPPPppooooo../QpPPpoooooooo/QpPpoooWWoooo/QpPpooWWooooo/QpPpooWoooooo/QpPpoooooooWo/QpPpooooooWoo/.pPPpooooooo./.QpPPpoooooP./..QpPPPPPPP../..QQpppppp.../.GggggggggG..', f: '....PPPPP..../..pPPPPPPPP../.pPPooooooPP./QpPooooooooPP/QpPoWWoooooPP/QpPoWooooooPP/QpPooooooooPP/QpPooooooWoPP/QpPoooooWooPP/.pPPooooooPP./.QpPPPPPPPP../..QpPPPPPPP../..QQpppppp.../.GggggggggG..', b: '....PPPPP..../..pPPPPPPPP../.pPPPPPPPPPP./QpPPPPPPPPPPP/QpPPPPPPPPPPP/QpPPPPPPPPPPP/QpPPPPPPPPPPP/QpPPPPPPPPPPP/QpPPPPPPPPPPP/.pPPPPPPPPPP./.QpPPPPPPPP../..QpPPPPPPP../..QQpppppp.../.GggggggggG..' },
};
/** a lamp on a hard hat */
export const LAMP12 = { s: [10, 1, '.o/ge/ge/.o'], f: [5, 1, '.o./geg/.o.'] };
/** beards, over the face and under the hair @type {Record<string, { s: string, f: string, long?: number }>} */
export const BEARD12 = {
  moustache: { s: '/////////........aaa..', f: '/////////...aaaaaa....' },
  stubble: { s: '/////////...nnnn....../....nnnnnnn../......nnnn...', f: '/////////...n....n..../...nnnnnn..../....nnnn.....' },
  short: { s: '/////...aa......../...aaa......./...aaaa....../...aaaaaaa.../...aaaaa..a../....aaaaaaa../.....aaaaa...', f: '/////..a.......a../..a.......a../..aa.....aa../..aaaaaaaaa../..aaa...aaa../...aaaaaaa.../....aaaaa....' },
  full: { s: '/////...aa......../...aaa......./...aaaa....../...aahaaaaa../...ahaaa..a../...ahaaaaaaa./....ahhaaaaa./....ahaaaaa../.....aaaaa.../......aaa....', f: '/////..a.......a../..a.......a../..aa.....aa../..aaaaaaaaa../..aha...aaa../..ahhaaaaaa../...ahhaaaa.../...aahaaaa.../....aaaaa..../.....aaa.....' },
  long: { s: '/////...aa......../...aaa......./...aaaa....../...aahaaaaa../...ahaaa..a../...ahaaaaaa../....ahhaaaa../.....ahaaa.../.....ahaaa.../......aaa..../......aa...../......a......', f: '/////..a.......a../..a.......a../..aa.....aa../..aaaaaaaaa../..aha...aaa../..ahhaaaaaa../...ahhaaaa.../....ahaaa..../....ahaaa..../.....aaa...../.....aa....../.....a.......' },
};
/** glasses */
export const GLASS12 = /** @type {Record<string, { s: string, f: string }>} */ ({
  round: { s: '/////...oooogggo../.......geogo./........ggg..', f: '/////..gggogggo.../..geogoeg..../..ggg.ggg....' },
  half: { s: '///////...ooogggg../........ggg..', f: '///////..ggg..ggg.../' },
  dark: { s: '/////...ooooooo.../........ooo../.............', f: '/////..ooooooooo../..ooo...ooo../' },
});

// ---------------------------------------------------------------------------------------------------------------- eight dots high: who stands far off
/** 9 wide, 8 high @type {Record<string, { s: string, f: string }>} */
export const FACE8 = { lean: { s: '........./..dddd.../.dddddss./.dddddss./.ddddoss./.ddddddss/..ddddss./...ddd...', f: '........./..ddsss../.dddssss./.dddssss./.dodsoss./.dddssss./..dddss../...dds...' } };
/** @type {Record<string, { s: string, f: string, b: string }>} */
export const HAIR8 = {
  crop: { s: '..aaaa.../.ahhaaaa./.ahaaaaa./.aaaa..../.aaad..../..aa...../........./.........', f: '..aaaaa../.ahhaaaa./.ahaaaaa./.a.....a./.a.....a./........./........./.........', b: '..aaaaa../.ahhaaaa./.ahaaaaa./.aaaaaaa./.aaaaaaa./.aaaaaaa./..ddddd../...ddd...' },
  long: { s: '..aaaa.../.ahhaaaa./.ahaaaaa./aaaaaa.../ahaaa..../ahaaa..../aaaaa..../aaaaaa.../aaaaa..../.aaa.....', f: '..aaaaa../.ahhaaaa./.ahaaaaa./aaa...aaa/aha...aaa/aha...aaa/aaa...aaa/aaa...aaa/.a.....a.', b: '..aaaaa../.ahhaaaa./.ahaaaaa./aahaaaaaa/ahaaaaaaa/ahaaaaaaa/aaaaaaaaa/aaaaaaaaa/.aaaaaaa./..aaaaa..' },
  bun: { s: '..aaaa.../.ahhaaaa./aoaaaaaa./aaoaa..../aa.ad..../........./........./.........', f: '..aaaaa../.ahhaaaa./.aaaaaaa./.a.....a./........./........./........./.........', b: '..aaaaa../.ahhaaaa./.aoooaaa./.aoaoaaa./.aoooaaa./..aaaaa../..ddddd../...ddd...' },
  ring: { s: '..dddd.../.dddddss./.dddddss./.aaadd.../.aaad..../..aa...../........./.........', f: '..dddss../.dddssss./.dddssss./.a.....a./.a.....a./........./........./.........', b: '..ddddd../.ddddddd./.ddddddd./.aaaaaaa./.aaaaaaa./..aaaaa../..ddddd../...ddd...' },
  none: { s: '', f: '', b: '........./..ddddd../.ddddddd./.ddddddd./.ddddddd./.ddddddd./..ddddd../...ddd...' },
};
/** @type {Record<string, { up: number, wide?: number, s: string, f: string, b: string }>} */
export const HAT8 = {
  peak: { up: 1, s: '..ppppp../.pPPPPpp./.ppppppp./.QQQQQQQ./.....oooo', f: '..ppppp../.pPPPPpp./.ppppppp./.QQQQQQQ./..ooooo..', b: '..ppppp../.pPPPPpp./.ppppppp./.QQQQQQQ.' },
  helmet: { up: 1, s: '..pppp.../.pPPppp../.pPppppp./.ppppppp./QQQQQQQQQ', f: '..ppppp../.pPPpppp./.pPppppp./.ppppppp./QQQQQQQQQ', b: '..ppppp../.pPPpppp./.pPppppp./.ppppppp./QQQQQQQQQ' },
  knit: { up: 1, s: '..pppp.../.pPPppp../.pPppppp./.QPQPQPQ./.QQQ.....', f: '..ppppp../.pPPpppp./.pPppppp./.QPQPQPQ.', b: '..ppppp../.pPPpppp./.pPppppp./.QPQPQPQ./.QQQQQQQ.' },
  brim: { up: 1, wide: 2, s: '....pppp...../...pPPppp..../...pPpppp..../.PPPPPPPPPPP./.QQQQQQQQQQQ.', f: '....ppppp..../...pPPpppp.../...pPppppp.../PPPPPPPPPPPPP/.QQQQQQQQQQQ.', b: '....ppppp..../...pPPpppp.../...pPppppp.../PPPPPPPPPPPPP/.QQQQQQQQQQQ.' },
  veil: { up: 0, s: '..pppp.../.pPPppww./.pPppww../.pPppw.../ppppw..../pppppw.../pppppww../pppppp.../pppppp.../.pppp....', f: '..ppppp../.pPwwwpp./.pw...wp./.pw...wp./.pw...wp./ppw...wpp/pppwwwppp/ppp.w.ppp/.p.....p.', b: '..ppppp../.pPPpppp./.pPppppp./.ppppppp./ppppppppp/ppppppppp/ppppppppp/ppppppppp/.ppppppp.' },
  hood: { up: 1, s: '..ppppp../.pPPpppp./.pPpppooQ/pPpppoo../pppppo.../ppppQo.../ppppQo.../.ppppQ.../.ppppp...', f: '..ppppp../.pPPpppp./.pPooopp./.po...op./.po...op./.po...op./.ppo.opp./.ppppppp.', b: '..ppppp../.pPPpppp./.pPppppp./.ppppppp./.ppppppp./.ppppppp./.ppppppp./.ppppppp.' },
  toque: { up: 3, s: '..wwwww../.wwwwwww./.WwWwwww./.WwwwwWw./..Wwwww../..Wwwww..', f: '..wwwww../.wwwwwww./.WwWwwww./.WwwwwWw./..Wwwww../..Wwwww..', b: '..wwwww../.wwwwwww./.WwWwwww./.WwwwwWw./..Wwwww../..Wwwww..' },
  nurse: { up: 1, s: '..w...w../..wwwxw../..Wwww...', f: '..w...w../..wwxww../...www...', b: '..w...w../..wwwww../...www...' },
  scrub: { up: 0, s: '..pppp.../.pPPppp../.pPppppp./.pQQ...../.aa.WPPP./.d..pPPPP/....pPPP.', f: '..ppppp../.pPPpppp./.pPppppp./........./.WpPPPPW./..pPPPP../...pPP...', b: '..ppppp../.pPPpppp./.pPppppp./.QQQQQQQ./.aapppaa.' },
  copper: { up: 1, s: '..ppppp../.QpPpppp./Qppoooopp/Qpooooo.p/Qppoooopp/Qpppppppp/.QQQQQQQ./QpPPPPPPp', f: '..ppppp../.QpPpppp./Qppooopp./Qpoopoopp/Qppooopp./Qpppppppp/.QQQQQQQ./QpPPPPPPp', b: '..ppppp../.QpPpppp./Qpppppppp/Qpppppppp/QppQQQppp/Qpppppppp/.QQQQQQQ./QpPPPPPPp' },
  bubble: { up: 1, s: '..PPPPP../.pPPoooo./QpPooWooo/QpPoWoooo/QpPoooooo/.pPPoooo./.QpPPPP../.GggggG..', f: '..PPPPP../.pPoooPP./QpoWoooPP/QpoooooPP/QpoooooPP/.pPoooPP./.QpPPPP../.GggggG..', b: '..PPPPP../.pPPPPPP./QpPPPPPPP/QpPPPPPPP/QpPPPPPPP/.pPPPPPP./.QpPPPP../.GggggG..' },
};
/** the piece eight high that stands for one twelve high */
export const FAR = /** @type {Record<string, string>} */ ({ swept: 'crop', crop: 'crop', side: 'crop', bob: 'long', bun: 'bun', long: 'long', mop: 'crop', ring: 'ring', slick: 'crop', plaits: 'long', none: 'none', bald: 'none', peak: 'peak', helmet: 'helmet', hard: 'helmet', knit: 'knit', sou: 'brim', straw: 'brim', veil: 'veil', hood: 'hood', toque: 'toque', flat: 'knit', nurse: 'nurse', scrub: 'scrub', copper: 'copper', bubble: 'bubble' });
