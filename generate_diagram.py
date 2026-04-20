import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial', 'Helvetica', 'DejaVu Sans']

fig, ax = plt.subplots(figsize=(14, 10))
ax.set_xlim(0, 16)
ax.set_ylim(0, 11)
ax.axis('off')
fig.patch.set_facecolor('white')
ax.set_facecolor('white')

BOX_FILL = '#F5F5F5'
PLAYER_FILL = '#D6E8F7'
BOX_EDGE = '#111111'

BOXES = {
    'SprinklerAlarm': dict(cx=3.0, cy=9.2, w=3.2, h=0.65,
        title='Sprinkler + AlarmAudio', attrs=[], fill=BOX_FILL),
    'FireAlarm': dict(cx=8.0, cy=9.0, w=4.0, h=1.8,
        title='FireAlarm',
        attrs=[
            'step: {Intact, OpeningGlass, Ready, Activated}',
            'autoTriggerDelay: 150s',
            'OnAlarmActivated: event (static)',
        ],
        fill=BOX_FILL),
    'NPC': dict(cx=13.5, cy=8.8, w=4.0, h=2.0,
        title='NPC (AiAgent)',
        attrs=[
            'spawnsOnStart: true',
            'state: {Idle, Wander, Panic, Escape}',
            'x2 Panicked: saved by player touch',
            'On alarm: all \u2192 Escape',
        ],
        fill=BOX_FILL),
    'Hazard': dict(cx=2.0, cy=5.5, w=3.6, h=2.0,
        title='Hazard (Fire / Smoke)',
        attrs=[
            'type: {Fire, Smoke}',
            'spreads: false',
            'Player in zone: points deducted',
            'passout if prolonged',
        ],
        fill=BOX_FILL),
    'Player': dict(cx=8.0, cy=5.5, w=4.2, h=2.6,
        title='Player (XR Origin)',
        attrs=[
            'tag: "Player"',
            '[CoughTrigger] cough in smoke, scream in fire',
            '[ProximityMotionBlur] blur near hazards',
            '[HeatIndicator] glows near fire/smoke',
        ],
        fill=PLAYER_FILL),
    'DataTriggers': dict(cx=14.0, cy=5.5, w=3.4, h=1.6,
        title='DataTriggers',
        attrs=[
            'WrongTurn: wrongTurnCount++',
            'Floor: usedElevator',
            'Distance: totalDistanceTraveled',
        ],
        fill=BOX_FILL),
    'TimerManager': dict(cx=2.5, cy=2.0, w=3.6, h=1.6,
        title='TimerManager',
        attrs=[
            'totalTimeTaken: float',
            'starts: on scene load',
            'stops: on GoalTrigger',
        ],
        fill=BOX_FILL),
    'GoalTrigger': dict(cx=8.0, cy=2.0, w=3.6, h=1.6,
        title='GoalTrigger',
        attrs=[
            'tag: "Goal"',
            'stops timer on player enter',
            'triggers save + scene transfer',
        ],
        fill=BOX_FILL),
    'DataLoadSave': dict(cx=13.5, cy=2.5, w=3.8, h=2.8,
        title='DataLoadSave',
        attrs=[
            'timeTakenSec: float',
            'activatedAlarm: bool',
            'usedElevator: bool',
            'wrongTurnCount: int',
            'timeInFireSec / timeInSmokeSec: float',
            'totalDistanceTraveled: float',
            'points: float',
            'SaveEndOfMapStats()',
        ],
        fill=BOX_FILL),
}


def draw_box(b):
    cx, cy, w, h = b['cx'], b['cy'], b['w'], b['h']
    left, right = cx - w / 2, cx + w / 2
    bottom, top = cy - h / 2, cy + h / 2
    attrs = b['attrs']

    rect = mpatches.Rectangle((left, bottom), w, h,
        linewidth=1.2, edgecolor=BOX_EDGE, facecolor=b['fill'], zorder=2)
    ax.add_patch(rect)

    if not attrs:
        ax.text(cx, cy, b['title'], ha='center', va='center',
            fontsize=9.5, fontweight='bold', zorder=3)
        return

    title_h = 0.50
    ax.text(cx, top - title_h / 2, b['title'], ha='center', va='center',
        fontsize=11, fontweight='bold', zorder=3)

    div_y = top - title_h
    ax.plot([left + 0.02, right - 0.02], [div_y, div_y],
        color=BOX_EDGE, linewidth=0.8, zorder=3)

    attr_area = h - title_h
    line_h = attr_area / (len(attrs) + 0.5)
    for i, attr in enumerate(attrs):
        ay = div_y - (i + 0.7) * line_h
        ax.text(left + 0.14, ay, attr, ha='left', va='center',
            fontsize=8.5, zorder=3)


