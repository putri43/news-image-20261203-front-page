# Vector scenes for the front page: drawn illustrations, no text in any scene.
# Each function returns an SVG fragment in a 200x110 viewBox, using only the
# front-page palette. Flat fills only, so the PNG compresses small.

INK = "#141210"
PAPER = "#F4EFE4"
CRIMSON = "#B8231E"
COBALT = "#1B4D7A"
GOLD = "#C69128"
EMERALD = "#1E6B45"
SKY = "#DCE8EF"
DUSK = "#2A2E3A"
SEA = "#7FA8C9"


def _svg(inner, bg=PAPER):
    return ('<svg viewBox="0 0 200 110" xmlns="http://www.w3.org/2000/svg">'
            f'<rect width="200" height="110" fill="{bg}"/>{inner}</svg>')


def kim():
    s = (f'<circle cx="168" cy="22" r="14" fill="{GOLD}"/>'
         f'<rect x="0" y="58" width="200" height="52" fill="#C9BFA9"/>'
         # Tianjin skyline
         f'<rect x="12" y="34" width="14" height="40" fill="{INK}"/>'
         f'<rect x="30" y="24" width="12" height="50" fill="{COBALT}"/>'
         f'<rect x="46" y="40" width="16" height="34" fill="{INK}"/>'
         f'<rect x="150" y="30" width="12" height="44" fill="{COBALT}"/>'
         f'<rect x="166" y="42" width="18" height="32" fill="{INK}"/>'
         # port crane
         f'<rect x="120" y="18" width="4" height="56" fill="{CRIMSON}"/>'
         f'<rect x="120" y="18" width="34" height="4" fill="{CRIMSON}"/>'
         f'<line x1="154" y1="22" x2="146" y2="46" stroke="{CRIMSON}" stroke-width="2"/>'
         f'<rect x="142" y="46" width="10" height="8" fill="{GOLD}"/>'
         # train
         f'<rect x="8" y="76" width="184" height="16" fill="{CRIMSON}"/>'
         f'<rect x="8" y="76" width="34" height="16" fill="{INK}"/>'
         '<rect x="14" y="79" width="22" height="6" fill="#DCE8EF"/>'
         '<rect x="52" y="79" width="16" height="6" fill="#DCE8EF"/>'
         '<rect x="76" y="79" width="16" height="6" fill="#DCE8EF"/>'
         '<rect x="100" y="79" width="16" height="6" fill="#DCE8EF"/>'
         '<rect x="124" y="79" width="16" height="6" fill="#DCE8EF"/>'
         '<rect x="148" y="79" width="16" height="6" fill="#DCE8EF"/>'
         '<rect x="172" y="79" width="14" height="6" fill="#DCE8EF"/>'
         '<circle cx="24" cy="95" r="4" fill="#141210"/><circle cx="44" cy="95" r="4" fill="#141210"/>'
         '<circle cx="100" cy="95" r="4" fill="#141210"/><circle cx="160" cy="95" r="4" fill="#141210"/>'
         f'<rect x="0" y="100" width="200" height="4" fill="{INK}"/>')
    return _svg(s, SKY)


