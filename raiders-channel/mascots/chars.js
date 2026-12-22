// Original fan-page characters. No team logo, shield, helmet, eyepatch or crossed swords anywhere.
const OL = '#0a0a0c';
const lerp = (a, b, t) => a + (b - a) * t;
let uid = 0;

// ---------- shared parts
function mouth(cx, cy, p, o = {}) {
  const w = p.w * (o.s || 1), h = Math.max(0, p.h * (o.s || 1)), id = 'm' + (uid++), sm = (p.smile ?? .5);
  if (h < 5) {
    const c = 16 * sm;
    return `<path d="M ${cx - w / 2} ${cy - c * .5} Q ${cx} ${cy + c * 1.3} ${cx + w / 2} ${cy - c * .5}" fill="none" stroke="${OL}" stroke-width="9" stroke-linecap="round"/>`;
  }
  const up = h * .28, dn = h * 1.02, L = cx - w / 2, Rr = cx + w / 2, y0 = cy - 6 * sm;
  const d = `M ${L} ${y0} C ${cx - w * .32} ${cy - up} ${cx + w * .32} ${cy - up} ${Rr} ${y0} C ${cx + w * .46} ${cy + dn} ${cx - w * .46} ${cy + dn} ${L} ${y0} Z`;
  const th = Math.min(h * .36, 20) * (p.teeth ?? 1);
  return `<clipPath id="${id}"><path d="${d}"/></clipPath>
    <path d="${d}" fill="#4a0f17"/>
    <g clip-path="url(#${id})">
      <ellipse cx="${cx}" cy="${cy + h * .92 - (p.tongue || 0) * h * .35}" rx="${w * .30}" ry="${h * .38}" fill="#d8596a"/>
      <rect x="${cx - w * .5}" y="${cy - up - 12}" width="${w}" height="${up + 6 + th}" rx="7" fill="#fff"/>
      ${p.bot ? `<rect x="${cx - w * .4}" y="${cy + h * .62}" width="${w * .8}" height="${h * .6}" rx="7" fill="#f1f1f4"/>` : ''}
    </g>
    <path d="${d}" fill="none" stroke="${OL}" stroke-width="8" stroke-linejoin="round"/>`;
}
function eye(cx, cy, rx, ry, p, col, lid, o = {}) {
  const id = 'e' + (uid++), b = Math.max(p.blink, o.lid || 0), ix = cx + p.lx * rx * .32, iy = cy + p.ly * ry * .30;
  const ly = cy - ry - 4 + b * (2 * ry + 8);
  if (b > .93) return `<path d="M ${cx - rx} ${cy + 8} Q ${cx} ${cy + 24} ${cx + rx} ${cy + 8}" fill="none" stroke="${OL}" stroke-width="9" stroke-linecap="round"/>`;
  return `<clipPath id="${id}"><ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}"/></clipPath>
    <ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="#fff"/>
    <g clip-path="url(#${id})">
      <ellipse cx="${cx}" cy="${cy - ry * .85}" rx="${rx * 1.2}" ry="${ry * .5}" fill="#c9ced8" opacity=".7"/>
      <circle cx="${ix}" cy="${iy}" r="${ry * .50}" fill="${col}"/><circle cx="${ix}" cy="${iy}" r="${ry * .27}" fill="#09090b"/>
      <circle cx="${ix + ry * .17}" cy="${iy - ry * .19}" r="${ry * .14}" fill="#fff"/><circle cx="${ix - ry * .18}" cy="${iy + ry * .2}" r="${ry * .07}" fill="#fff" opacity=".8"/>
      <rect x="${cx - rx - 6}" y="${cy - 3 * ry}" width="${2 * rx + 12}" height="${ly - cy + 3 * ry}" fill="${lid}"/>
      <path d="M ${cx - rx - 6} ${ly} H ${cx + rx + 6}" stroke="${OL}" stroke-width="8"/>
    </g>
    <ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="none" stroke="${OL}" stroke-width="7"/>`;
}
const S = (d, fill, sw = 9, extra = '') => `<path d="${d}" fill="${fill}" stroke="${OL}" stroke-width="${sw}" stroke-linejoin="round" stroke-linecap="round" ${extra}/>`;

