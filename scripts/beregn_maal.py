#!/usr/bin/env python3
"""Beregn lokale måltall fra aggregerte, godkjente data. JSON inn, JSON ut."""
import json, math, sys

def hent(d, key):
    val = d.get(key)
    if val is None:
        return None
    if isinstance(val, bool) or not isinstance(val, (int, float)) or not math.isfinite(val) or val < 0:
        raise ValueError(f"{key}: forventer ikke-negativt, endelig tall eller null")
    return val

def andel(teller, nevner):
    if teller is None or nevner is None:
        return None
    if teller > nevner:
        raise ValueError("Teller overstiger nevner; avklar grunnlaget")
    return 100 * teller / nevner if nevner else None

def beregn(d):
    for key in d:
        if key not in KEYS:
            raise ValueError(f"Ukjent felt: {key}")
    f, e = [andel(hent(d, p+"_kjerne_min"), hent(d, p+"_arbeid_min")) for p in ("for", "etter")]
    verdifaktor = andel(hent(d,"flyttet_min"),hent(d,"frigjort_min"))
    if hent(d,"frigjort_min") == 0 and (hent(d,"flyttet_min") or 0) > 0:
        raise ValueError("Flyttet tid kan ikke overstige frigjort tid")
    kf, ke = [andel(hent(d,p+"_uten_omarbeiding"),hent(d,p+"_leveranser")) for p in ("for","etter")]
    adopsjon = andel(hent(d,"ny_metode"),hent(d,"anledninger"))
    t0,t1,vol = [hent(d,k) for k in ("for_min_per_oppgave","etter_min_per_oppgave","sammenlignbart_volum")]
    beregnet = (t0-t1)*vol if None not in (t0,t1,vol) else None
    return {
      "for_kjerne_prosent": f,"etter_kjerne_prosent":e,
      "endring_prosentpoeng": e-f if f is not None and e is not None else None,
      "verdifaktor_prosent":verdifaktor,"for_kvalitet_prosent":kf,
      "etter_kvalitet_prosent":ke,"adopsjon_prosent":adopsjon,
      "beregnet_netto_min":beregnet,
      "merknad":"Null betyr uavklart/udefinert. Beregning beviser ikke representativitet, verdigevinst eller økonomisk effekt."
    }

KEYS = {p+"_"+s for p in ("for","etter") for s in ("kjerne_min","arbeid_min","uten_omarbeiding","leveranser","min_per_oppgave")} | {"flyttet_min","frigjort_min","ny_metode","anledninger","sammenlignbart_volum"}

if __name__ == "__main__":
    try:
        data=json.load(sys.stdin)
        if not isinstance(data,dict): raise ValueError("Forventer JSON-objekt")
        print(json.dumps(beregn(data),ensure_ascii=False,indent=2,allow_nan=False))
    except (ValueError,TypeError,OverflowError) as exc:
        print(f"Ugyldig grunnlag: {exc}",file=sys.stderr)
        sys.exit(2)