def kyiv():
    s = (f'<rect x="0" y="0" width="200" height="110" fill="{DUSK}"/>'
         f'<circle cx="170" cy="20" r="10" fill="{GOLD}"/>'
         # mall building, broken roof
         f'<polygon points="20,104 20,52 60,52 60,44 78,52 96,44 114,52 150,52 150,104" fill="#8A7F6A"/>'
         f'<rect x="28" y="60" width="18" height="12" fill="{GOLD}"/>'
         f'<rect x="52" y="60" width="18" height="12" fill="#DCE8EF"/>'
         f'<rect x="76" y="60" width="18" height="12" fill="{GOLD}"/>'
         f'<rect x="100" y="60" width="18" height="12" fill="#DCE8EF"/>'
         f'<rect x="124" y="60" width="18" height="12" fill="{GOLD}"/>'
         f'<rect x="28" y="78" width="18" height="12" fill="#DCE8EF"/>'
         f'<rect x="52" y="78" width="18" height="12" fill="{GOLD}"/>'
         f'<rect x="76" y="78" width="18" height="12" fill="#DCE8EF"/>'
         f'<rect x="100" y="78" width="18" height="12" fill="{GOLD}"/>'
         f'<rect x="124" y="78" width="18" height="12" fill="#DCE8EF"/>'
         # fire glow on the broken roof
         f'<polygon points="60,46 66,30 74,44 82,28 90,44 96,46" fill="#E8862E"/>'
         f'<polygon points="66,44 70,34 76,44" fill="{CRIMSON}"/>'
         # smoke
         f'<circle cx="74" cy="22" r="9" fill="#9A938A"/>'
         f'<circle cx="86" cy="14" r="11" fill="#9A938A"/>'
         f'<circle cx="98" cy="22" r="8" fill="#9A938A"/>'
         # emergency light bar on the street
         f'<rect x="160" y="96" width="28" height="6" fill="{INK}"/>'
         f'<rect x="164" y="90" width="8" height="6" fill="{CRIMSON}"/>'
         f'<rect x="176" y="90" width="8" height="6" fill="{COBALT}"/>'
         f'<rect x="0" y="104" width="200" height="6" fill="{INK}"/>')
    return _svg(s, DUSK)


def clipper():
    s = (f'<rect x="0" y="0" width="200" height="110" fill="#101623"/>'
         '<circle cx="18" cy="14" r="1.6" fill="#FFFFFF"/><circle cx="52" cy="26" r="1.2" fill="#FFFFFF"/>'
         '<circle cx="120" cy="10" r="1.6" fill="#FFFFFF"/><circle cx="176" cy="34" r="1.2" fill="#FFFFFF"/>'
         '<circle cx="88" cy="18" r="1" fill="#FFFFFF"/><circle cx="150" cy="52" r="1" fill="#FFFFFF"/>'
         '<circle cx="30" cy="48" r="1" fill="#FFFFFF"/><circle cx="196" cy="8" r="1.4" fill="#FFFFFF"/>'
         # dashed trajectory
         '<path d="M -10 96 Q 90 30 210 44" fill="none" stroke="#C69128" stroke-width="2" stroke-dasharray="7 6"/>'
         # Earth arc at the bottom
         f'<circle cx="100" cy="196" r="104" fill="{COBALT}"/>'
         f'<ellipse cx="70" cy="104" rx="26" ry="10" fill="{EMERALD}"/>'
         f'<ellipse cx="132" cy="100" rx="18" ry="8" fill="{EMERALD}"/>'
         f'<ellipse cx="100" cy="96" rx="34" ry="5" fill="#FFFFFF" opacity="0.85"/>'
         f'<ellipse cx="56" cy="98" rx="16" ry="4" fill="#FFFFFF" opacity="0.7"/>'
         # spacecraft: gold body + two solar panels
         f'<rect x="86" y="46" width="28" height="12" fill="{GOLD}"/>'
         f'<rect x="96" y="40" width="8" height="6" fill="{GOLD}"/>'
         f'<rect x="52" y="48" width="32" height="8" fill="#274B73"/>'
         f'<rect x="116" y="48" width="32" height="8" fill="#274B73"/>'
         '<line x1="60" y1="48" x2="60" y2="56" stroke="#DCE8EF" stroke-width="1"/>'
         '<line x1="68" y1="48" x2="68" y2="56" stroke="#DCE8EF" stroke-width="1"/>'
         '<line x1="76" y1="48" x2="76" y2="56" stroke="#DCE8EF" stroke-width="1"/>'
         '<line x1="124" y1="48" x2="124" y2="56" stroke="#DCE8EF" stroke-width="1"/>'
         '<line x1="132" y1="48" x2="132" y2="56" stroke="#DCE8EF" stroke-width="1"/>'
         '<line x1="140" y1="48" x2="140" y2="56" stroke="#DCE8EF" stroke-width="1"/>'
         f'<circle cx="100" cy="52" r="3" fill="{CRIMSON}"/>')
    return _svg(s, "#101623")


