# Lee el kerning (GPOS, PairPos) de un par de letras de una fuente.
from fontTools.ttLib import TTFont

def tabla_kern(fuente):
    gpos = fuente['GPOS'].table
    feats = [fr.Feature for fr in gpos.FeatureList.FeatureRecord if fr.FeatureTag == 'kern']
    indices = sorted({i for f in feats for i in f.LookupListIndex})
    subtablas = []
    for i in indices:
        lk = gpos.LookupList.Lookup[i]
        for st in lk.SubTable:
            if lk.LookupType == 9:
                st = st.ExtSubTable
            if getattr(st, 'LookupType', 2) == 2 or st.__class__.__name__ == 'PairPos':
                subtablas.append(st)
    return subtablas

def kern(fuente, subtablas, a, b):
    for st in subtablas:
        cobertura = st.Coverage.glyphs
        if a not in cobertura:
            continue
        if st.Format == 1:
            ps = st.PairSet[cobertura.index(a)]
            for r in ps.PairValueRecord:
                if r.SecondGlyph == b:
                    v = r.Value1
                    return getattr(v, 'XAdvance', 0) or 0
        elif st.Format == 2:
            c1 = st.ClassDef1.classDefs.get(a, 0)
            c2 = st.ClassDef2.classDefs.get(b, 0)
            r = st.Class1Record[c1].Class2Record[c2]
            v = r.Value1
            x = getattr(v, 'XAdvance', 0) or 0 if v else 0
            if x:
                return x
    return 0

if __name__ == '__main__':
    import sys
    f = TTFont(sys.argv[1]); cm = f.getBestCmap(); st = tabla_kern(f)
    palabra = sys.argv[2]
    for x, y in zip(palabra, palabra[1:]):
        print(x + y, kern(f, st, cm[ord(x)], cm[ord(y)]))
