import re, sys, zipfile, xml.etree.ElementTree as ET
N = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
def col(ref):
    n = 0
    for ch in re.match(r"[A-Z]+", ref).group(0):
        n = n * 26 + ord(ch) - 64
    return n - 1
def rows(path, sheet="xl/worksheets/sheet1.xml"):
    with zipfile.ZipFile(path) as z:
        ss = []
        if "xl/sharedStrings.xml" in z.namelist():
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).iter(N + "si"):
                ss.append("".join(t.text or "" for t in si.iter(N + "t")))
        out = []
        for r in ET.fromstring(z.read(sheet)).iter(N + "row"):
            vals = {}
            for c in r.iter(N + "c"):
                v = c.find(N + "v")
                t = c.get("t")
                if t == "inlineStr":
                    val = "".join(x.text or "" for x in c.iter(N + "t"))
                elif v is None:
                    continue
                elif t == "s":
                    val = ss[int(v.text)]
                else:
                    val = v.text
                vals[col(c.get("r"))] = val
            if vals:
                out.append([vals.get(i, "") for i in range(max(vals) + 1)])
        return out
if __name__ == "__main__":
    rs = rows(sys.argv[1])
    for r in rs[: int(sys.argv[2]) if len(sys.argv) > 2 else 12]:
        print(r[:14])
    print(len(rs))