for b in BOXES.values():
    draw_box(b)


def draw_arrow(points, label, dashed=False,
               label_at=0.5, label_dx=0.0, label_dy=0.22):
    color = '#111111'
    lw = 1.2
    ls = '--' if dashed else '-'

    pts = [np.array(p, dtype=float) for p in points]
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]

    ax.plot(xs, ys, color=color, lw=lw, ls=ls, zorder=4, solid_capstyle='butt')

    end = pts[-1]
    prev = pts[-2]
    direction = end - prev
    d = np.linalg.norm(direction)
    unit = direction / d if d > 1e-9 else np.array([1.0, 0.0])
    xytext = end - 0.001 * unit

    ax.annotate('', xy=tuple(end), xytext=tuple(xytext),
        arrowprops=dict(arrowstyle='->', color=color, lw=0, mutation_scale=14),
        zorder=5)

    segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    seg_lens = [np.linalg.norm(b - a) for a, b in segs]
    total = sum(seg_lens)
    target = label_at * total
    cumlen = 0.0
    lx, ly = pts[0]
    for (a, b), slen in zip(segs, seg_lens):
        if cumlen + slen >= target:
            t = (target - cumlen) / slen if slen > 0 else 0.0
            lx, ly = a + t * (b - a)
            break
        cumlen += slen

    ax.text(float(lx) + label_dx, float(ly) + label_dy, label,
        ha='center', va='center', fontsize=8.5, fontstyle='italic',
        bbox=dict(boxstyle='round,pad=0.12', fc='white', ec='none', alpha=0.95),
        zorder=5)


# 1. Player ──touches──> FireAlarm  (straight up)
draw_arrow([(8.0, 6.8), (8.0, 8.1)], 'touches', label_dx=0.38)

# 2. Player ──enters zone──> Hazard  (straight left)
draw_arrow([(5.9, 5.7), (3.8, 5.7)], 'enters zone', label_dy=0.25)

# 3. Player ──touches──> NPC  (right then up then right)
draw_arrow([(10.1, 6.4), (10.3, 6.4), (10.3, 8.5), (11.5, 8.5)],
           'touches', label_at=0.55, label_dx=0.38)

# 4. Player ──enters──> GoalTrigger  (straight down)
draw_arrow([(8.0, 4.2), (8.0, 2.8)], 'enters', label_dx=0.4)

# 5. FireAlarm ──OnAlarmActivated──> NPC  (straight right)
draw_arrow([(10.0, 9.0), (11.5, 9.0)], 'OnAlarmActivated', label_dy=0.25)

# 6. FireAlarm ──activates──> Sprinkler + AlarmAudio  (up, left, down)
draw_arrow([(6.5, 9.9), (6.5, 10.3), (3.0, 10.3), (3.0, 9.53)],
           'activates', label_at=0.5, label_dy=0.22)

# 7. FireAlarm ──auto-triggers (dashed)──> TimerManager  (left, down, right)
draw_arrow([(6.0, 9.0), (5.0, 9.0), (5.0, 2.0), (4.3, 2.0)],
           'auto-triggers', dashed=True,
           label_at=0.48, label_dx=-0.65, label_dy=0.0)

# 8. Hazard ──deducts points + passout──> Player  (straight right)
draw_arrow([(3.8, 5.3), (5.9, 5.3)], 'deducts points + passout', label_dy=-0.28)

# 9. GoalTrigger ──stops──> TimerManager  (straight left)
draw_arrow([(6.2, 2.0), (4.3, 2.0)], 'stops', label_dy=0.25)

# 10. GoalTrigger ──triggers save──> DataLoadSave  (straight right)
draw_arrow([(9.8, 2.0), (11.6, 2.0)], 'triggers save', label_dy=0.25)

# 11. DataTriggers ──feed into──> DataLoadSave  (straight down)
draw_arrow([(14.0, 4.7), (14.0, 3.9)], 'feed into', label_dx=0.5)

plt.tight_layout(pad=0.3)
plt.savefig('domain_diagram_evacuation.pdf', format='pdf',
            bbox_inches='tight', facecolor='white', dpi=300)
plt.savefig('domain_diagram_evacuation.png', format='png',
            bbox_inches='tight', facecolor='white', dpi=300)
print("Saved: domain_diagram_evacuation.pdf  +  domain_diagram_evacuation.png")