// ---------- 1. Captain: original pirate captain mascot
function captain(p) {
  const j = p.h * .42, m = p.h * .10, skin = '#dc9a70', sk2 = '#b8734c', bd = '#cfd4dc', bd2 = '#98a0ad', bd3 = '#eceff4';
  const br = p.brow * 16;
  const arm = `<g transform="translate(0 ${(1 - p.arm) * 420}) rotate(${(1 - p.arm) * 30 + p.wig * 5} 690 800)">
     ${S('M 600 840 L 628 560 Q 680 535 732 560 L 770 840 Z', '#1b1d23')}
     <path d="M 640 580 L 622 830" stroke="#30333c" stroke-width="16"/>
     ${S('M 612 575 Q 680 540 750 575 L 744 510 Q 680 480 618 510 Z', '#c3c8d1')}
     <path d="M 625 530 Q 680 502 737 530" stroke="#f3f5f8" stroke-width="7" fill="none"/>
     ${S('M 655 492 Q 680 480 706 492 L 700 452 Q 680 445 661 452 Z', '#6b7280')}
     <path d="M 680 452 C 680 400 735 395 735 340 C 735 285 655 275 645 330" fill="none" stroke="${OL}" stroke-width="42" stroke-linecap="round"/>
     <path d="M 680 455 C 680 400 735 395 735 340 C 735 285 655 275 645 330" fill="none" stroke="#dfe3ea" stroke-width="24" stroke-linecap="round"/>
     <path d="M 688 425 C 700 395 742 385 741 340" fill="none" stroke="#8d95a3" stroke-width="7" stroke-linecap="round"/></g>`;
  const body = `${S('M 60 840 C 62 705 130 655 240 622 L 510 622 C 620 655 690 705 692 840 Z', '#1b1d23', 11)}
     <path d="M 300 640 L 375 840 L 450 640 Z" fill="#e9ecf1" stroke="${OL}" stroke-width="9"/>
     <path d="M 338 740 h 74 M 350 785 h 50" stroke="#aeb5c0" stroke-width="7"/>
     ${S('M 232 600 L 180 660 L 300 840 L 352 840 L 290 640 Z', '#2b2e37')} ${S('M 518 600 L 570 660 L 450 840 L 398 840 L 460 640 Z', '#2b2e37')}
     <path d="M 205 665 L 312 826 M 545 665 L 438 826" stroke="#c3c8d1" stroke-width="7"/>
     ${[[70, 1], [580, 1]].map(([x]) => `<g>${S(`M ${x} 700 Q ${x + 50} 640 ${x + 108} 672 L ${x + 104} 712 Q ${x + 50} 690 ${x + 6} 736 Z`, '#c3c8d1', 8)}
       ${[0, 1, 2, 3, 4].map(i => `<path d="M ${x + 12 + i * 21} ${724 - (i < 2 ? i * 12 : 14)} v 40" stroke="${OL}" stroke-width="17" stroke-linecap="round"/><path d="M ${x + 12 + i * 21} ${724 - (i < 2 ? i * 12 : 14)} v 38" stroke="#dfe3ea" stroke-width="9" stroke-linecap="round"/>`).join('')}</g>`).join('')}`;
  const head = `
     ${S('M 214 330 C 176 312 172 392 216 400 Z', skin)} ${S('M 536 330 C 574 312 578 392 534 400 Z', skin)}
     <circle cx="192" cy="418" r="15" fill="none" stroke="${OL}" stroke-width="15"/><circle cx="192" cy="418" r="15" fill="none" stroke="#e6eaf0" stroke-width="7"/>
     ${S(`M 210 372 C 178 420 176 500 196 556 C 206 590 220 600 236 ${606 + j * .5} C 248 ${640 + j * .7} 276 ${650 + j * .8} 296 ${644 + j * .9} C 316 ${690 + j} 350 ${716 + j} 375 ${730 + j} C 400 ${716 + j} 434 ${690 + j} 454 ${644 + j * .9} C 474 ${650 + j * .8} 502 ${640 + j * .7} 514 ${606 + j * .5} C 530 600 544 590 554 556 C 574 500 572 420 540 372 Z`, bd, 11)}
     <path d="M 486 440 C 540 470 540 560 500 606 C 470 650 440 660 400 ${704 + j} C 440 ${690 + j} 454 ${644 + j * .9} 474 ${650 + j * .8} C 502 640 520 600 554 556 C 574 500 570 430 545 392 Z" fill="${bd2}" opacity=".75"/>
     <path d="M 236 470 C 232 530 250 570 268 596 M 300 ${560 + j} C 306 ${610 + j} 322 ${650 + j} 344 ${676 + j} M 450 ${560 + j} C 446 ${600 + j} 434 ${630 + j} 416 ${656 + j} M 375 ${590 + j} V ${680 + j} M 512 470 C 516 520 508 556 494 584" stroke="${bd2}" stroke-width="8" stroke-linecap="round" fill="none"/>
     <path d="M 214 470 C 212 510 220 545 232 566 M 336 ${566 + j} C 340 ${600 + j} 346 ${625 + j} 356 ${642 + j}" stroke="${bd3}" stroke-width="7" stroke-linecap="round" fill="none"/>
     ${S('M 226 250 C 222 340 222 392 252 430 C 290 458 460 458 498 430 C 528 392 528 340 524 250 Z', skin)}
     <path d="M 470 250 C 482 340 470 400 440 446 C 470 446 490 440 498 430 C 526 392 526 340 522 254 Z" fill="${sk2}" opacity=".55"/>
     <ellipse cx="272" cy="396" rx="30" ry="18" fill="#e4694f" opacity=".38"/><ellipse cx="478" cy="396" rx="30" ry="18" fill="#e4694f" opacity=".38"/>
     ${eye(308, 328, 37, 41, p, '#5f86ab', skin, { lid: .16 })} ${eye(442, 328, 37, 41, p, '#5f86ab', skin, { lid: .16 })}
     <path d="M 262 372 q -16 6 -24 18 M 488 372 q 16 6 24 18" stroke="${sk2}" stroke-width="6" fill="none" stroke-linecap="round"/>
     ${S(`M 246 ${282 - br} C 262 ${244 - br} 330 ${248 - br} 352 ${286 - br * .5} C 340 ${300 - br * .5} 322 ${290 - br} 300 ${290 - br} C 280 ${290 - br} 262 ${306 - br} 246 ${282 - br} Z`, bd3, 8)}
     ${S(`M 504 ${282 - br} C 488 ${244 - br} 420 ${248 - br} 398 ${286 - br * .5} C 410 ${300 - br * .5} 428 ${290 - br} 450 ${290 - br} C 470 ${290 - br} 488 ${306 - br} 504 ${282 - br} Z`, bd3, 8)}
     ${mouth(375, 492, { ...p, w: p.w * .95 }, {})}
     ${S(`M 375 ${440 - m} C 340 ${412 - m} 270 ${432 - m} 236 ${486 - m} C 222 ${508 - m} 196 ${506 - m} 186 ${490 - m} C 192 ${540 - m} 262 ${540 - m} 300 ${512 - m} C 330 ${492 - m} 356 ${488 - m} 375 ${474 - m} C 394 ${488 - m} 420 ${492 - m} 450 ${512 - m} C 488 ${540 - m} 558 ${540 - m} 564 ${490 - m} C 554 ${506 - m} 528 ${508 - m} 514 ${486 - m} C 480 ${432 - m} 410 ${412 - m} 375 ${440 - m} Z`, bd3, 9)}
     <path d="M 350 ${450 - m} C 316 ${444 - m} 280 ${462 - m} 256 ${496 - m} M 400 ${450 - m} C 434 ${444 - m} 470 ${462 - m} 494 ${496 - m}" stroke="${bd2}" stroke-width="7" fill="none" stroke-linecap="round"/>
     ${S('M 352 352 C 326 396 322 440 350 442 C 362 450 390 450 400 442 C 428 440 424 396 398 352', '#e08a63', 8)}
     <path d="M 345 412 q 6 -26 16 -34" stroke="#f5bb97" stroke-width="9" fill="none" stroke-linecap="round"/>
     ${S('M 232 236 C 216 110 290 50 375 46 C 460 50 534 110 518 236 Z', '#16171b', 11)}
     ${S('M 74 214 C 96 128 178 96 262 128 C 300 142 340 150 375 128 C 410 150 450 142 488 128 C 572 96 654 128 676 214 C 688 262 640 282 602 262 C 540 226 460 214 375 226 C 290 214 210 226 148 262 C 110 282 62 262 74 214 Z', '#23252c', 11)}
     <path d="M 92 222 C 112 150 182 122 256 150 C 300 166 344 172 375 154 C 406 172 450 166 494 150 C 568 122 638 150 658 222" fill="none" stroke="#d5dae2" stroke-width="10" stroke-linecap="round"/>
     <g transform="rotate(-18 375 192)"><ellipse cx="375" cy="190" rx="46" ry="28" fill="#9a5630" stroke="${OL}" stroke-width="8"/><path d="M 352 186 h 46 M 362 178 v 17 M 375 177 v 18 M 388 178 v 17" stroke="#fff" stroke-width="5" stroke-linecap="round"/></g>`;
  return { body, head, arm };
}

