# MD_Free_Hand

QGIS plugin: click a tree in aerial / satellite imagery and get a natural,
hand-traced looking crown outline (irregular points, slight wobble) instead of a
perfect machine-made curve.

## Usage
1. Load an imagery layer (GeoTIFF, XYZ or WMS) and zoom to the trees.
2. Click the **MD_Free_Hand** toolbar button.
3. Click near the middle of a tree: the crown is outlined.
   - Click and drag: draw a circle by hand
   - Right click: delete the crown under the cursor
4. Results go to a **Tree crowns** layer (or the active polygon layer) with an `area_m2` attribute.

## Settings
Plugins > MD_Free_Hand > MD_Free_Hand settings

| Setting | Meaning |
|---|---|
| Search radius | Window around the click, in screen pixels. Slightly bigger than the largest tree |
| Crown size bias | Negative = tighter, positive = looser |
| Hand wobble | 0 = tidy, 10 = loose and shaky |
| Hand-drawn look | Untick to get the old smooth-curve output |

Assign a keyboard shortcut in Settings > Keyboard Shortcuts.

## Install
- From ZIP: Plugins > Manage and Install Plugins > Install from ZIP > `md_free_hand.zip`
- From source: copy the `md_free_hand` folder into your QGIS `plugins` directory.

Requires QGIS 3.22+. Pure numpy (ships with QGIS), no extra packages.

## Release
Push a tag such as `v0.2.1`; the GitHub Action builds `md_free_hand.zip` and attaches it to the release.

## License
GPL-3.0, see [LICENSE](LICENSE).