def hormuz():
    s = (f'<rect x="0" y="0" width="200" height="110" fill="{SKY}"/>'
         f'<circle cx="172" cy="20" r="12" fill="{GOLD}"/>'
         # sea
         f'<rect x="0" y="66" width="200" height="44" fill="{COBALT}"/>'
         '<path d="M0 74 Q 25 68 50 74 T 100 74 T 150 74 T 200 74" fill="none" stroke="#DCE8EF" stroke-width="2"/>'
         '<path d="M0 86 Q 25 80 50 86 T 100 86 T 150 86 T 200 86" fill="none" stroke="#DCE8EF" stroke-width="2" opacity="0.6"/>'
         # tanker
         f'<rect x="30" y="58" width="120" height="16" fill="{INK}"/>'
         f'<rect x="30" y="52" width="120" height="6" fill="{CRIMSON}"/>'
         f'<rect x="44" y="40" width="18" height="12" fill="#F4EFE4"/>'
         f'<rect x="66" y="40" width="18" height="12" fill="{GOLD}"/>'
         f'<rect x="88" y="40" width="18" height="12" fill="#F4EFE4"/>'
         f'<rect x="110" y="40" width="18" height="12" fill="{EMERALD}"/>'
         f'<rect x="140" y="34" width="10" height="18" fill="#F4EFE4"/>'
         # mine: spiked ball at the bow
         f'<circle cx="164" cy="72" r="7" fill="{INK}"/>'
         '<line x1="164" y1="61" x2="164" y2="83" stroke="#141210" stroke-width="2"/>'
         '<line x1="153" y1="72" x2="175" y2="72" stroke="#141210" stroke-width="2"/>'
         '<line x1="156" y1="64" x2="172" y2="80" stroke="#141210" stroke-width="2"/>'
         '<line x1="172" y1="64" x2="156" y2="80" stroke="#141210" stroke-width="2"/>'
         # flame burst
         f'<polygon points="150,58 156,40 162,54 168,38 174,56 180,58 164,66" fill="#E8862E"/>'
         f'<polygon points="158,56 163,44 168,56" fill="{CRIMSON}"/>'
         f'<circle cx="158" cy="30" r="8" fill="#5A5348"/>'
         f'<circle cx="170" cy="24" r="10" fill="#5A5348"/>')
    return _svg(s, SKY)


def nepal():
    s = (f'<rect x="0" y="0" width="200" height="110" fill="{SKY}"/>'
         f'<circle cx="176" cy="20" r="12" fill="{GOLD}"/>'
         # mountains
         f'<polygon points="0,96 52,18 104,96" fill="#5B6B7A"/>'
         f'<polygon points="52,18 66,40 52,48 40,38" fill="#FFFFFF"/>'
         f'<polygon points="66,96 128,8 190,96" fill="#3E4C5C"/>'
         f'<polygon points="128,8 142,32 128,40 116,30" fill="#FFFFFF"/>'
         f'<polygon points="140,96 178,44 200,96" fill="#5B6B7A"/>'
         # river
         '<path d="M 96 96 Q 104 104 118 100 L 200 100 L 200 110 L 96 110 Z" fill="#7FA8C9"/>'
         # houses + tents at the base
         f'<rect x="14" y="84" width="16" height="12" fill="#F4EFE4"/>'
         f'<polygon points="12,84 22,76 32,84" fill="{CRIMSON}"/>'
         f'<rect x="38" y="86" width="14" height="10" fill="#F4EFE4"/>'
         f'<polygon points="36,86 45,79 54,86" fill="{COBALT}"/>'
         f'<polygon points="60,96 68,84 76,96" fill="#FFFFFF"/>'
         f'<polygon points="78,96 86,84 94,96" fill="#FFFFFF"/>'
         f'<rect x="0" y="96" width="200" height="14" fill="{EMERALD}"/>')
    return _svg(s, SKY)


