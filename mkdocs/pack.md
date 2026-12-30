# Pack

This panel contains tools to pack UV Islands in UV Area.

!!! Panel
    ![Pack](img/screen/pack/pack_main_panel.png)

---
### Pack Islands

Pack all Islands using selected [**Pack Engine**](pack.md#pack-engine).

The result of packing, or the reason why it failed, is shown in the Blender status bar.

---
### Margin

Set space between Islands for Pack Islands operation.
If you want to display Margin in UV Editor use **Display UV Borders** operator. 

Margin can be set in pixels or in UV units. Use **Margin in px** option in the [**Pack Engine**](pack.md#pack-engine) panel to switch between them. Both values are kept in sync: Margin in pixels is calculated from the [**Texture Size**](pack.md#texture-size).

!!! Note
    UV-Packer Pack Engine uses its own **Padding** value in conventional units. Not percentages or pixels.

![Pack_Margin](img/gifs/pack_operators/Pack_Margin.gif)

!!! tip
    It's important to have enough space (Margin) between UV Islands to avoid visual artefacts  connected with texture filtering in game engine renders.

    Here are suggested Margin values to use for different size textures:

    - 256 - 2px
    - 512 - 4px
    - 1024 - 8px
    - 2048 - 16px
    - 4096 - 32px
    - 8192 - 64px

---
### Calculate Recommended Margin
Calculates suggested margin based on the image size.

!!! Note
    The button is located to the right of the **Margin** field and is available only in UV Editor.

!!! Properties
    ![Calc Margin](img/screen/pack/calc_margin_op_prop.png)

- **Image Source** - Choose the source for image dimensions.
    - *Custom Image Size* - Use custom width and height.
    - *Active Image in UV Editor* - Use active image in the UV Editor.
- **Custom Width** - Width of the custom image in pixels.
- **Custom Height** - Height of the custom image in pixels.
- **Recommended Margin (Pixels)** - Suggested UV margin based on the image size.
- **Recommended Margin (Units)** - Suggested UV margin in UV units based on the image size.

---
### Arrange Islands

Sort UV Islands: Islands of one part of the model are placed next to each other.

- **Group By** - How Islands are combined into groups.
    - *Mesh Parts* - Islands that are connected in 3D (share vertices) form a group.
    - *3D Proximity* - Islands whose centres are close in 3D form a group.
- **Group Size** - Size of a group, in percent of the model size. Used in *3D Proximity* mode.
- **Selected Only** - Arrange only the selected Islands. The other Islands are not taken into account.
- **Separate Groups** - Every group takes its own rectangle. When disabled, groups may fill the free space of each other (denser).
- **Group Margin** - Additional space between the groups. It is added to [**Margin**](pack.md#margin), which stays the space between the Islands of one group. Displayed in pixels or in units depending on **Margin in px** option.
- **Rotate** - Allow 90 degree rotation of Islands and groups.
- **Scale** - Scale the result to fill the UV Area. When disabled, Islands keep their size, what does not fit goes outside the area.

!!! Note
    Available only for Zen UV Packer Pack Engine.

!!! tip
    Islands with pinned UVs stay in place if [**Lock Pinned Islands**](pack.md#lock-pinned-islands) is enabled.

---
### Select Longest Islands

Select the longest UV Islands. Island rotation is taken into account.

Such Islands can span the entire width of the UV Area and interfere with packing. Select them to cut them into smaller pieces or to place them manually before packing.

- **Tolerance** - How much shorter than the longest Island an Island may be to get selected.

---
### UV Coverage

Calculate Islands UV Coverage and Empty space for active UV map. Increasing UV Coverage value leads to the increasing [Texel Density](texel_density.md) value, this in turn leads to the more efficient UV space usage and you can see more pixels on your model using the same texture.

!!! SubPanel
    ![](img/screen/pack/pack_coverage.png)

![](img/screen/pack/pack_coverage.gif)

#### Get UV Coverage

Get Islands UV Coverage by given settings.


|Options| |
|---|---|
| Generic | The size of each Island is calculated and added to the total value |
| Selected | Show area for selected Islands only |
| Exclude Stacked | Exclude Stacked Islands from calculations |

!!! tip
    To increase UV Coverage value and achieve efficient UV space usage (80-90% of UV Coverage):

    - Cut big Islands into smaller pieces if you have too much empty space. 
    - Upscale small objects on UV map to fill empty space.
    - Downscale UV Islands that are barely visible on the model (e.g. bottom, back parts, etc.). In this case, don't forget to disable **Average Islands Scale** option when packing.

## Pack Engine

!!! Panel
    ![](img/screen/pack/pack_engine.png)

### Supported Pack Engines
Zen UV supports four Pack engines:

- **Blender Pack**
- [**UV Packmaster**](https://uvpackmaster.com)
- [**UV Packer**](https://www.uv-packer.com/)
- **Zen UV Packer** - built-in Zen UV raster packer.

!!! Note
    **Zen UV Packer** requires the [**Zen UV Core Library**](installation.md#zen-uv-core-library) version 3.0.0 or higher.

!!! tip
    If you want to use specific **UV Packmaster Pack Engine** features that are not present in Zen UV interface you can transfer existing settings to UVPackmaster using this **Transfer settings** button.

    ![](img/screen/pack/pack_sync.png)

    Then you can open **UV Packmaster** interface and complete the setup.

!!! Warning
    Due to changes starting with Blender 4.1, the native Pack operator may not perform any action when called from a script. Therefore, a pre-check for action execution has been introduced. If no action was executed, the Pack operator will be called using the Invoke dialog, which unlocks further operation. So, if you see a packing settings window, simply confirm by clicking the **Pack** button.

---
### Pack Engine Preferences

The main preferences of each Pack Engine are placed in Zen UV interface. To use all the preferences please go to the main interface of the engine (UV Packer, UV Packmaster). All the preferences of **Zen UV Packer** are placed in Zen UV interface and described in the [**Zen UV Packer Preferences**](pack.md#zen-uv-packer-preferences) section.

Below listed preferences from all Pack Engines. If you want to obtain information about Specific preferences for some engine, please refer to the documentation of the corresponding engine.

!!! SubPanel
     | Blender|UVPackmaster|UV-Packer|Zen UV Packer| 
     |---|---|---|---|    
     |![](img/screen/pack/pack_engine_blender.png)|![](img/screen/pack/pack_engine_uvpackmaster.png)|![](img/screen/pack/pack_engine_uvpacker.png) |![](img/screen/pack/pack_engine_zenuvpacker.png) |

#### Margin in px

Display [**Margin**](pack.md#margin) in pixels for Pack Islands operation. When disabled, Margin is displayed in UV units.

!!! Note
    Not available for UV-Packer Pack Engine.

#### Texture Size

Texture Size preset, works in pair with [**Margin**](pack.md#margin).

!!! Note
    Not available for UVPackmaster Pack Engine.

#### Average Islands Scale

Average Islands Scale before Pack Islands operation.

![Pack_Average_Scale](img/gifs/pack_operators/Pack_Average_Scale.gif)

#### Rotate Islands

Allow Pack Engine rotate Islands.

![Pack_Rotate_Islands](img/gifs/pack_operators/Pack_Rotate_Islands.gif)

#### Pack Selected Islands

Pack only Selected Islands.

#### Lock Pinned Islands

Keep Islands with pinned UVs in place during Pack. Other Islands are packed around them.

[**Average Islands Scale**](pack.md#average-islands-scale) skips pinned Islands when this option is enabled.

!!! Note
    The option is always enabled and can not be changed:

    - for UV-Packer Pack Engine - pinned Islands are never moved;
    - for Blender and UVPackmaster Pack Engine when packing **Outside Trims**.

#### Scale

Scale Islands to fill the target area (UV Area, Trim, UDIM tile). When disabled, Islands keep their size during Pack.

Use this option disabled if you have already set the [Texel Density](texel_density.md).

!!! Note
    Available only for Blender and Zen UV Packer Pack Engine. UVPackmaster Pack Engine has the same setting inverted - [**Fixed Scale**](pack.md#fixed-scale).

#### Fixed Scale

Do not scale Islands during Pack. Packer will return an error if UV Islands can't fit into the packing box.

!!! Note
    Available only for UVPackmaster Pack Engine.

#### Lock Overlapping

Lock overlapping Islands during Pack. 
UVPackmaster and Zen UV Packer have extra settings:

|Options| |
|---|---|
| Disabled | Overlapping Islands won't be locked |
| Any Part | Islands will be locked together if they overlap by any part |
| Exact | Islands will be locked together if they have the same area and bounding boxes |

!!! Note
    Available only for Blender, UVPackmaster and Zen UV Packer Pack Engine.

!!! Warning
    For Blender Pack Engine **Lock Overlapping** is automatically disabled when **Average Islands Scale** is enabled or when packing **Outside Trims**, since these combinations produce incorrect results.

!!! tip
    It's recommended to use this option if you have [**Stacked**](stack.md) Islands to save [**Stacks**](stack.md) while packing.

#### Packing Mode

A packing mode determines how UV islands are processed on the general level during packing.
More information you can find [**here**.](https://uvpackmaster.com/doc3/blender/3.2.1/30-packing-modes/) 

|Options| |
|---|---|
| Single Tiles | Overlapping Islands won't be locked |
| Tile | Islands will be locked together if they overlap by any part |
| Groups to Tiles | Islands will be locked together if they have the same area and bounding boxes |
| Groups Together | Islands will be locked together if they have the same area and bounding boxes |

!!! Note
    Available only for UVPackmaster Pack Engine.

#### Non - Square Packing

Take into consideration the ratio of the active texture dimensions during packing which enables packing for a non-square texture.

!!! Note
    Available only for UVPackmaster Pack Engine version 4 or higher.

---
#### Pack To

Determines the target destination boundary where UV islands will be organized during a packing operation. 

Instead of forcing all UVs into the default `0–1` UV space, **Pack To** allows you to route islands into specific sub-regions, such as inside or outside Trim Sheet frames, or into a targeted UDIM tile. This is essential for workflows that combine trim sheets with unique UVs, preventing packed geometry from overlapping dedicated trim regions or sending un-trimmed details directly into specific tile spaces.

!!! Note
    Available only for Blender, UVPackmaster and Zen UV Packer Pack Engine.

| ![Pack To Dropdown Menu](img/screen/pack/pack_to_dropdown.png) |
| :---: |
| *Fig. 1. Pack To dropdown menu options* |

- **Pack To** — Target region selector for UV packing operations:
    - **Default** — Standard UV layout packing within the default `0–1` UV space.
    - **Inside Trim** — Restricts UV islands strictly within the boundary of the active Trim.
    - **Outside Trims** — Places UV islands into the remaining space outside active and selected Trim region(s), protecting existing trim assignments from overlaps.
    - **Active UDIM** — Packs islands into the active UDIM image tile or the UDIM grid tile where the 2D Cursor is currently located. Zen UV Packer uses the active tile of the tiled image opened in UV Editor; if there is no tiled image, the first tile (1001) is used.

![Pack_In_Trim](img/screen/pack/pack_in_trim.gif)

---
#### Margin Method

Choose method to process Margin if UV Islands are scaled.

!!! Note
    Available only for Blender Pack Engine.

---
### Zen UV Packer Preferences

Preferences specific to the **Zen UV Packer** Pack Engine.

#### Precision

Determines how the shape of an Island is treated during Pack.

|Options| |
|---|---|
| Shape (use holes) | Use the real Island footprint. Small Islands fill holes in big ones |
| Bounding box | Treat Islands as rectangles |

#### Rotation

Determines how Islands can be rotated during Pack.

|Options| |
|---|---|
| 90 degrees | Allow 90 degree rotation |
| Any Angle | Islands that are not axis-aligned are also turned to their minimal bounding rectangle |
| Orient | Turn the Islands the way chosen in [**Orient**](pack.md#orient) before packing |

!!! Note
    Available only if [**Rotate Islands**](pack.md#rotate-islands) is enabled.

#### Angle Step

Rotation step for *Any Angle* mode. 90 means only the alignment angle is used, this is the best value for most models. Smaller steps are slower and rarely better.

#### Orient

Determines how the Islands are turned before packing in *Orient* mode.

|Options| |
|---|---|
| Axis Aligned | Turn every Island to its minimal bounding rectangle. The packer may still flip it by 90 degrees |
| Axis Aligned Horizontal | Minimal bounding rectangle, the long side along U. Not turned afterwards |
| Axis Aligned Vertical | Minimal bounding rectangle, the long side along V. Not turned afterwards |
| World Orient | Turn every Island so that the world's up (+Z, for flat Islands +Y) points along +V. Not turned afterwards |

#### Further Orient

After *World Orient*, turn every Island on to the nearest axis, so its minimal bounding rectangle becomes axis aligned.

!!! Note
    Available only for *World Orient* mode.

#### Resolution

Raster grid size. Higher is more precise but slower.

#### Extra Passes

Extra attempts to tighten the layout. Each costs about one more packing run.

#### Min Overlap

Share of the smaller Island that must be covered by another Island to lock them together. Low values chain many Islands into one huge Stack.

!!! Note
    Available only if [**Lock Overlapping**](pack.md#lock-overlapping) is set to *Any Part*.

## Excluded System

System for managing Islands excluded from Pack.

!!! Panel
    ![](img/screen/pack/pack_exclude_panel.png)

!!! Note
    Not available for UV-Packer Pack Engine.

### Offset Excluded

Move Islands tagged as Excluded from Packing out of UV Area.

![](img/screen/pack/pack_exluded_offset.gif)

### Tag Excluded

Tag Islands as Excluded from Packing.

![](img/screen/pack/pack_exluded_tag.gif)

### Untag Excluded

Untag Islands tagged as Excluded from Packing.

![](img/screen/pack/pack_exluded_untag.gif)

### Select

Select Islands tagged as Excluded from Packing.

![](img/screen/pack/pack_exluded_select.gif)

### Deselect

Deselect Islands tagged as Excluded from Packing.

![](img/screen/pack/pack_exluded_deselect.gif)

### Hide

Hide Islands tagged as Excluded from Packing.

![](img/screen/pack/pack_exluded_hide.gif)

### Unhide

Unhide Islands tagged as Excluded from Packing.

### Display Excluded

Display Islands tagged as Excluded from Packing.

![](img/screen/pack/pack_exluded_display.gif)

#### Display Excluded Preferences

![Unwrap](img/screen/pack/excluded_prefs.png)

|Options||
|---|---|
|Auto Update Draw | Update Draw cache every time when mesh is changed |
| Excluded Color | Excluded Islands viewport display color |

