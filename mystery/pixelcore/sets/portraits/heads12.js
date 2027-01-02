// @ts-check
// heads12 — THE HEADS OF THE SMALL FIGURES, dot by dot: 13 wide, 12 high from crown to chin, on a body of 50 to 92 px; eight high for who stands far off. s from the side (to the right),
// f from the front, q half turned, b from behind. First a face, over it beard and glasses, then hair, then a hat (hats begin some rows higher: up). Letters: d skin in shadow · s in light · n its folds ·
// o ink: the eye is one dot, and there is no white in it · e its white, for a fright only · z the hair in shade · a hair · h its light · p P Q hat, its light, its shade · w W white cloth · x accent · g G metal.

/** @type {Record<string, { s: string, f: string, q: string }>} */
export const FACE12 = {
  lean: {
    s: '............./...dddddd..../..ddddddds.../..dddddddss../..dddddddss../..dddddddss../..ddddddoss../..dddddddsss./..dddddddss../...dddddsnn../....ddddss.../......ddd....',
    f: '............./...ddddsss.../..dddddssss../..dddddssss../..dddddssss../..dddddssss../..ddoddsoss../..dddddssss../..ddddnssss../...dddnnss.../...dddssss.../....ddss.....',
    q: '............./...dddddd..../..ddddddds.../..dddddddss../..dddddddss../..dddddddss../..ddddodsos../..ddddddnss../..dddddddss../...ddddnnss../....ddddss.../......ddd....',
  },
  square: {
    s: '............./...dddddd..../..ddddddds.../..dddddddss../..dddddddss../..dddddddss../..ddddddoss../..dddddddsss./..dddddddss../..ddddddsnn../..ddddddsss../...dddddss...',
    f: '............./...ddddsss.../..dddddssss../..dddddssss../..dddddssss../..dddddssss../..ddoddsoss../..dddddssss../..ddddnssss../..ddddnnsss../..dddddssss../...ddddsss...',
    q: '............./...dddddd..../..ddddddds.../..dddddddss../..dddddddss../..dddddddss../..ddddodsos../..ddddddnss../..dddddddss../..dddddnnss../..ddddddsss../...dddddss...',
  },
  hook: {
    s: '............./...dddddd..../..ddddddds.../..dddddddss../..dddddddss../..ddddddnss../..ddddddoss../..dddddddsss./..ddddnddsss./...dddnddnn../....ddddss.../......ddd....',
    f: '............./...ddddsss.../..dddddssss../..dddddssss../..dddddssss../..dnnddsnns../..ddoddsoss../..dddddssss../..dnddnssns../...ddnnnss.../...dddssss.../....ddss.....',
    q: '............./...dddddd..../..ddddddds.../..dddddddss../..dddddddss../..ddddddnss../..ddddodsos../..ddddddnss../..ddddnddss../...dddndnns../....ddddss.../......ddd....',
  },
  soft: {
    s: '............./...dddddd..../..ddddddds.../..dddddddss../..dddddddss../..dddddddss../..ddddddoss../..dddddddss../..dddddddsss./...ddddddnn../....dddddss../......ddd....',
    f: '............./...ddddsss.../..dddddssss../..dddddssss../..dddddssss../..dddddssss../..ddoddsoss../..dddddssss../..ddddnssss../...dddnnss.../....ddsss..../.....dds.....',
    q: '............./...dddddd..../..ddddddds.../..dddddddss../..dddddddss../..dddddddss../..ddddodsos../..ddddddnss../..dddddddss../...dddddnns../....dddddss../......ddd....',
  },
  round: {
    s: '............./...dddddd..../..ddddddds.../..dddddddss../..dddddddss../..dddddddss../..ddddddoss../..dddddddsss./..ddddddssss./..ddddddsnn../..ddddddssss./...ddddddss..',
    f: '............./...ddddsss.../..dddddssss../..dddddssss../..dddddssss../..dddddssss../..ddoddsoss../..dddddssss../.dddddnsssss./.ddddnnsssss./..dddddssss../...ddddsss...',
    q: '............./...dddddd..../..ddddddds.../..dddddddss../..dddddddss../..dddddddss../..ddddodsos../..ddddddnss../..ddddddsss../..dddddnnss../..ddddddsss../...ddddddss..',
  },
  child: {
    s: '............./...dddddd..../..ddddddds.../..dddddddss../..dddddddss../..dddddddss../..ddddddoss../..ddddddoss../..dddddddsss./...ddddddns../....ddddds.../.............',
    f: '............./...ddddsss.../..dddddssss../..dddddssss../..dddddssss../..dddddssss../..ddoddsoss../..ddoddsoss../..ddddnssss../...dddnsss.../....ddss...../.............',
    q: '............./...dddddd..../..ddddddds.../..dddddddss../..dddddddss../..dddddddss../..ddddodsos../..ddddodsos../..ddddddnss../...ddddddns../....ddddds.../.............',
  },
};
/** what a fright makes of eyes and mouth: laid over a face, [row, rows …] */
export const WIDE12 = { s: [5, '........o..../.......eo..../............./............./.........oo../.........oo..'], f: [5, '....o...o..../...eo...oe.../............./............./.....ooo...../.....ooo.....'] };
export const FEAR12 = { s: [5, '........o..../.......eo..../............./............./.........oo..'], f: [5, '....o...o..../...eo...oe.../............./............./.....ooo.....'] };
export const SHUT12 = { s: [5, '........d..../.......nn....'], f: [5, '....d...s..../...nn...nn...'] };