def india():
    s = (f'<rect x="0" y="0" width="200" height="110" fill="{PAPER}"/>'
         # parliament dome building
         f'<rect x="60" y="46" width="80" height="50" fill="#D8CDB2"/>'
         f'<path d="M 70 46 A 30 26 0 0 1 130 46 Z" fill="{COBALT}"/>'
         f'<rect x="96" y="14" width="8" height="12" fill="{COBALT}"/>'
         f'<circle cx="100" cy="12" r="3" fill="{GOLD}"/>'
         '<rect x="66" y="58" width="8" height="38" fill="#141210"/>'
         '<rect x="80" y="58" width="8" height="38" fill="#141210"/>'
         '<rect x="94" y="58" width="8" height="38" fill="#141210"/>'
         '<rect x="108" y="58" width="8" height="38" fill="#141210"/>'
         '<rect x="122" y="58" width="8" height="38" fill="#141210"/>'
         # hemicycle of seats
         f'<path d="M 20 100 A 80 62 0 0 1 180 100" fill="none" stroke="{INK}" stroke-width="2"/>'
         '<g fill="#B8231E"><rect x="34" y="86" width="8" height="8"/><rect x="52" y="80" width="8" height="8"/>'
         '<rect x="70" y="76" width="8" height="8"/><rect x="88" y="74" width="8" height="8"/></g>'
         '<g fill="#1B4D7A"><rect x="106" y="74" width="8" height="8"/><rect x="124" y="76" width="8" height="8"/>'
         '<rect x="142" y="80" width="8" height="8"/><rect x="160" y="86" width="8" height="8"/></g>'
         '<g fill="#C69128"><rect x="44" y="96" width="8" height="8"/><rect x="66" y="92" width="8" height="8"/>'
         '<rect x="88" y="90" width="8" height="8"/><rect x="110" y="90" width="8" height="8"/>'
         '<rect x="132" y="92" width="8" height="8"/><rect x="152" y="96" width="8" height="8"/></g>'
         # ballot box
         f'<rect x="168" y="88" width="22" height="16" fill="{EMERALD}"/>'
         f'<rect x="174" y="82" width="10" height="6" fill="#F4EFE4"/>')
    return _svg(s)


def shield():
    s = (f'<rect x="0" y="0" width="200" height="110" fill="{PAPER}"/>'
         # two flagpoles
         f'<rect x="30" y="16" width="3" height="70" fill="{INK}"/>'
         f'<rect x="167" y="16" width="3" height="70" fill="{INK}"/>'
         f'<polygon points="33,18 62,26 33,34" fill="{CRIMSON}"/>'
         f'<polygon points="167,18 138,26 167,34" fill="{COBALT}"/>'
         # shield
         f'<path d="M 100 22 L 138 34 L 138 62 Q 138 88 100 100 Q 62 88 62 62 L 62 34 Z" fill="{GOLD}"/>'
         f'<path d="M 100 30 L 130 40 L 130 60 Q 130 80 100 90 Q 70 80 70 60 L 70 40 Z" fill="#F4EFE4"/>'
         # atom inside the shield
         f'<circle cx="100" cy="60" r="6" fill="{CRIMSON}"/>'
         '<ellipse cx="100" cy="60" rx="22" ry="9" fill="none" stroke="#1B4D7A" stroke-width="2"/>'
         '<ellipse cx="100" cy="60" rx="22" ry="9" fill="none" stroke="#1B4D7A" stroke-width="2" transform="rotate(60 100 60)"/>'
         '<ellipse cx="100" cy="60" rx="22" ry="9" fill="none" stroke="#1B4D7A" stroke-width="2" transform="rotate(120 100 60)"/>'
         f'<rect x="0" y="100" width="200" height="10" fill="{EMERALD}"/>')
    return _svg(s)


