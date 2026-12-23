"""Generate responsive derivatives of the published walk photographs."""
from pathlib import Path
import subprocess
from PIL import Image
from walks import widths

folder = Path(__file__).resolve().parents[1]/'docs/assets/walks'
for path in sorted(folder.glob('[0-9][0-9][0-9][0-9].webp')):
    with Image.open(path) as original:
        for width in widths(int(path.stem)):
            height = round(original.height*width/original.width)
            photo = original.resize((width,height), Image.Resampling.LANCZOS)
            photo.save(folder/f'{path.stem}-{width}.webp', method=6,
                       quality=76 if path.stem in ('7340','7599','7621','7645') else 71)
subprocess.run(['ffmpeg','-loglevel','error','-y','-ss','1','-i',str(folder/'draw.mp4'),
                '-frames:v','1','-vf','scale=360:-2','-q:v','5',str(folder/'draw.jpg')],check=True)
