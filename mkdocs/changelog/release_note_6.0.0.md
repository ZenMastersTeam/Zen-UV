# Version 6.0.0

### **General**

- New pack engine: **Zen UV Packer**.
- **Lock Pinned Islands** option for packing.
- Reworked **Auto Seams & Unwrap**: new algorithms, native kernel, **Checker Seams** preview.
- New **Select Longest Islands** operator.
- Trim dimensions in the UV viewport.
- Zen UV Core Library updated to version **3.0.0**.
- Bug fixes and improvements.

### **Zen UV Core Library**

- Zen UV now uses the Zen UV Core Library version **3.0.0**. It contains the **Zen UV Packer** kernel and the **Auto Seams** kernel. Please update the library to use these features.

### **Zen Draw Sys**

- Added the **Checker Seams** 3D display mode: shows the UV checker and seams on an opaque surface in the 3D Viewport.

### **Unwrap Sys**

- **Auto Seams & Unwrap** has been reworked:
  - Added the **Algorithm** option: **Balanced**, **Natural**, **Developable**, **Features**, and **Planarity**.
  - **Hard Surface** and **Organic** modes now select the algorithm and its settings; **Custom** leaves everything to manual setup.
  - Added new settings: **Max Islands**, **Min Island Area %**, **Normal Smoothing**, plus per-algorithm parameters (Island Size, Hide Seams, Fold Weight, Front, Developability, Merge Tolerance, Crease Weight, Seam Threshold, Seam Smoothing, Directions).
  - Algorithm settings are grouped into a collapsible **Settings** panel that shows only the parameters of the selected algorithm.
  - Added the **Checker Seams** toggle to preview the result right in the operator dialog.
  - Seam calculation moved to the native Zen UV library, which makes it much faster on dense meshes.
- **Mark Seams / Sharp by UV Borders** now take into account only selected faces when UV Sync Selection is off.

### **Select System**

- Added the **Select Longest Islands** operator to select islands that can span the entire width of the UV Area and interfere with packing. It is available in the **Pack** panel.
- **Filter Islands by Property**:
  - Added the **Selected Only** option. When disabled, all islands are processed.
  - Added the **Island Max Dimension** property (the longest side of the island regardless of its rotation).
  - Added the **Select Max Group** option to automatically select the group with the largest values.

### **Transform System**

- Added the **Distribute & Sort** operator to the main Transform panel.

### **Trimsheet**

- Added the ability to display trim dimensions in the UV viewport. The **Dimensions** option has three modes: **Off**, **Active**, and **All**. Values are shown in pixels or in UV units depending on the trim size mode.

### **Pack**

- Added the **Zen UV Packer** pack engine, a built-in raster packer:
  - **Precision**: **Shape (use holes)** or **Bounding box**.
  - **Rotation**: **90 degrees**, **Any Angle** with **Angle Step**, or **Orient**.
  - **Resolution** and **Extra Passes** to balance quality and speed.
  - **Scale** to fill the target area (UV Area, trim, UDIM tile) or keep the island size.
- Added the **Arrange Islands** operator (Zen UV Packer engine): sorts islands so that islands of one part of the model are placed next to each other.
- Added the **Lock Pinned Islands** option: islands with pinned UVs stay in place and other islands are packed around them. Supported by the Blender, UVPackmaster, and Zen UV Packer engines.
- **Average Islands Scale** skips pinned islands when **Lock Pinned Islands** is enabled.
- Added the **Scale** option for the **Blender** pack engine. When disabled, islands keep their size during packing.
- **Lock Overlapping** is now automatically disabled for the Blender pack engine when **Average Islands Scale** is enabled or when packing **Outside Trims**, since these combinations produced incorrect results.
- Pack engines are displayed with icons in the engine list.
- Reworked the pack **Margin**: values in pixels and in units are kept in sync.
- Pack results and errors are now reported in the status bar; Blender pack errors show the actual reason.

### **Stack System**

- Improved detection of stacked islands: islands are compared by their UV outline instead of the bounding box.
- **Stack All (Exact)** is available only when the global matching mode is **Exact**.
- **Select Similar** keeps the current selection and shows a message when no similar islands are found.

### **Fixed**

- Fixed **World Orient** turning flipped islands upside down.
- Fixed the **Select Elements By Index** operator working only with the active object; it now handles multi-object selection.
- Fixed **UVPackmaster** packing running in asynchronous mode when launched from the **Pack** panel.
- Fixed an error in **Select Stretched Faces** when an object has no active UV map.
- Fixed an error in **Zen Unwrap** in **Selection** mode in Blender versions below 5.0.
- Fixed a `KeyError` in the **Stack System** when matching UV coordinates.
- Fixed pack changing the selection of objects that do not take part in packing, and the selection of pack-excluded islands.
- Fixed **Blender** pack failing when the active object is not among the packed objects.
- Fixed **Select by Texel Density** and **Select by Size** using outdated data on Redo or when called from a script or hotkey.
- Fixed detection of stacked islands in Texel Density operators.
- Fixed errors in Texel Density operators when an object has no active UV map.
- Fixed errors in **Sticky UV Editor** operators when called from a script or hotkey.
- Fixed an error when moving the first or the last item in the **Trims**, **Trim Tags**, and **TD Presets** lists.
- Fixed **Mark Seams** with Live Unwrap when unwrap is not available in the current context.