def boat():
    s = (f'<rect x="0" y="0" width="200" height="110" fill="{SKY}"/>'
         f'<circle cx="170" cy="20" r="12" fill="{GOLD}"/>'
         # sea
         f'<rect x="0" y="62" width="200" height="48" fill="{COBALT}"/>'
         '<path d="M0 70 Q 25 64 50 70 T 100 70 T 150 70 T 200 70" fill="none" stroke="#DCE8EF" stroke-width="2"/>'
         '<path d="M0 84 Q 25 78 50 84 T 100 84 T 150 84 T 200 84" fill="none" stroke="#DCE8EF" stroke-width="2" opacity="0.6"/>'
         '<path d="M0 98 Q 25 92 50 98 T 100 98 T 150 98 T 200 98" fill="none" stroke="#DCE8EF" stroke-width="2" opacity="0.4"/>'
         # pirogue
         f'<path d="M 28 74 L 172 74 L 160 88 L 42 88 Z" fill="#7A5230"/>'
         f'<path d="M 28 74 L 40 88 L 52 88 L 44 74 Z" fill="#5C3D22"/>'
         f'<rect x="60" y="66" width="4" height="10" fill="{INK}"/>'
         f'<rect x="96" y="66" width="4" height="10" fill="{INK}"/>'
         f'<rect x="132" y="66" width="4" height="10" fill="{INK}"/>'
         # people dots in the boat
         '<circle cx="62" cy="62" r="4" fill="#141210"/><circle cx="98" cy="62" r="4" fill="#141210"/>'
         '<circle cx="134" cy="62" r="4" fill="#141210"/>'
         # life ring floating
         f'<circle cx="178" cy="96" r="9" fill="#F4EFE4"/>'
         f'<circle cx="178" cy="96" r="5" fill="{COBALT}"/>'
         f'<rect x="169" y="92" width="4" height="8" fill="{CRIMSON}"/>'
         f'<rect x="183" y="92" width="4" height="8" fill="{CRIMSON}"/>'
         # birds
         '<path d="M 40 26 Q 46 20 52 26 Q 58 20 64 26" fill="none" stroke="#141210" stroke-width="2"/>'
         '<path d="M 84 18 Q 90 12 96 18 Q 102 12 108 18" fill="none" stroke="#141210" stroke-width="2"/>')
    return _svg(s, SKY)


def climate():
    s = (f'<rect x="0" y="0" width="200" height="110" fill="{PAPER}"/>'
         # globe
         f'<circle cx="100" cy="56" r="40" fill="{COBALT}"/>'
         f'<ellipse cx="88" cy="44" rx="14" ry="8" fill="{EMERALD}"/>'
         f'<ellipse cx="114" cy="66" rx="12" ry="7" fill="{EMERALD}"/>'
         f'<ellipse cx="100" cy="80" rx="18" ry="5" fill="{EMERALD}"/>'
         f'<ellipse cx="78" cy="62" rx="8" ry="5" fill="#FFFFFF" opacity="0.8"/>'
         f'<ellipse cx="122" cy="40" rx="10" ry="4" fill="#FFFFFF" opacity="0.8"/>'
         # sun rays
         f'<circle cx="164" cy="22" r="12" fill="{GOLD}"/>'
         '<line x1="164" y1="4" x2="164" y2="0" stroke="#C69128" stroke-width="2"/>'
         '<line x1="180" y1="22" x2="186" y2="22" stroke="#C69128" stroke-width="2"/>'
         '<line x1="152" y1="10" x2="148" y2="6" stroke="#C69128" stroke-width="2"/>'
         '<line x1="176" y1="10" x2="180" y2="6" stroke="#C69128" stroke-width="2"/>'
         # thermometer
         f'<rect x="22" y="14" width="12" height="66" rx="6" fill="#F4EFE4" stroke="{INK}" stroke-width="2"/>'
         f'<rect x="25" y="30" width="6" height="50" fill="{CRIMSON}"/>'
         f'<circle cx="28" cy="86" r="12" fill="{CRIMSON}"/>'
         f'<circle cx="28" cy="86" r="6" fill="#7A0F0C"/>'
         # 2-degree marker line
         f'<line x1="36" y1="34" x2="48" y2="34" stroke="{CRIMSON}" stroke-width="3"/>'
         f'<polygon points="48,34 58,30 58,38" fill="{CRIMSON}"/>'
         f'<rect x="0" y="100" width="200" height="10" fill="{GOLD}"/>')
    return _svg(s)


