# Oven layers

The [oven SVG](oven.svg) opens with the door down and the rack empty. Edit a copy. The rack and its contents stay in the same place in both door positions.

| Layer | Purpose |
|---|---|
| `oven-open` | Drop-down door, hinges and shadow. Shown by default. |
| `oven-closed` | Upright door with a tinted window. Hidden by default. |
| `oven-contents` | Space inside the oven for the built-in tray or a custom baking dish. The oven opening clips this group. |
| `oven-tray` | Optional silver baking tray on the rack. Hidden by default. |
| `oven-food` | Empty group inside the tray. Its front lip covers the base of the food. |

## Switch the door

Show just one door. To close it, add `display="none"` to the **group** with `id="oven-open"` and remove that attribute from the group with `id="oven-closed"`. Reverse those edits to reopen it.

Keep the 560 × 600 canvas for a sequence so the oven stays aligned. For a single closed view, trim the unused space below it with `height="510"` and `viewBox="0 0 560 510"`.

## Load the rack

Remove `display="none"` from `oven-tray` and insert food inside `oven-food`. Use the oven's viewBox coordinates. Place the back row first, around y = 311, and the front row around y = 330. Keep the tops below the handle (y ≥ 235) to show them through the closed window.

For example, this oval marks one spot on the tray.

```svg
<ellipse cx="280" cy="311" rx="36" ry="14" fill="#ffcd68" stroke="#593527" stroke-width="4"/>
```

For a separate baking dish, leave `oven-tray` hidden and insert the dish directly inside `oven-contents`. The front edge of the rack runs from (100, 355) to (460, 355). Update the SVG description to match the door and food.

On a recipe page, pair oven actions with a heat symbol and “Grown-up only”.
