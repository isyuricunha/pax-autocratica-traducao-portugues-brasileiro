"""Read an exact I2Languages table slice. Emit only the native Workshop mod."""
import csv
import io
import json
import re
import struct
from collections import Counter

class Invalid(ValueError):
    pass

DEPLOY = "Pax Autocratica_Data/data.unity3d/resources.assets/I2Languages.assets"
BUNDLE = "Pax Autocratica_Data/data.unity3d"
MOD = "Mods/Pax-PTBR/"
CSV = MOD+"Languages/Localization.csv"
DESCRIPTOR = MOD+"manifest.json"
HEADER = ["Key", "Português (Brasil)[pt-BR>en-US]"]
LANGS = [('English (United States)','en-US',0),('Chinese','zh',0),('French','fr',0),
         ('Remarks','',1),('German','de',0),('Traditional','zh-TW',0)]
def uint(i):
    return struct.pack("<I", i)

def field(data):
    if isinstance(data, str):
        data = data.encode()
    return uint(len(data))+data+bytes(-len(data)%4)

PREFIX = field('I2Languages')+uint(1)+uint(0)+uint(1)
SUFFIX = uint(1)+uint(1)+uint(0)+uint(6)+b''.join(field(a)+field(b)+uint(c) for a,b,c in LANGS)

def encode(entries):
    out = bytearray(PREFIX+uint(len(entries)))
    for key,kind,values,flags in entries:
        out.extend(field(key)+uint(kind)+uint(6)+b''.join(map(field,values))+field(flags)+uint(0))
    return bytes(out)+SUFFIX

def decode(data, container=False):
    p = len(PREFIX)
    def take(n):
        nonlocal p
        p += n
        if p > len(data):
            raise Invalid("Truncated I2Languages")
        return data[p-n:p]
    def number():
        return int.from_bytes(take(4),'little')
    def value():
        n = number()
        raw = take(n)
        if any(take(-n%4)):
            raise Invalid("Unexpected Unity alignment")
        return raw
    if not data.startswith(PREFIX):
        raise Invalid("Unsupported I2Languages header")
    count = number()
    if not 0 < count <= 500000:
        raise Invalid("Invalid I2 count")
    entries,seen = [],set()
    for _ in range(count):
        key = value().decode()
        kind = number()
        if not key or key in seen or kind not in (0,5,9) or number()!=6:
            raise Invalid(f"Duplicate key or unknown term shape: {key!r}")
        seen.add(key)
        values = [value().decode() for _ in LANGS]
        flags = value()
        if len(flags)!=6 or number()!=0:
            raise Invalid("Unknown flags or variants: "+key)
        entries.append((key,kind,values,flags))
    if take(len(SUFFIX))!=SUFFIX or (not container and p!=len(data)):
        raise Invalid("Language order or table boundary changed")
    if encode(entries)!=data[:p]:
        raise Invalid("I2 byte round-trip failed")
    return entries,p

def import_bundle(path):
    try:
        import UnityPy
    except ImportError as exc:
        raise Invalid("MISSING_DEPENDENCY: UnityPy 1.25.4 required only for Steam import") from exc
    env = UnityPy.load(str(path))
    matches = []
    for obj in env.objects:
        if obj.assets_file.name=="resources.assets" and obj.type.name=="MonoBehaviour" and obj.byte_size>100000:
            raw = obj.get_raw_data()[28:]
            if raw.startswith(PREFIX):
                if str(obj.assets_file.unity_version)!="6000.0.37f1":
                    raise Invalid("Review new Unity serialization version")
                entries,end = decode(raw,True)
                if len(entries)<40000 or not {'Setup/MainMenu_ReturnDesktop','HUD/Roadmap_Title','Setup/MainMenu_NewGame'} <= {r[0] for r in entries}:
                    raise Invalid("Incomplete Pax table")
                matches.append((raw[:end],obj.path_id))
    if len(matches)!=1:
        raise Invalid("Expected one I2Languages in resources.assets")
    return matches[0]

def extract(data):
    entries,_ = decode(data)
    rows, skipped = [], {}
    for i,(key,kind,v,flags) in enumerate(entries):
        idx = next((j for j in (0,1,2,4,5) if v[j].strip()),None)
        if kind or idx is None or re.fullmatch(r'https?://\S+',v[idx].strip()) or key=='Setup/MainMenu_PlaytestGameKey':
            skipped[key] = 'asset' if kind else 'empty' if idx is None else 'technical'
            continue
        if key.strip()!=key or any(c in key for c in '\r\n\x00'):
            raise Invalid("Ambiguous CSV key: "+repr(key))
        rows.append(dict(id="I2Languages#"+key,source_file=DEPLOY,table="I2Languages",key=key,row=i,
                         EN=v[0],source_language=LANGS[idx][1],PTBR="",
                         original_languages={LANGS[j][1] or 'Remarks':v[j] for j in range(1,6) if v[j]}))
    if not rows:
        raise Invalid("No text")
    return rows,dict(unity="6000.0.37f1",tables=["I2Languages"],native_count=len(entries),
                     excluded=skipped,output=[CSV,DESCRIPTOR],sources=dict(Counter(r['source_language'] for r in rows)))

def reference(row):
    return row["EN"] if row["source_language"]=="en-US" else row["original_languages"][row["source_language"]]

TOKEN = re.compile(r'https?://[^\s<>]+|\{[^{}\r\n]*\}|[{}]|</?[a-zA-Z][^<>\n]*>|\\[nrt]|\r\n|\r|\n|\t|%\?|%(?:\d+\$)?[disf]|%\d+|%%|\[(?:i2|p|sprite|key|input)[:=_][^\]]*\]',re.I)

def validate_text(source,target):
    if not isinstance(target,str) or not target.strip() or '\0' in target or '\ufffd' in target:
        raise Invalid("Empty or invalid PTBR")
    target.encode('utf8')
    def tokens(s):
        parts = TOKEN.findall(s)
        return Counter(parts),[v for v in parts if not v.startswith('{')]
    if tokens(source)!=tokens(target):
        raise Invalid("Protected placeholders, markup, links or line breaks changed")
    if re.fullmatch(r'[\d.,%+\- ]+',source) and source!=target:
        raise Invalid("Numeric literal changed")

def build(data,rows):
    source,_ = extract(data)
    lookup = {r["key"]:r for r in rows}
    if len(source)!=len(rows) or len(lookup)!=len(rows):
        raise Invalid("CSV inventory mismatch")
    stream = io.StringIO(newline='')
    writer = csv.writer(stream)
    writer.writerow(HEADER)
    expected = []
    for row in source:
        k = row['key']
        if k not in lookup:
            raise Invalid("Missing "+k)
        value = lookup[k]['PTBR']
        validate_text(reference(row),value)
        expected.append([k,value])
    writer.writerows(expected)
    raw = stream.getvalue().encode()
    if len(raw)>16777216 or list(csv.reader(io.StringIO(raw.decode(),newline=''),strict=True)) != [HEADER]+expected:
        raise Invalid("CSV round-trip failed or exceeds 16 MiB")
    manifest = dict(ModType="localization",SchemaVersion=1,Title="Português (Brasil)",LoadAfter=[])
    return {CSV:raw,DESCRIPTOR:(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n').encode()}

def fixture(count=3):
    return encode([(f"HUD/Test_{i}",0,[f"Example {i} %?",'例','','','',''],bytes(6)) for i in range(count)])