def chip():
    s = (f'<rect x="0" y="0" width="200" height="110" fill="{PAPER}"/>'
         # capitol dome behind
         f'<rect x="140" y="58" width="48" height="42" fill="#D8CDB2"/>'
         f'<path d="M 146 58 A 18 16 0 0 1 182 58 Z" fill="#D8CDB2"/>'
         f'<rect x="162" y="38" width="4" height="8" fill="#D8CDB2"/>'
         '<rect x="146" y="70" width="6" height="30" fill="#141210"/>'
         '<rect x="158" y="70" width="6" height="30" fill="#141210"/>'
         '<rect x="170" y="70" width="6" height="30" fill="#141210"/>'
         '<rect x="182" y="70" width="6" height="30" fill="#141210"/>'
         # chip
         f'<rect x="24" y="26" width="96" height="66" fill="{INK}"/>'
         f'<rect x="38" y="40" width="68" height="38" fill="{COBALT}"/>'
         '<g stroke="#C69128" stroke-width="3">'
         '<line x1="34" y1="34" x2="14" y2="34"/><line x1="34" y1="46" x2="14" y2="46"/>'
         '<line x1="34" y1="58" x2="14" y2="58"/><line x1="34" y1="70" x2="14" y2="70"/>'
         '<line x1="34" y1="82" x2="14" y2="82"/><line x1="110" y1="34" x2="130" y2="34"/>'
         '<line x1="110" y1="46" x2="130" y2="46"/><line x1="110" y1="58" x2="130" y2="58"/>'
         '<line x1="110" y1="70" x2="130" y2="70"/><line x1="110" y1="82" x2="130" y2="82"/>'
         '<line x1="34" y1="26" x2="34" y2="14"/><line x1="52" y1="26" x2="52" y2="14"/>'
         '<line x1="70" y1="26" x2="70" y2="14"/><line x1="88" y1="26" x2="88" y2="14"/>'
         '<line x1="106" y1="26" x2="106" y2="14"/></g>'
         f'<rect x="56" y="52" width="32" height="14" fill="{GOLD}"/>'
         f'<circle cx="72" cy="59" r="4" fill="{CRIMSON}"/>'
         f'<rect x="0" y="100" width="200" height="10" fill="{COBALT}"/>')
    return _svg(s)


def gaza():
    s = (f'<rect x="0" y="0" width="200" height="110" fill="{SKY}"/>'
         # rain
         '<g stroke="#7FA8C9" stroke-width="2">'
         '<line x1="20" y1="8" x2="14" y2="22"/><line x1="52" y1="4" x2="46" y2="18"/>'
         '<line x1="84" y1="10" x2="78" y2="24"/><line x1="116" y1="6" x2="110" y2="20"/>'
         '<line x1="148" y1="10" x2="142" y2="24"/><line x1="180" y1="6" x2="174" y2="20"/>'
         '<line x1="36" y1="26" x2="30" y2="40"/><line x1="100" y1="28" x2="94" y2="42"/>'
         '<line x1="164" y1="28" x2="158" y2="42"/></g>'
         # tents
         f'<polygon points="14,88 34,58 54,88" fill="#F4EFE4"/>'
         f'<polygon points="34,58 40,66 28,66" fill="{COBALT}"/>'
         f'<polygon points="58,88 78,58 98,88" fill="#F4EFE4"/>'
         f'<polygon points="78,58 84,66 72,66" fill="{CRIMSON}"/>'
         f'<polygon points="102,88 122,58 142,88" fill="#F4EFE4"/>'
         f'<polygon points="122,58 128,66 116,66" fill="{EMERALD}"/>'
         # flood water
         f'<rect x="0" y="88" width="200" height="22" fill="{COBALT}"/>'
         '<path d="M0 94 Q 25 90 50 94 T 100 94 T 150 94 T 200 94" fill="none" stroke="#DCE8EF" stroke-width="2"/>'
         # aid truck
         f'<rect x="150" y="72" width="34" height="16" fill="#F4EFE4"/>'
         f'<rect x="184" y="76" width="12" height="12" fill="{CRIMSON}"/>'
         '<circle cx="160" cy="90" r="4" fill="#141210"/><circle cx="176" cy="90" r="4" fill="#141210"/>'
         '<circle cx="190" cy="90" r="4" fill="#141210"/>')
    return _svg(s, SKY)


