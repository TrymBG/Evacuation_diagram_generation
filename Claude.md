CLAUDE.md
Project context
Generate a domain diagram for a master's thesis on VR fire evacuation training.
The diagram shows the key components and their relationships in the main
evacuation scene of a Unity VR application deployed on Meta Quest 3.
Output requirements

Format: PDF (preferred) or high resolution PNG (300 DPI minimum)
White background
Clean academic style suitable for a master's thesis
Must look good printed in black and white
Save as: domain_diagram_evacuation.pdf

Style requirements

White or very light gray fills (#F5F5F5) for boxes
Black or dark gray borders (1px)
Black arrows
One optional light blue accent (#D6E8F7) for the Player box since it is central
Clean sans-serif font (Arial or Helvetica), 10-11pt for attributes, 12pt bold for titles
Dividing line between class name and attributes (UML class diagram style)
No gradients, no shadows, no decorative effects

Diagram content
Draw a UML-style domain diagram with the following components.
Each box has: Title (bold), a horizontal divider line, then key attributes below.
Player (XR Origin)
Central component. Everything connects to or through the player.

tag: "Player"
hands: left/right XR controllers
[CoughTrigger] plays cough sound in smoke, scream sound in fire
[ProximityMotionBlur] blur + vignette effect when near hazards
[HeatIndicator] attached to hand, glows when near fire/smoke
Interacts with: FireAlarm, NPCs, DataTriggers, GoalTrigger

FireAlarm

step: {Intact, OpeningGlass, Ready, Activated}
autoTriggerDelay: 150s (activates if player does not)


OnAlarmActivated: static event



Hazard (Fire / Smoke)

type: {Fire, Smoke}
spreads: false (main simulation)
Player in zone: points deducted, passout if too long
Smoke: triggers CoughTrigger
Fire: triggers scream + ProximityMotionBlur

NPC (AiAgent)

spawnsOnStart: true
state: {Idle, Wander, Panic, Escape}
Panicked NPCs (x2): saved by player touching them
On alarm activated: all NPCs transition to Escape

TimerManager

totalTimeTaken: float
starts: on scene load
stops: when player reaches GoalTrigger

GoalTrigger

tag: "Goal"
On player enter: stops timer, transfers to end scene

DataLoadSave
Collects data from all other managers at end of run.

timeTakenSec: float
activatedAlarm: bool
usedElevator: bool
wrongTurnCount: int
timeInFireSec: float
timeInSmokeSec: float
totalDistanceTraveled: float
points: float


SaveEndOfMapStats(): saves to JSON on device



Relationships (arrows with labels)
Player ──touches──> FireAlarm
Player ──enters zone──> Hazard
Player ──touches──> NPC (saves panicked NPC)
Player ──enters──> GoalTrigger
FireAlarm ──OnAlarmActivated──> NPC (all escape)
FireAlarm ──activates──> Sprinkler + AlarmAudio
FireAlarm ──auto-triggers (dashed)──> TimerManager
Hazard ──deducts points + passout──> Player
GoalTrigger ──stops──> TimerManager
GoalTrigger ──triggers save──> DataLoadSave
DataTriggers (WrongTurn, Floor, Distance) ──feed into──> DataLoadSave
Layout suggestion
Player: center
FireAlarm: top center
Hazard: left
NPC: top right
TimerManager: bottom left
GoalTrigger: bottom center
DataLoadSave: bottom right
Use L-shaped arrows to avoid lines crossing boxes.
Libraries
Use matplotlib with patches and FancyArrowPatch.
Matplotlib gives the most control over academic UML style.
Notes

Keep it simple — this goes in a master's thesis, not a technical spec
Show only the most important attributes, not every field
Arrow labels should be short (1-4 words)
Dashed arrow for the auto-trigger relationship only
Solid arrows for all other relationships
This is a work in progress — more components may be added later