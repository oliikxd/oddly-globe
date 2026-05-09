from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS

def extract_gps(path):
    img = Image.open(path)
    exif = img._getexif()
    if not exif:
        return None

    gps = {}

    for tag, val in exif.items():
        tagname = TAGS.get(tag)
        if tagname == "GPSInfo":
            for t in val:
                subtag = GPSTAGS.get(t)
                gps[subtag] = val[t]

    return gps