// ---------- 2. Regular guy
function guy(p) {
  const j = p.h * .30, skin = '#c98e62', sk2 = '#a36c44', hair = '#2a1b14', br = p.brow * 18;
  const curls = [[236, 214, 40], [262, 170, 46], [306, 136, 50], [360, 118, 52], [416, 122, 50], [466, 146, 48], [504, 186, 44], [516, 224, 32], [300, 186, 44], [352, 172, 48], [408, 172, 48], [458, 192, 42], [262, 222, 30]];
  const arm = `<g transform="translate(0 ${(1 - p.arm) * 430}) rotate(${(1 - p.arm) * 26 + p.wig * 6} 680 800)">
     ${S('M 600 850 L 630 600 Q 684 575 738 600 L 772 850 Z', '#1d1f25')} ${S('M 618 618 Q 684 584 750 618 L 744 572 Q 684 542 624 572 Z', '#3a3e49')}
     ${S('M 658 560 L 652 330 C 652 296 704 296 706 330 L 708 470 Z', skin)}
     ${S('M 628 480 C 626 440 660 440 700 446 C 742 446 760 470 756 508 C 752 556 734 572 690 572 C 640 572 628 540 628 480 Z', skin)}
     <path d="M 706 456 q 6 34 -2 56 M 732 464 q 6 28 -2 48" stroke="${OL}" stroke-width="7" fill="none" stroke-linecap="round"/>
     ${S('M 634 500 C 622 470 654 462 676 484 C 704 508 702 530 676 530 C 654 530 640 520 634 500 Z', skin, 8)}
     <path d="M 666 322 q 12 -10 24 0" stroke="#e9c3a2" stroke-width="8" fill="none" stroke-linecap="round"/></g>`;
  const body = `${S('M 196 650 C 176 540 256 486 375 486 C 494 486 574 540 554 650 Z', '#2b2e36', 11)}
     ${S('M 318 470 L 318 640 L 432 640 L 432 470 Z', sk2)}
     ${S('M 66 850 C 66 712 140 664 246 628 C 290 676 460 676 504 628 C 610 664 684 712 684 850 Z', '#1d1f25', 11)}
     <path d="M 104 850 C 106 760 140 716 190 690" stroke="#383c47" stroke-width="14" fill="none" stroke-linecap="round"/>
     ${S('M 246 628 C 226 598 238 574 262 560 C 280 620 320 654 375 662 C 430 654 470 620 488 560 C 512 574 524 598 504 628 C 470 690 420 708 375 712 C 330 708 280 690 246 628 Z', '#3a3e49', 10)}
     <path d="M 318 690 C 312 730 320 760 314 790 M 432 690 C 438 726 430 752 438 776" stroke="${OL}" stroke-width="17" fill="none" stroke-linecap="round"/><path d="M 318 690 C 312 730 320 760 314 790 M 432 690 C 438 726 430 752 438 776" stroke="#d5dae2" stroke-width="9" fill="none" stroke-linecap="round"/>`;
  const face = `M 232 290 C 226 180 524 180 518 290 L 516 392 C 512 ${476 + j * .6} 450 ${548 + j} 375 ${548 + j} C 300 ${548 + j} 238 ${476 + j * .6} 234 392 Z`;
  const id = 'f' + (uid++);
  const head = `
     ${S('M 236 322 C 186 300 186 408 240 408 Z', skin)} ${S('M 514 322 C 564 300 564 408 510 408 Z', skin)}
     <path d="M 220 344 q -12 20 6 40 M 530 344 q 12 20 -6 40" stroke="${sk2}" stroke-width="7" fill="none" stroke-linecap="round"/>
     ${S(face, skin, 11)}
     <clipPath id="${id}"><path d="${face}"/></clipPath>
     <g clip-path="url(#${id})">
       <path d="M 470 180 C 500 330 480 440 410 ${560 + j} L 560 600 L 560 180 Z" fill="${sk2}" opacity=".55"/>
       <path d="M 228 390 C 262 408 286 424 306 434 C 340 416 410 416 444 434 C 470 424 492 408 522 390 L 530 620 L 220 620 Z" fill="#3a2418" opacity=".34"/>
       <path d="M 226 200 L 256 200 C 250 270 254 320 246 372 L 226 372 Z M 524 200 L 494 200 C 500 270 496 320 504 372 L 524 372 Z" fill="${hair}" opacity=".82"/>
       <ellipse cx="282" cy="402" rx="28" ry="15" fill="#e2795c" opacity=".30"/><ellipse cx="468" cy="402" rx="28" ry="15" fill="#e2795c" opacity=".30"/>
     </g>
     ${curls.map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${hair}" stroke="${OL}" stroke-width="20"/>`).join('')}
     ${curls.map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${hair}"/>`).join('')}
     ${curls.map(([x, y, r]) => `<path d="M ${x - r * .55} ${y + r * .05} A ${r * .6} ${r * .6} 0 0 1 ${x + r * .3} ${y - r * .5}" stroke="#5b3e2e" stroke-width="8" fill="none" stroke-linecap="round"/>`).join('')}
     ${eye(309, 338, 38, 43, p, '#6b4423', skin, { lid: .12 })} ${eye(441, 338, 38, 43, p, '#6b4423', skin, { lid: .12 })}
     <path d="M 264 ${284 - br} Q 304 ${258 - br} 350 ${278 - br * .7}" stroke="${OL}" stroke-width="23" fill="none" stroke-linecap="round"/><path d="M 264 ${284 - br} Q 304 ${258 - br} 350 ${278 - br * .7}" stroke="${hair}" stroke-width="13" fill="none" stroke-linecap="round"/>
     <path d="M 486 ${284 - br} Q 446 ${258 - br} 400 ${278 - br * .7}" stroke="${OL}" stroke-width="23" fill="none" stroke-linecap="round"/><path d="M 486 ${284 - br} Q 446 ${258 - br} 400 ${278 - br * .7}" stroke="${hair}" stroke-width="13" fill="none" stroke-linecap="round"/>
     <path d="M 366 356 C 356 386 344 402 350 414 C 358 426 392 426 400 414" stroke="${OL}" stroke-width="8" fill="none" stroke-linecap="round"/>
     ${mouth(375, 466, p, {})}
     <path d="M 350 ${528 + j * .9} q 25 8 50 0" stroke="${sk2}" stroke-width="7" fill="none" stroke-linecap="round"/>`;
  return { body, head, arm };
}

// ---------- 3. Bones: skeleton superfan
function bones(p) {
  const j = p.h * .78, bone = '#eef0f4', b2 = '#b5bcc9', br = p.brow * 14, sq = 1 - .82 * p.blink;
  const spike = (x, y, a, s = 1) => `<g transform="translate(${x} ${y}) rotate(${a}) scale(${s})">${S('M -22 10 L 0 -78 L 22 10 Z', '#cfd4dc', 8)}<path d="M 3 -56 L 14 4" stroke="#8d95a3" stroke-width="7" stroke-linecap="round"/></g>`;
  const arm = `<g transform="translate(0 ${(1 - p.arm) * 440}) rotate(${(1 - p.arm) * 26 + p.wig * 7} 690 800)">
     ${S('M 660 850 L 668 610 L 712 610 L 720 850 Z', bone)}
     ${S('M 606 610 C 590 540 596 480 628 462 L 640 300 C 644 262 706 262 710 300 L 716 440 C 768 436 792 470 786 530 C 782 590 764 616 740 624 C 700 636 640 636 606 610 Z', '#23252c', 11)}
     <path d="M 660 312 L 654 470" stroke="#454a57" stroke-width="13" stroke-linecap="round"/>
     <path d="M 612 580 C 660 604 730 604 776 574" stroke="#d5dae2" stroke-width="11" fill="none" stroke-linecap="round"/>
     <text x="692" y="562" font-family="Anton" font-size="84" text-anchor="middle" fill="#e6eaf0" stroke="${OL}" stroke-width="4" paint-order="stroke">#1</text></g>`;
  const body = `${S('M 90 850 C 92 730 160 690 262 664 L 488 664 C 590 690 658 730 660 850 Z', '#1b1d23', 11)}
     ${[560, 602, 644].map(y => S(`M 344 ${y} h 62 q 14 17 0 34 h -62 q -14 -17 0 -34 Z`, bone, 8)).join('')}
     <path d="M 375 700 V 850 M 300 722 C 330 742 420 742 450 722 M 282 772 C 326 796 424 796 468 772" stroke="${bone}" stroke-width="15" fill="none" stroke-linecap="round"/>
     ${spike(98, 700, -42)} ${spike(160, 648, -20, 1.05)} ${spike(228, 634, -4, .9)} ${spike(652, 700, 42)} ${spike(590, 648, 20, 1.05)} ${spike(522, 634, 4, .9)}
     ${S('M 40 790 C 40 680 130 616 268 640 C 300 700 270 770 214 806 C 160 836 70 846 40 790 Z', '#31343e', 11)} ${S('M 710 790 C 710 680 620 616 482 640 C 450 700 480 770 536 806 C 590 836 680 846 710 790 Z', '#31343e', 11)}
     <path d="M 74 760 C 92 700 150 668 226 672 M 676 760 C 658 700 600 668 524 672" stroke="#cfd4dc" stroke-width="13" fill="none" stroke-linecap="round"/>`;
  const socket = (cx, s) => {
    const id = 's' + (uid++), px = cx + p.lx * 16, py = 316 + p.ly * 14;
    return `${S(`M ${cx - 56} ${300 - (s > 0 ? -br * .2 : br)} C ${cx - 52} ${252 - br} ${cx + 52} ${252 - br} ${cx + 56} ${300 - (s > 0 ? br : -br * .2)} C ${cx + 60} 366 ${cx + 30} 380 ${cx} 380 C ${cx - 30} 380 ${cx - 60} 366 ${cx - 56} ${300 - (s > 0 ? -br * .2 : br)} Z`, '#101115', 9)}
      <g transform="translate(${px} ${py}) scale(1 ${sq})"><circle r="36" fill="#cfe0ff" opacity=".18"/><circle r="25" fill="#dbe7ff" opacity=".45"/><circle r="17" fill="#fff"/></g>`;
  };
  const tooth = (x, y, w, h) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="9" fill="#fbfcfe" stroke="${OL}" stroke-width="7"/>`;
  const head = `
     ${S(`M 262 ${430 + j * .25} C 262 ${500 + j} 286 ${566 + j} 330 ${578 + j} C 360 ${586 + j} 390 ${586 + j} 420 ${578 + j} C 464 ${566 + j} 488 ${500 + j} 488 ${430 + j * .25} L 452 ${474 + j} L 298 ${474 + j} Z`, bone, 11)}
     <path d="M 474 ${470 + j} C 468 ${530 + j} 446 ${560 + j} 410 ${572 + j} C 456 ${566 + j} 482 ${510 + j} 484 ${450 + j * .4} Z" fill="${b2}" opacity=".8"/>
     ${j > 3 ? `<path d="M 290 452 L 460 452 L 452 ${492 + j} L 298 ${492 + j} Z" fill="#2a0a10"/><ellipse cx="375" cy="${494 + j}" rx="52" ry="${Math.min(26, 8 + j * .4)}" fill="#c24d5e"/>` : ''}
     ${[0, 1, 2, 3, 4].map(i => tooth(303 + i * 29, 478 + j, 28, 34)).join('')}
     <path d="M 296 ${512 + j} Q 375 ${526 + j} 454 ${512 + j}" stroke="${OL}" stroke-width="7" fill="none"/>
     ${[[236, 178, -50, .8], [272, 132, -28, 1.05], [322, 104, -12, 1.35], [375, 96, 0, 1.6], [428, 104, 12, 1.35], [478, 132, 28, 1.05], [514, 178, 50, .8]].map(([x, y, a, s]) => `<g transform="translate(${x} ${y}) rotate(${a + p.wig * 2}) scale(${s})">${S('M -30 34 Q -16 -30 0 -62 Q 16 -30 30 34 Z', '#1b1d23', 8)}<path d="M -8 -30 Q -3 -48 0 -58 Q 3 -48 8 -30 Q 0 -22 -8 -30 Z" fill="#dfe3ea"/></g>`).join('')}
     ${S('M 222 320 C 200 170 296 112 375 112 C 454 112 550 170 528 320 C 526 362 508 380 504 408 C 502 440 484 456 456 458 L 294 458 C 266 456 248 440 246 408 C 242 380 224 362 222 320 Z', bone, 11)}
     <path d="M 470 140 C 520 200 516 300 498 350 C 486 384 480 410 462 452 C 486 450 502 436 504 408 C 508 380 526 362 528 320 C 540 230 510 166 470 140 Z" fill="${b2}" opacity=".85"/>
     <path d="M 262 220 C 276 180 306 158 336 150" stroke="#fff" stroke-width="15" fill="none" stroke-linecap="round"/>
     <path d="M 430 150 l 14 26 l -16 14 l 18 24" stroke="${OL}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
     ${socket(303, -1)} ${socket(447, 1)}
     <path d="M 262 408 q 20 16 44 10 M 488 408 q -20 16 -44 10" stroke="${b2}" stroke-width="9" fill="none" stroke-linecap="round"/>
     ${S('M 375 372 C 360 384 346 408 352 418 C 360 426 370 418 375 412 C 380 418 390 426 398 418 C 404 408 390 384 375 372 Z', '#101115', 6)}
     ${[0, 1, 2, 3, 4, 5].map(i => tooth(286 + i * 30, 438, 29, 38)).join('')}`;
  return { body, head, arm };
}

const CH = { captain, guy, bones };
function draw(name, p) {

  const c = CH[name](p);
  const sy = 1 + p.sq, sx = 1 - p.sq * .6;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%" viewBox="-10 -30 830 850">
    <g transform="translate(${375 + p.dx * .3} 850) scale(${1 + p.sq * -.25} ${1 + p.sq * .5 + p.breath * .008}) translate(-375 -850)">${c.body}</g>
    <g transform="translate(${p.dx} ${p.dy}) rotate(${p.tilt} 375 600) translate(375 600) scale(${sx} ${sy}) translate(-375 -600)">${c.head}</g>
    ${p.arm > .01 ? c.arm : ''}</svg>`;
}
