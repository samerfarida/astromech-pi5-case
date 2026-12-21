"""Refresh visible archive thumbnails from Bambu's own current-model exports.
All non-thumbnail data, including every G-code entry and its checksum, are byte-preserved.
"""
from pathlib import Path
from zipfile import ZipFile
from PIL import Image
from io import BytesIO
import hashlib,shutil
root=Path(__file__).resolve().parent
for prefix,preview_dir,num in [
 ('Astromech_Pi5_V5_3_H2C','preview_core',2),
 ('Optional_Explorer_H2C','preview_optional',1),
]:
    for stage in ['PREP','SLICED']:
        p=root/f'{prefix}_{stage}_UNTESTED.3mf'
        target=p.with_suffix('.tmp')
        with ZipFile(p) as src,ZipFile(target,'w') as dst:
            replacements={}
            for i in range(1,num+1):
                image=Image.open(root/preview_dir/f'plate_{i}_0.png')
                for name in [f'Metadata/plate_{i}.png',f'Metadata/plate_{i}_small.png',f'Metadata/plate_no_light_{i}.png']:
                    if name not in src.namelist():continue
                    dimensions=Image.open(BytesIO(src.read(name))).size
                    out=BytesIO();image.resize(dimensions,Image.Resampling.LANCZOS).save(out,'PNG');replacements[name]=out.getvalue()
            for entry in src.infolist():
                dst.writestr(entry,replacements.get(entry.filename,src.read(entry.filename)))
        with ZipFile(p) as a,ZipFile(target) as b:
            assert b.testzip() is None
            assert all(a.read(n)==b.read(n) for n in a.namelist() if n not in replacements)
        target.replace(p)
for source,dest in [
 ('preview_core/plate_1_0.png','V5_3_Core_Plate_1_UNTESTED.png'),
 ('preview_core/plate_2_0.png','V5_3_Core_Plate_2_UNTESTED.png'),
 ('preview_optional/plate_1_0.png','V5_3_Optional_Accessory_Plate_UNTESTED.png')
]:shutil.copy2(root/source,root/'MakerWorld_Post_Assets'/dest)
