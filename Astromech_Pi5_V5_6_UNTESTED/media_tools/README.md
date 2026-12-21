# V5.6 media regeneration

The installed Blender and FreeCAD Python executables were used with the Text-to-CAD-generated STEP model and retained official/third-party hardware mesh references. All generated intermediate meshes and JPEG frames are local temporary files. Set `PI5_MEDIA_WORK` to a writable scratch location if desired.

1. Run `export.py` using installed FreeCAD Python with the current project folder in its Git checkout. The official Pi and HAT STEP files must be available, along with the locally aligned third-party cooler STEP or retained display meshes in sibling `Hardware_References_LOCAL`. No source files are downloaded by the script.
2. Run `Blender -b -P media_tools/render.py` to render the four clips. Run the script with `-- --repair` to regenerate the close-up frames and two complete overview stills. `-- --io` renders the two IO stills if the local eight plug-head meshes are available.
3. Run `python3 media_tools/encode.py` with installed ffmpeg and Arial fonts to encode videos and covers from the frames, with a four-second print-plate overview at the end of each video.
4. Run `python3 media_tools/gallery.py` to build the fastener montages and IO pictures from the local files.

5. Run `Blender -b -P media_tools/render_accessories.py` after the export step to regenerate the highlighted bonding-placement CAD views.
6. Run `python3 media_tools/guide_stills.py` using the same `PI5_MEDIA_WORK` to refresh the guide stage illustrations. Run `python3 make_technical_guide.py` from the project folder with ReportLab and Pillow installed to regenerate the PDF from the supplied guide images and stage stills. The generator selects its fonts from the local installed fonts.

The underlying third-party geometry and render meshes remain local, and the video output is a visual study. Source credits are in the MakerWorld media gallery. Render motion, illustrative fastener envelopes, cables and SSD/ribbon allowances require physical validation.

To render the current single-color-plate scheme, run installed Blender with `-b -P media_tools/render_single_color_assembly.py` after the mesh export, using the same `PI5_MEDIA_WORK`. The three assembly views use the exact 17 printable parts and approximate the saved slicer swatches.
