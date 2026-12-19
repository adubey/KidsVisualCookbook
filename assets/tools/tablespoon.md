# Tablespoon layers

Use a copy of [tablespoon.svg](tablespoon.svg) for **1 tbsp**. Keep the aspect ratio and the hand-lettered handle intact.

| Layer | Purpose |
|---|---|
| `tablespoon-contents` | Food clipped inside the scoop. It turns with the spoon. |
| `tablespoon-pose` | The whole spoon, including the label and contents. Rotate this group to pour. |
| `tablespoon-pour` | Food crossing the lip and falling vertically. This group stays upright. |

## Level measure

Insert this rectangle inside `tablespoon-contents`. The clip trims it to the rim. Change the color and add ingredient details inside the same group.

```svg
<rect width="260" height="144" fill="#ef8f27"/>
```

## Pour into a bowl

In the pouring copy, set `transform="rotate(-34 18 81)"` on `tablespoon-pose`. Use `viewBox="-24 -275 550 630"` and a 550 × 630 canvas. The pivot at (18, 81) keeps the lip in place.

Replace the level rectangle in `tablespoon-contents` with this partial fill to keep the liquid surface horizontal.

```svg
<path d="M4 -1 L250 165 V190 H4Z" fill="#ef8f27"/>
```

Put the following in `tablespoon-pour`. Place the spoon above the [bowl](bowl.svg) and extend the stream until it reaches the mixture. Update the description for the finished scene.

```svg
<path d="M74 46 Q5 46 7 89 L10 308 C9 324 29 326 28 310 L29 108 Q29 81 80 66"
      fill="#ef8f27" stroke="#984c1c" stroke-width="5" stroke-linecap="round"/>
```
