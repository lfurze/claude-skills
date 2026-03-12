# PPTX Content Extractor (XML Approach)

PPTX files are ZIP archives containing XML, media, and relationships. **Do not use python-pptx** — it misses videos, shape-fill images, SVGs, and background images. Instead, unzip and parse the raw XML directly.

## Step 1: Unzip

```bash
rm -rf /tmp/pptx-unpacked && mkdir -p /tmp/pptx-unpacked
cd /tmp/pptx-unpacked && unzip -o "path/to/presentation.pptx" > /dev/null 2>&1
```

This gives you:
```
ppt/
  presentation.xml        # Slide order (sldIdLst → rId → slide file mapping)
  _rels/presentation.xml.rels  # Maps rIds to slide files
  slides/
    slide1.xml ... slideN.xml   # Slide content (text, shapes, tables)
    _rels/
      slide1.xml.rels ... slideN.xml.rels  # Per-slide media references
  media/
    image1.png, image2.jpeg, image3.svg ...  # All images
    media1.mp4, media2.mp4 ...               # All videos
  notesSlides/
    notesSlide1.xml ...   # Speaker notes
```

## Step 2: Determine Slide Order

The `presentation.xml` `<p:sldIdLst>` lists slides in presentation order. Map each `r:id` to a file via `_rels/presentation.xml.rels`:

```bash
# Quick slide order dump
cat /tmp/pptx-unpacked/ppt/presentation.xml | grep -oP 'r:id="rId\d+"' | while read rid; do
  id=$(echo "$rid" | grep -oP '\d+')
  file=$(grep "Id=\"rId${id}\"" /tmp/pptx-unpacked/ppt/_rels/presentation.xml.rels | grep -oP 'Target="slides/[^"]*"' | cut -d'"' -f2)
  echo "rId${id} → ${file}"
done
```

Or just read both files with the Read tool and map manually.

## Step 3: Extract Content Per Slide

Read each `slideN.xml` with the Read tool. Key XML elements:

### Text
```xml
<a:r><a:rPr lang="en-US" sz="3600" b="1">  <!-- sz = font size in hundredths of a point -->
  <a:solidFill><a:srgbClr val="FFDB00"/></a:solidFill>
  <a:latin typeface="Poppins Bold"/>
</a:rPr><a:t>Text content here</a:t></a:r>
```
- `sz="3600"` = 36pt font
- `b="1"` = bold
- `srgbClr val` = hex colour
- `typeface` = font name

### Images (shape fills)
```xml
<a:blipFill><a:blip r:embed="rId2"/></a:blipFill>
```
The `r:embed` references the slide's `.rels` file → maps to a media file.

**Important:** Images can appear as:
- `<p:pic>` elements (standard pictures)
- `<a:blipFill>` inside `<p:sp>` shapes (shape fills — **python-pptx misses these**)
- `<a:blipFill>` inside `<p:grpSp>` groups (grouped shapes)
- Background fills via `<p:bg><p:bgPr><a:blipFill>`

### Videos
```xml
<p:nvPr><a:videoFile r:link="rId2"/></p:nvPr>
```
- `r:link` references the video in the rels file
- The same shape usually has an `<a:blip r:embed="rIdN"/>` for the poster/thumbnail image
- Duration is in the `<p:timing>` section: `cmd="playFrom(0.0)"` with `dur="57000"` (milliseconds)
- Check for `mute="1"` on `<p:cMediaNode>` elements

### Tables
```xml
<a:tbl>
  <a:tblGrid><a:gridCol w="5018587"/>...</a:tblGrid>
  <a:tr h="943755">
    <a:tc><a:txBody>...<a:t>Cell text</a:t>...</a:txBody></a:tc>
  </a:tr>
</a:tbl>
```

### Background colour
```xml
<p:bg><p:bgPr><a:solidFill><a:srgbClr val="1F222B"/></a:solidFill></p:bgPr></p:bg>
```

### Shape positioning (EMU units)
```xml
<a:xfrm><a:off x="1028700" y="3575864"/><a:ext cx="20742856" cy="5998773"/></a:xfrm>
```
- 1 inch = 914400 EMU. Divide by 914400 × 96 for pixels.
- `off` = position, `ext` = size

## Step 4: Map Media References

For each slide, check its rels file to map `rId` → media file:

```bash
# List all media per slide
for f in /tmp/pptx-unpacked/ppt/slides/_rels/*.rels; do
  slide=$(echo $f | sed 's/.*\///' | sed 's/.xml.rels//')
  images=$(grep -oE 'image[0-9]+\.(png|jpeg|jpg|svg)' "$f" 2>/dev/null | sort -u | tr '\n' ' ')
  videos=$(grep -oE 'media[0-9]+\.mp4' "$f" 2>/dev/null | sort -u | tr '\n' ' ')
  echo "$slide: images=[$images] videos=[$videos]"
done
```

## Step 5: Handle Media for HTML Output

### Images → base64 encode for self-contained HTML
```python
import os, base64
img_dir = '/tmp/pptx-unpacked/ppt/media'
for f in sorted(os.listdir(img_dir)):
    if f.startswith('image'):
        path = os.path.join(img_dir, f)
        ext = f.rsplit('.', 1)[-1]
        mime = {'jpg': 'image/jpeg', 'jpeg': 'image/jpeg', 'png': 'image/png',
                'gif': 'image/gif', 'svg': 'image/svg+xml'}.get(ext, 'image/png')
        with open(path, 'rb') as fh:
            b64 = base64.b64encode(fh.read()).decode()
        print(f'{f}: data:{mime};base64,{b64[:40]}... ({len(b64)//1024}KB)')
```

### Videos → copy to `media/` folder alongside HTML
Videos are too large for base64 embedding. Copy them to a `media/` subdirectory next to the output HTML and reference with relative paths:

```bash
mkdir -p /path/to/output/media
cp /tmp/pptx-unpacked/ppt/media/media*.mp4 /path/to/output/media/
```

Then in HTML:
```html
<video controls poster="data:image/jpeg;base64,..." style="width:90%;height:90%;object-fit:contain;">
  <source src="media/media1.mp4" type="video/mp4">
</video>
```

### Video slide behaviour
- Auto-pause videos when navigating away from their slide
- Use the poster image (from the `<a:blip>` in the same shape) as the thumbnail
- Respect `mute="1"` from `<p:cMediaNode>` — add `muted` attribute to `<video>`
- Add native controls for play/pause/seek

## Speaker Notes

Notes are in `/tmp/pptx-unpacked/ppt/notesSlides/notesSlideN.xml`. The text is in `<a:t>` elements inside the notes text frame. Map notes to slides via the slide rels files.

## Why Not python-pptx

python-pptx (`shape_type == 13`) only finds `<p:pic>` elements. It **completely misses**:
- Videos (`<a:videoFile>` elements)
- Images used as shape fills (`<a:blipFill>` inside `<p:sp>` or `<p:grpSp>`)
- SVG images
- Background images on shapes
- Images inside grouped shapes

In a real-world PPTX, this can mean missing 80%+ of the media. The XML approach catches everything.
