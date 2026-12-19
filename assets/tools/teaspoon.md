# Teaspoon layers

Use a copy of [teaspoon.svg](teaspoon.svg) for **1 tsp**. Keep the aspect ratio and the hand-lettered handle intact.

| Layer | Purpose |
|---|---|
| `teaspoon-contents` | Food clipped inside the scoop. It turns with the spoon. |
| `teaspoon-pose` | The whole spoon, including the label and contents. Rotate this group to pour. |
| `teaspoon-pour` | Food crossing the lip and falling vertically. This group stays upright. |

## Level measure

Insert this rectangle inside `teaspoon-contents`. The clip trims it to the rim. Change the color and add ingredient details inside the same group.

```svg
<rect width="260" height="144" fill="#fff3d8"/>
```

## Pour into a bowl

In the pouring copy, set `transform="rotate(-34 18 66)"` on `teaspoon-pose`. Use `viewBox="-24 -248 490 450"` and a 490 × 450 canvas. The pivot at (18, 66) keeps the lip in place.

Replace the level rectangle in `teaspoon-contents` with this partial fill.

```svg
<path d="M5 29 Q74 18 102 52 Q115 56 113 109 L5 109Z" fill="#fff3d8"/>
```

Put the following in `teaspoon-pour`. Place the spoon above the [bowl](bowl.svg) and extend the trail of grains until it reaches the mixture. Update the description for the finished scene.

```svg
<path d="M52 43 Q18 43 9 63 Q-5 76 6 84 Q2 98 17 97 Q24 108 30 95
         Q44 91 37 80 Q47 76 44 66 L59 59" fill="#fff3d8" stroke="#9c6341" stroke-width="5"/>
<g fill="#fff3d8" stroke="#9c6341" stroke-width="4">
  <circle cx="5" cy="120" r="6"/><circle cx="28" cy="137" r="8"/>
  <circle cx="6" cy="161" r="6"/><circle cx="34" cy="184" r="7"/>
</g>
```
