"""Export supplied Tuscany and Sicily images without altering the originals.

Requires Pillow and pillow-heif. HEIC files must be decoded with libheif;
macOS sips may silently produce black images for these particular sources.
"""
from pathlib import Path
import json
from PIL import Image, ImageOps, ImageStat
from pillow_heif import register_heif_opener
from italy_content import sources, ALT_ZH

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'docs/assets/images/editorial'

def main():
    register_heif_opener()
    media_path = ROOT/'content/media.json'
    preview_path = ROOT/'content/previews.json'
    media = json.loads(media_path.read_text())
    previews = json.loads(preview_path.read_text())
    OUT.mkdir(parents=True,exist_ok=True)
    exported = sources(ROOT)
    for key,source in exported:
        with Image.open(source) as original:
            oriented = ImageOps.exif_transpose(original).convert('RGB')
            oriented.thumbnail((2560,2560),Image.Resampling.LANCZOS)
            clean = Image.new('RGB',oriented.size)
            clean.paste(oriented)
        if max(ImageStat.Stat(clean).extrema, key=lambda v:v[1])[1] < 10:
            raise ValueError(f'Black image after decoding: {source}')
        filename = f'{key}.jpg'
        clean.save(OUT/filename,quality=88,optimize=True,progressive=True)
        media[key] = {
            'image':filename,'fallback':filename,'width':clean.width,'height':clean.height,
            'alt':ALT_ZH[key], 'source':str(source.relative_to(ROOT)),
            'locator':{'file':source.name},
            'verification':'Project and authorship supplied by user; descriptions visually checked. Source filename order is not travel chronology. Original embedded lettering retained; no date inferred from metadata.'
        }
        variants = []
        for edge,quality in [(360,60),(720,68)]:
            preview=clean.copy(); preview.thumbnail((edge,edge),Image.Resampling.LANCZOS)
            name=f'{key}-preview-{edge}.webp'
            preview.save(OUT/name,quality=quality,method=6)
            if not variants or preview.width != variants[-1]['width']:
                variants.append({'file':name,'width':preview.width,'height':preview.height})
        preview=clean.copy(); preview.thumbnail((720,720),Image.Resampling.LANCZOS)
        fallback=f'{key}-preview.jpg'
        preview.save(OUT/fallback,quality=70,optimize=True,progressive=True)
        previews[f'editorial/{key}']={'sources':variants,'fallback':fallback}
    media_path.write_text(json.dumps(media,ensure_ascii=False,indent=2)+'\n')
    preview_path.write_text(json.dumps(previews,ensure_ascii=False,indent=2)+'\n')
    print(f'Exported {len(exported)} images with previews; EXIF removed, original compositions retained.')

if __name__=='__main__':
    main()