/** hair @type {Record<string, { s: string, f: string, b: string }>} */
export const HAIR12 = {
  /** the outline of brand/logo.png: round, short, the jaw runs to a narrow chin */
  logo: {
    s: '....aaaaa..../..aaaaaaaa.../.aaaaaaaaaa../.aaaaaaaaaa../.aaaaaaaaaa../.aaaaaaaaaa../.aaaaaaaaaa../..aaaaaaaaa../..aaaaaaaa.../...aaaaaaa.../....aaaaa..../......aaa....',
    f: '....aaaaa..../..aaaaaaaaa../.aaaaaaaaaaa./.aaaaaaaaaaa./.aaaaaaaaaaa./.aaaaaaaaaaa./.aaaaaaaaaaa./..aaaaaaaaa../..aaaaaaaaa../...aaaaaaa.../....aaaaa..../.....aaa.....',
    b: '....aaaaa..../..aaaaaaaaa../.aaaaaaaaaaa./.aaaaaaaaaaa./.aaaaaaaaaaa./.aaaaaaaaaaa./.aaaaaaaaaaa./..aaaaaaaaa../..aaaaaaaaa../...aaaaaaa.../....aaaaa..../.....aaa.....',
  },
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
    f: '...aaaaaaa.../..aahhhaaaa../.aahhaaaaaaa./.ahhaaoaaaaa./.ahaaa..aaaa./.aha......aa./.aa.......aa./.ah.......aa./.ah.......aa./.aha.....aaa./.ahaa....aaa./.ahaa....aha./.ahaa....aha./.aaaa....aaa./..aa......a../.............',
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
  brim: { up: 3, wide: 3, s: '......pp..ppp....../.....pPPppppp....../.....pPpppppp....../.....pPppppppp...../.....pppppppppp..../.....QQQQQQQQQQ..../.PPPPPPPPPPPPPPPPP./..QQQQQQQQQQQQQQQQ.', f: '......ppp.ppp....../.....pPPpppppp...../.....pPppppppp...../.....pPppppppp...../.....ppppppppp...../.....QQQQQQQQQ...../.PPPPPPPPPPPPPPPPP./..QQQQQQQQQQQQQQQ..', b: '......ppp.ppp....../.....pPPpppppp...../.....pPppppppp...../.....pPppppppp...../.....ppppppppp...../.....QQQQQQQQQ...../.PPPPPPPPPPPPPPPPP./..QQQQQQQQQQQQQQQ..' },
  flaps: { up: 2, wide: 1, s: '....pppppp...../..ppPPPPpppp.../.ppPPpppppppp../.pPPppppPPPPPp./.ppppppPPpppPp./.pppppppppppQQ./.QppppppQQQQQ../..QpppppQ....../..QpPPppQ....../..QpPpppQ....../..Qpppppp....../...Qppppp....../...QQpppQ....../.....QQQ.......', f: '....ppppppp..../..ppPPPPpppp.../.ppPPpppppppp../.pPPPPPPPPPPPp./.pPpppppppppPp./.ppppppppppppp./.pQQQQQQQQQQQp./ppQ.........Qpp/pPp.........ppp/pPp.........ppp/ppp.........ppp/.ppp.......ppp./.Qpp.......ppQ./..QQ.......QQ..', b: '....ppppppp..../..ppPPPPpppp.../.ppPPpppppppp../.pPPppppppppPp./.pPpppppppppPp./.ppppppppppppp./.pQQQQQQQQQQQp./ppQpppppppppQpp/pPppppppppppppp/pPppppppppppppp/pppppppppppppQp/.pppppppppppQp./.QppppppppppQQ./..QQQQQQQQQQQ..' },
  gat: { up: 6, wide: 5, s: '.........pppppp......../.........pPpppp......../.........pPpppp......../.........pPpppp......../........pPpppppp......./........pppppppp......./........QQQQQQQQ......./.PPPPPPPPPPPPPPPPPPPPP./..QQQQQQQQQQQQQQQQQQQ../.......Q.............../.......Q...............', f: '.........ppppp........./.........pPppp........./.........pPppp........./.........pPppp........./........pPppppp......../........ppppppp......../........QQQQQQQ......../.PPPPPPPPPPPPPPPPPPPPP./..QQQQQQQQQQQQQQQQQQQ..', b: '.........ppppp........./.........pPppp........./.........pPppp........./.........pPppp........./........pPppppp......../........ppppppp......../........QQQQQQQ......../.PPPPPPPPPPPPPPPPPPPPP./..QQQQQQQQQQQQQQQQQQQ..' },
  kerchief: { up: 0, wide: 1, s: '....ppppppp..../..ppPPPPpppp.../.ppPPppppppPP../.pPPppppppPPQ../.pPppppppPQ..../.pPpppppPQ...../.ppppppPQ....../.pppppPpQ....../.pQppPpppQ...../.ppQpppppQ...../pppQQppppppQQ../pPpp.QQppppppQ./.Qp....QQpPppQ./..........QpQ../.........Qp.Qp.', f: '....ppppppp..../..ppPPPPppppp../..pPPpppppppp../.pPPpppppppppp./.pPppPPPPPpppp./.pPpQ.....Qppp./.pPpQ.....Qppp./.pppQ.....Qppp./..ppQ.....Qpp../..pppQ...Qppp../...ppppppppp.../....QpPpPpQ..../......QpQ....../.....pp.pp...../.....Q...Q.....', b: '....ppppppp..../..ppPPPPppppp../..pPPpppppppp../.pPPpppppppppp./.pPppppppppppp./.pPppppppppppp./.ppppppppppppp./.ppppppppppppp./..ppppppppppp../..pQpppppppQp../...pQpppppQp.../....pQpppQp..../......QpQ....../.......Q......./...............' },
  cloth: { up: 0, wide: 1, s: '....ppppppp..../..ppPPPPpppp.../.ppPPpppppppp../.pPPpppppppppp./.QQQQQQQQQQQQQ./.pPpppppQ....../.pPppppQ......./pPppppQ......../pPppppQ......../pPpQppQ......../pppQppQ......../ppQppQ........./ppQppQ........./.pQpQ........../.p.pp..........', f: '....ppppppp..../..ppPPPPppppp../..pPPpppppppp../.pPPpppppppppp./.QQQQQQQQQQQQQ./.pPpQ.....Qppp./.pPpQ.....Qppp./.pPQ.......Qpp./.pPQ.......Qpp./.ppQ.......Qpp./.ppQ.......Qpp./.ppQ.......Qpp./.pQ.........Qp./.p...........p./...............', b: '....ppppppp..../..ppPPPPppppp../..pPPpppppppp../.pPPpppppppppp./.QQQQQQQQQQQQQ./.pPpppQppppppp./.pPpppQppppppp./.pPpppQppppQpp./.pPpppQppppQpp./.pppppQppppQpp./.pppppQppppQpp./.pppppQppppQpp./.pppppQppppQpp./.p.pp..p.ppp.p./...............' },
  wrap: { up: 5, s: '..pppppp...../.pPPPPppppp../pPPppppQQppp./pPpppQQpppppp/ppQQQppPPPppp/QQppPPPPppppp/.pPPppppppQQ./.ppppppQQQpp./.QQQQQQpppPp./..pPPPppppp../..QQQQQQQQ.../..QQQQ.......', f: '....pppppp.../..pPPPPppppp./.pPPppppQQppp/.pPpppQQppppp/.ppQQQppPPppp/.QQpPPPPppppp/.pPPppppppQQ./.ppppppQQQpp./.QQQQQQpppPp./..pPPPpppppp./..QQQQQQQQQ..', b: '....pppppp.../..pPPPPppppp./.pPPppppQQppp/.pPpppQQppppp/.ppQQQppPPppp/.QQpPPPPppppp/.pPPppppppQQ./.ppppppQQQpp./.QQQQQQpppPp./..pPPPpppppp./..QpppQpppQ../..QQQQQQQQQ..' },
  weldmask: { up: 7, wide: 2, s: '............QQQ../..........QQPPPQ./........QQPPppPQ./.......QPPpIIppQ./......QPppIiIpPQ./.....QPpppIIppQ../....QQppppppPQ.../....QPpppppPQ..../...QPQpppPPQ...../..QPPQQQQQQ....../..QQQQQQQQQQ...../...QQ............', f: '.....QQQQQQQ...../....QpPPPPPpQ..../....QPpppppPQ..../....QPIIIIIPQ..../....QPIiiiIPQ..../....QPIIIIIPQ..../....QPpppppPQ..../....QPpppppPQ..../...QQpppppppQQ.../...QQQQQQQQQQQ...', b: '.....QQQQQQQ...../....QQQQQQQQQ..../....QQQQQQQQQ..../....QQQQQQQQQ..../....QQQQQQQQQ..../....QQQQQQQQQ..../.....aaaaaaa...../....aaaaaaaaa..../...aaaaaaaaaaa.../...QQQQQQQQQQQ.../...aaaaaaaaaaa...' },
  flyer: { up: 1, s: '....pppppp.../..ppPPPpppp../.ppPPpQQQQQQ./.pPPppQgggggg/.pPppQQgiiIig/.pppppQgggggg/.ppppppQQ..../.pppQQpQ...../.ppQppQp...../.pppQQpp...../..ppppppQ..../...pppppppQ../....QQppppQ..', f: '....ppppp..../..ppPPPpppp../.ppPPppppppp./.pgggggggggp./.pgiiIgiiIgp./.pgggggggggp./.ppQ.....Qpp./.QpQ.....QpQ./.QpQ.....QpQ./.pppQ...Qppp./..pppQQQppp../....ppppp....', b: '....ppppp..../..ppPPPpppp../.ppPPppppppp./.pPpppQppppp./.pQQQQQQQQQp./.pppppQppppp./.pppppQppppp./.pppppQppppp./.pppppQppppp./.pppppQppppp./..ppppppppp../...ppppppp...' },
  gasmask: { up: 0, wide: 3, s: '.................../.................../.................../..........QQQQ...../..........pPPPQ..../.....QQQQQpPgggg.../..........pgiiig.../..........pgiiig.../.....QQQQQppgggpQ../..........ppppppwWW/..........pppppQwWW/...........QpppQwWW/............QQQ.WWW', f: '.................../.................../.................../......QQQQQQQ....../.....pPPPPPPPp...../.....gggpppggg...../....pgiigpgiigp..../....pgiigpgiigp..../.....gggpppggg...../.....ppQwwWQpp...../......QwWwWWQ....../.......wWwWW......./.......WWWWW.......', b: '.................../.................../.................../.................../.................../....QQQQQQQQQQQ..../.................../.................../....QQQQQQQQQQQ....' },
  cap: { up: 1, wide: 2, s: '......pppppp...../.....pPPPpppp..../....pPPppppppp.../....pPpppppppp.../....pppppppppp.../....QQQQQQQQQPPP./.........QQQQQQQQ', f: '......ppppp....../....ppPPPpppp..../...ppPPppppppp.../...pPppppppppp.../...ppppppppppp.../...PPPPPPPPPPP.../....QQQQQQQQQ....', b: '......ppppp....../....ppPPPpppp..../...ppPPppppppp.../...pPppppppppp.../...ppppppppppp.../...pppQQQQQppp...' },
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
  nurse: { up: 1, s: '....wwwww..../...wwwwwww.../..WWWWWWWw...', f: '....wwwww..../...wwwwwww.../...WWWWwww...', b: '....wwwww..../...wwwwwww.../...WWWWWWW...' },
  scrub: { up: 0, s: '....pppp...../..ppPPpppp.../.ppPPpppppp../.pPPpppppppp./.pPpppQQQ..../.ppQQQ......./..QQW......../...a.WWpPPP../...d..pPPPPP./......pPPPPP./.......pPPPP./........ppp..', f: '....ppppp..../..ppPPPpppp../.ppPPppppppp./..pPppppppp../..pQQQQQQQp../............./............./..WppPPPPPW../..dppPPPPPs../...ppPPPPP.../....pPPPP..../.....ppP.....', b: '....ppppp..../..ppPPPpppp../.ppPPppppppp./..pPppppppp../..ppppppppp../..QQQQQQQQQ../...aappaaa.../..WWWpWpWWW../...ddpdpdd...' },
  headset: { up: 1, s: '.....QQ....../....QPp....../............./............./............./....QQQ....../....QPQ....../....QQQ....../......Q....../.......QQ..../.........oo..', f: '....QQQQQ..../...Q.....Q.../............./............./............./.QQ.......QQ./.QP.......QP./.QQ.......QQ./...Q........./....Qoo......', b: '....QQQQQ..../...Q.....Q.../............./............./............./.QQ.......QQ./.QP.......QP./.QQ.......QQ.' },
  /** closed helmets */
  copper: { up: 2, s: '....ppppp..../..ppPPPpppp../.QpPPppppppp./.QpPppoooopp./Qppppooooooop/Qppoopo.Wo.op/Qppoopooooopp/Qppppo.oo.opp/Qppppoooooopp/.QpppppooooP./.QpppppppppP./.QQpppppppp../..QQQQQQQQQ../.QPPPPPPPPPP./QpgppppgpppgP/QpppppppppppP', f: '....ppppp..../..ppPPPpppp../.QpPPppppppp./.Qpppooooopp./Qpppooopooopp/Qppoo.opo.oop/Qpopppppppppp/Qppoo.opo.oop/Qpppooopooopp/.Qpppooooopp./.Qppppppppp../.QQpppppppp../..QQQQQQQQQ../.QPPPPPPPPPP./QpgppppgpppgP/QpppppppppppP', b: '....ppppp..../..ppPPPpppp../.QpPPppppppp./.Qpppppppppp./Qpppppppppppp/Qpppppppppppp/Qpppppppppppp/Qpppppppppppp/QppppQQQppppp/.QpppQQQpppp./.Qppppppppp../.QQpppppppp../..QQQQQQQQQ../.QPPPPPPPPPP./QpgppppgpppgP/QpppppppppppP' },
  bubble: { up: 2, s: '....PPPPP..../..pPPPPPPPP../.pPPPppooooo../QpPPpoooooooo/QpPpoooWWoooo/QpPpooWWooooo/QpPpooWoooooo/QpPpoooooooWo/QpPpooooooWoo/.pPPpooooooo./.QpPPpoooooP./..QpPPPPPPP../..QQpppppp.../.GggggggggG..', f: '....PPPPP..../..pPPPPPPPP../.pPPooooooPP./QpPooooooooPP/QpPoWWoooooPP/QpPoWooooooPP/QpPooooooooPP/QpPooooooWoPP/QpPoooooWooPP/.pPPooooooPP./.QpPPPPPPPP../..QpPPPPPPP../..QQpppppp.../.GggggggggG..', b: '....PPPPP..../..pPPPPPPPP../.pPPPPPPPPPP./QpPPPPPPPPPPP/QpPPPPPPPPPPP/QpPPPPPPPPPPP/QpPPPPPPPPPPP/QpPPPPPPPPPPP/QpPPPPPPPPPPP/.pPPPPPPPPPP./.QpPPPPPPPP../..QpPPPPPPP../..QQpppppp.../.GggggggggG..' },
};
/** a face that is covered: plain black, one edge of light, no eyes */
export const MASK12 = { s: '///....IIIIIII../....IIIIIIH../....IIIIIIH../....IIIIIIH../....IIIIIIH../....IIIIIIH../.....IIIIIH../.....IIIIH.../......III....', f: '///...IIIIIII.../..IIIIIIIHH../..IIIIIIIHH../..IIIIIIIHH../..IIIIIIIHH../..IIIIIIIHH../...IIIIIIH.../....IIIIH..../.....III.....' };
/** a lamp on a hard hat */
export const LAMP12 = { s: [10, 1, '.o/ge/ge/.o'], f: [5, 1, '.o./geg/.o.'] };
/** beards, over the face and under the hair @type {Record<string, { s: string, f: string, long?: number }>} */
export const BEARD12 = {
  moustache: { s: '////////.........aa../........aaa..', f: '////////....aaaaa..../....a...a....' },
  stubble: { s: '/////////....nnn....../....nnnnnn.../......nnn....', f: '/////////...n.....n.../...nnnnnnn.../....nnnnn....' },
  short: { s: '/////...zz......../...zz......../...zaa......./...zaaaa...../...zaaaa..a../....zaaaaaa../.....zaaaa...', f: '/////..z.......z../..z.......z../..za.....az../..zaaaaaaaz../..zaa...aaz../...zaaaaaz.../....zzzzz....' },
  full: { s: '/////...zz......../...zz......../...zaa......./...zaaaaaa../...zaaaa..a../...zaaaaaaa./....zaaaaaa./....zzaaaaa./.....zzaaa.../......zzz....', f: '/////..z.......z../..z.......z../..za.....az../..zaaaaaaaz../..zaa...aaz../..zaaaaaaaz../...zaaaaaz.../...zzaaazz.../....zzzzz..../.....zzz.....' },
  long: { s: '/////...zz......../...zz......../...zaa......./...zaaaaaa../...zaaa..a.../...zaaaaaa../....zaaaaa../.....zaaa.../.....zaaa.../......zaa..../......zz...../......z......', f: '/////..z.......z../..z.......z../..za.....az../..zaaaaaaaz../..zaa...aaz../..zaaaaaaz.../...zaaaaz..../....zaaaz..../....zaaaz..../.....zzz...../.....zz....../.....z.......' },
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
  flaps: { up: 1, wide: 1, s: '...pppp..../.ppPPppp.../.pPpppPPPp./.ppppppQQ../.pppp....../.pPpp....../.pppp....../..Qpp......', f: '...ppppp.../.ppPPpppp../.pPPPPPPPp./.ppQQQQQpp./ppp.....ppp/pPp.....ppp/ppp.....ppp/.Qp.....pQ.', b: '...ppppp.../.ppPPpppp../.pPPPPPPPp./.ppQQQQQpp./ppppppppppp/pPppppppppp/ppppppppppp/.QppppppQQ.' },
  gat: { up: 4, wide: 3, s: '......pppp...../......pPpp...../......pPpp...../.....pPpppp..../.....QQQQQQ..../.PPPPPPPPPPPPP./..QQQQQQQQQQQ..', f: '......ppp....../......pPp....../......pPp....../.....pPppp...../.....QQQQQ...../.PPPPPPPPPPPPP./..QQQQQQQQQQQ..', b: '......ppp....../......pPp....../......pPp....../.....pPppp...../.....QQQQQ...../.PPPPPPPPPPPPP./..QQQQQQQQQQQ..' },
  kerchief: { up: 0, s: '..ppppp../.pPPpppp./pPppppPQ./pPppppQ../ppppQ..../ppppQ..../ppppppQ../Q..QpppQ.', f: '..ppppp../.pPPpppp./pPppppppp/pPQ...Qpp/ppQ...Qpp/ppQ...Qpp/.ppQQQpp./..pQpQp..', b: '..ppppp../.pPPpppp./pPppppppp/pPppppppp/ppppppppp/ppppppppp/.pQpppQp./...pQp...' },
  wrap: { up: 3, s: '.ppppp.../pPPpppQp./pPppQQppp/pQQQpPPpp/.pPPpppQ./.QQQQQQp./.QQQ.....', f: '..ppppp../.pPPpQpp./.pppQQppp/.QQQpPPp./.pPPpppQ./.QQQQQQQ.', b: '..ppppp../.pPPpQpp./.pppQQppp/.QQQpPPp./.pPPpppQ./.QQQQQQQ.' },
  weldmask: { up: 4, wide: 1, s: '.......QQQ./......QpPQ./.....QpIiPQ/.....QpIIPQ/.....QpppPQ/...QQQpppQ./..QPQQQQQ../..QQ.......', f: '...QQQQQ.../..QpPPPpQ../..QPIiIPQ../..QPIIIPQ../..QPpppPQ../..QpppppQ../..QQQQQQQ..', b: '...QQQQQ.../..QQQQQQQ../..QQQQQQQ../..QQQQQQQ../..QQQQQQQ../..QQQQQQQ../..QQQQQQQ..' },
  flyer: { up: 0, s: '..pppp.../.pPPppp../.pPpQggg./.pppQgig./.pQpp..../.pppp..../..pppp.../...pppQ..', f: '..ppppp../.pPPpppp./.pgggggp./.pgigigp./.pQ...Qp./.pp...pp./.ppp.ppp./..ppppp..', b: '..ppppp../.pPPpppp./.pPppppp./.QQQQQQQ./.ppppppp./.ppppppp./.ppppppp./..ppppp..' },
  gasmask: { up: 0, wide: 2, s: '............./............./.......pPp.../...QQQpggg.../.......pgig../...QQQppggww./.......pppwW./........QQWW.', f: '............./............./....pPPPp..../...pgggggp.../...pgipigp.../....ppwpp..../....QwWWQ..../.....WWW.....', b: '............./............./............./...QQQQQQQ.../............./...QQQQQQQ...' },
  peak: { up: 1, s: '..ppppp../.pPPPPpp./.ppppppp./.QQQQQQQ./.....oooo', f: '..ppppp../.pPPPPpp./.ppppppp./.QQQQQQQ./..ooooo..', b: '..ppppp../.pPPPPpp./.ppppppp./.QQQQQQQ.' },
  helmet: { up: 1, s: '..pppp.../.pPPppp../.pPppppp./.ppppppp./QQQQQQQQQ', f: '..ppppp../.pPPpppp./.pPppppp./.ppppppp./QQQQQQQQQ', b: '..ppppp../.pPPpppp./.pPppppp./.ppppppp./QQQQQQQQQ' },
  knit: { up: 1, s: '..pppp.../.pPPppp../.pPppppp./.QPQPQPQ./.QQQ.....', f: '..ppppp../.pPPpppp./.pPppppp./.QPQPQPQ.', b: '..ppppp../.pPPpppp./.pPppppp./.QPQPQPQ./.QQQQQQQ.' },
  brim: { up: 1, wide: 2, s: '....pppp...../...pPPppp..../...pPpppp..../.PPPPPPPPPPP./.QQQQQQQQQQQ.', f: '....ppppp..../...pPPpppp.../...pPppppp.../PPPPPPPPPPPPP/.QQQQQQQQQQQ.', b: '....ppppp..../...pPPpppp.../...pPppppp.../PPPPPPPPPPPPP/.QQQQQQQQQQQ.' },
  veil: { up: 0, s: '..pppp.../.pPPppww./.pPppww../.pPppw.../ppppw..../pppppw.../pppppww../pppppp.../pppppp.../.pppp....', f: '..ppppp../.pPwwwpp./.pw...wp./.pw...wp./.pw...wp./ppw...wpp/pppwwwppp/ppp.w.ppp/.p.....p.', b: '..ppppp../.pPPpppp./.pPppppp./.ppppppp./ppppppppp/ppppppppp/ppppppppp/ppppppppp/.ppppppp.' },
  hood: { up: 1, s: '..ppppp../.pPPpppp./.pPpppooQ/pPpppoo../pppppo.../ppppQo.../ppppQo.../.ppppQ.../.ppppp...', f: '..ppppp../.pPPpppp./.pPooopp./.po...op./.po...op./.po...op./.ppo.opp./.ppppppp.', b: '..ppppp../.pPPpppp./.pPppppp./.ppppppp./.ppppppp./.ppppppp./.ppppppp./.ppppppp.' },
  toque: { up: 3, s: '..wwwww../.wwwwwww./.WwWwwww./.WwwwwWw./..Wwwww../..Wwwww..', f: '..wwwww../.wwwwwww./.WwWwwww./.WwwwwWw./..Wwwww../..Wwwww..', b: '..wwwww../.wwwwwww./.WwWwwww./.WwwwwWw./..Wwwww../..Wwwww..' },
  nurse: { up: 1, s: '...www.../..WWwww..', f: '...www.../..WWwww..', b: '...www.../..WWWWW..' },
  scrub: { up: 0, s: '..pppp.../.pPPppp../.pPppppp./.pQQ...../.aa.WPPP./.d..pPPPP/....pPPP.', f: '..ppppp../.pPPpppp./.pPppppp./........./.WpPPPPW./..pPPPP../...pPP...', b: '..ppppp../.pPPpppp./.pPppppp./.QQQQQQQ./.aapppaa.' },
  copper: { up: 1, s: '..ppppp../.QpPpppp./Qppoooopp/Qpooooo.p/Qppoooopp/Qpppppppp/.QQQQQQQ./QpPPPPPPp', f: '..ppppp../.QpPpppp./Qppooopp./Qpoopoopp/Qppooopp./Qpppppppp/.QQQQQQQ./QpPPPPPPp', b: '..ppppp../.QpPpppp./Qpppppppp/Qpppppppp/QppQQQppp/Qpppppppp/.QQQQQQQ./QpPPPPPPp' },
  bubble: { up: 1, s: '..PPPPP../.pPPoooo./QpPooWooo/QpPoWoooo/QpPoooooo/.pPPoooo./.QpPPPP../.GggggG..', f: '..PPPPP../.pPoooPP./QpoWoooPP/QpoooooPP/QpoooooPP/.pPoooPP./.QpPPPP../.GggggG..', b: '..PPPPP../.pPPPPPP./QpPPPPPPP/QpPPPPPPP/QpPPPPPPP/.pPPPPPP./.QpPPPP../.GggggG..' },
};
/** the piece eight high that stands for one twelve high */
export const FAR = /** @type {Record<string, string>} */ ({ logo: 'crop', swept: 'crop', crop: 'crop', side: 'crop', bob: 'long', bun: 'bun', long: 'long', mop: 'crop', ring: 'ring', slick: 'crop', plaits: 'long', none: 'none', bald: 'none', peak: 'peak', helmet: 'helmet', hard: 'helmet', knit: 'knit', sou: 'brim', cloth: 'kerchief', cap: 'peak', brim: 'brim', flaps: 'flaps', gat: 'gat', kerchief: 'kerchief', wrap: 'wrap', weldmask: 'weldmask', flyer: 'flyer', gasmask: 'gasmask', straw: 'brim', veil: 'veil', hood: 'hood', toque: 'toque', flat: 'knit', nurse: 'nurse', scrub: 'scrub', copper: 'copper', bubble: 'bubble' });