def markets():
    s = (f'<rect x="0" y="0" width="200" height="110" fill="{PAPER}"/>'
         # axes
         f'<line x1="16" y1="12" x2="16" y2="96" stroke="{INK}" stroke-width="2"/>'
         f'<line x1="16" y1="96" x2="192" y2="96" stroke="{INK}" stroke-width="2"/>'
         # falling red candles (left)
         '<g fill="#B8231E"><rect x="28" y="30" width="12" height="26"/><rect x="48" y="38" width="12" height="24"/>'
         '<rect x="68" y="48" width="12" height="22"/><rect x="88" y="60" width="12" height="18"/></g>'
         '<g stroke="#B8231E" stroke-width="2"><line x1="34" y1="24" x2="34" y2="62"/><line x1="54" y1="32" x2="54" y2="68"/>'
         '<line x1="74" y1="42" x2="74" y2="76"/><line x1="94" y1="54" x2="94" y2="84"/></g>'
         # rising gold bars (right)
         '<g fill="#C69128"><rect x="118" y="66" width="12" height="30"/><rect x="138" y="56" width="12" height="40"/>'
         '<rect x="158" y="46" width="12" height="50"/><rect x="178" y="36" width="12" height="60"/></g>'
         # big down arrow
         f'<polygon points="104,18 118,18 118,34 130,34 112,54 94,34 106,34" fill="{CRIMSON}"/>'
         # gold coin
         f'<circle cx="150" cy="24" r="13" fill="{GOLD}"/>'
         f'<circle cx="150" cy="24" r="8" fill="none" stroke="#F4EFE4" stroke-width="2"/>')
    return _svg(s)


def sumatra():
    s = (f'<rect x="0" y="0" width="200" height="110" fill="{SKY}"/>'
         # rain
         '<g stroke="#7FA8C9" stroke-width="2">'
         '<line x1="24" y1="6" x2="18" y2="20"/><line x1="60" y1="4" x2="54" y2="18"/>'
         '<line x1="96" y1="8" x2="90" y2="22"/><line x1="132" y1="4" x2="126" y2="18"/>'
         '<line x1="168" y1="8" x2="162" y2="22"/><line x1="186" y1="26" x2="180" y2="40"/></g>'
         # flooded houses: roofs above the water
         f'<rect x="18" y="52" width="34" height="18" fill="#F4EFE4"/>'
         f'<polygon points="14,52 35,38 56,52" fill="{CRIMSON}"/>'
         f'<rect x="66" y="56" width="30" height="14" fill="#F4EFE4"/>'
         f'<polygon points="62,56 81,44 100,56" fill="{COBALT}"/>'
         f'<rect x="110" y="50" width="32" height="20" fill="#F4EFE4"/>'
         f'<polygon points="106,50 126,36 146,50" fill="{EMERALD}"/>'
         # water
         f'<rect x="0" y="70" width="200" height="40" fill="{COBALT}"/>'
         '<path d="M0 78 Q 25 72 50 78 T 100 78 T 150 78 T 200 78" fill="none" stroke="#DCE8EF" stroke-width="2"/>'
         '<path d="M0 92 Q 25 86 50 92 T 100 92 T 150 92 T 200 92" fill="none" stroke="#DCE8EF" stroke-width="2" opacity="0.6"/>'
         # rescue boat
         f'<path d="M 148 84 L 192 84 L 184 94 L 156 94 Z" fill="#E8862E"/>'
         '<circle cx="162" cy="78" r="4" fill="#141210"/><circle cx="176" cy="78" r="4" fill="#141210"/>'
         # bent palm
         f'<path d="M 156 70 Q 150 44 138 36" fill="none" stroke="#7A5230" stroke-width="3"/>'
         f'<path d="M 138 36 Q 128 30 120 36 Q 130 38 138 40" fill="{EMERALD}"/>'
         f'<path d="M 138 36 Q 140 26 150 24 Q 144 32 138 38" fill="{EMERALD}"/>')
    return _svg(s, SKY)


SCENES = {
    "kim": kim, "kyiv": kyiv, "clipper": clipper, "hormuz": hormuz,
    "nepal": nepal, "india": india, "shield": shield, "boat": boat,
    "climate": climate, "chip": chip, "gaza": gaza, "markets": markets,
    "sumatra": sumatra,
}


def scene_svg(key):
    return SCENES[key]()
