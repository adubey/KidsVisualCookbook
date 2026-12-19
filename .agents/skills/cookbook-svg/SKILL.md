---
name: cookbook-svg
description: Draw or refine a single reusable SVG kitchen tool or ingredient for Kids Visual Cookbook. Use for matching the hand-drawn illustration style, designing editable container layers, or placing food inside an existing SVG.
---

# Cookbook SVG

Work on one object at a time. Use [the mixing bowl](../../../assets/tools/bowl.svg) as the starting style reference. Render it alongside the new drawing at the same scale. Keep the source asset empty when trying fillings or actions.

## Draw for a four-year-old

- Start with the silhouette and the feature that identifies the object, such as a wide opening or a spoon's long handle. Choose a view that makes the action clear. For an open bowl, the rim looks about a third as tall as it is wide.
- Use sweeping, slightly uneven curves and rounded joins. On a 560-unit canvas, try 7–8 units of deep navy ink (`#213344`) around the silhouette and 4–5 for interior lines. Taper a few strokes by hand. Let the smaller details disappear gracefully at thumbnail size.
- Put the sun at ten o'clock. Catch the upper left edge with warm ivory, deepen the lower right with a cool curved shadow, and let the cast shadow fall to the right. Inside a vessel, shade the left wall under the lip and let light catch the right wall.
- Choose colors that help the child recognize the food or tool. For teal enamel, move from mint `#78ebd4` through teal `#23c6bc` to `#117c89`. A simple painted detail can help the child find the same tool across panels. Keep the working end and any markings clear.
- Use only food, tools and symbols. Exclude people and personal details, including in metadata. Omit visible text unless requested. Pair hot-pan actions with a heat symbol and “Grown-up only” in the recipe layout.

## Compose the SVG

Save a transparent, self-contained SVG with a lowercase hyphenated filename in `assets/tools/` or `assets/ingredients/`. Give it a viewBox, a short title and a visual description. Prefix IDs with the asset name. When inlining multiple copies, give each copy unique IDs and update all local references, including accessibility and metadata references.

For containers, paint the shadow and back first, then empty insertion groups, then the front wall and lip. Use the same curve for the clip boundary and the near rim. Keep the slots in viewBox coordinates and record their IDs, clips and suggested placement in `<metadata>`. Leave an insertion example beside the group.

For layered assets, save a matching Markdown file beside the SVG with a table of insertion groups and their purposes. See [the bowl layer guide](../../../assets/tools/bowl.md) for placement coordinates and an example.

## Reuse the spoons in actions

- Choose the [1 tsp](../../../assets/tools/teaspoon.md) or [1 tbsp](../../../assets/tools/tablespoon.md) drawing by the recipe amount. Preserve the size marking and proportions. Keep the printed handle readable in both views. Show a level scoop first. For pouring, turn the spoon and remaining contents together, then draw the falling ingredient vertically in the separate pour layer.
- For [stirring](../../../assets/tools/mixing-spoon.md), let the handle cross the back rim and cover part of the scoop with a swirl of the mixture. Keep motion arrows on a removable layer so the same spoon also works in a tool list.

## Review before drawing the next object

Render on white and check transparency. At about 110 pixels wide, can a child pick out the object and see where food goes without a caption? For a vessel, try a level fill and a heap. Check that the near rim stays in front and the contents never spill through the sides. Show the trials together for review. Keep trial artwork outside the asset library. Fold agreed style changes into this guide as the set grows.
