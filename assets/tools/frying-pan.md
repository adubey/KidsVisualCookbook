# Frying pan layers

Work in a copy of [frying-pan.svg](frying-pan.svg). The pan uses an 800 × 416 viewBox. Its cooking surface is centered near (285, 224), to the left of the canvas center.

| Layer | Purpose |
|---|---|
| `frying-pan-contents` | Food resting in the pan. The opening clips the artwork on all sides. |
| `frying-pan-raised` | Taller food or a utensil that crosses the back rim. The front rim still hides the lower edge. |
| `frying-pan-shadow` | Shadow on the work surface. Hide it with `display="none"` when placing the pan on a burner. |

## Place food

Insert artwork inside `frying-pan-contents`. This ellipse marks the approximate flat area available for food. Scale individual portions to fit the recipe.

```svg
<ellipse cx="285" cy="224" rx="196" ry="72" fill="#ffda72"/>
```

## Slide a spatula under a pancake

Put the spatula in `frying-pan-raised`, followed by the pancake in that same group. This draws the pancake over the blade. Keep the raised artwork between x = 40 and x = 532 and within the top of the canvas. Both food layers sit behind `frying-pan-front`.

Update the SVG description for the finished scene. For hot-pan actions, place a heat symbol and a readable “Grown-up only” label beside the pan in the recipe layout.
