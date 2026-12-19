# Wooden mixing spoon layers

The [mixing spoon](mixing-spoon.svg) is already tilted for stirring. The handle, scoop and contents turn together. The arrows can be hidden as a pair.

| Layer | Purpose |
|---|---|
| `mixing-spoon-contents` | Food clipped to the hollow of the spoon. |
| `mixing-spoon-wood` | Tilted spoon and its contents. |
| `mixing-spoon-motion` | Two arrows wrapping around the handle. Set `display="none"` on this group for a still spoon. |

## Put food on the spoon

Place this rectangle inside `mixing-spoon-contents`. The scoop uses local coordinates before the tilt. The clip shapes the fill.

```svg
<rect x="-64" y="345" width="129" height="176" fill="#fff1ba"/>
```

## Stir in the bowl

In a copy of [the bowl](bowl.md), use a 560 × 618 canvas with `viewBox="0 -218 560 618"`. To make space for the handle above the back rim, change the first `V0` in the `bowl-front-cutoff` path to `V-218`.

Copy the spoon's definitions into the scene. Inside `bowl-raised`, wrap both `mixing-spoon-wood` and `mixing-spoon-motion` in one group with `transform="translate(169 -204) scale(.76)"`. Keep the two layers together so the arrows line up with the handle.

Add a curved band of the mixture across the lower end of the spoon after that group to make it look submerged. Update the scene description to match the action.
