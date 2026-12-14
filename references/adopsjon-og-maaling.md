# Adopsjonsreise, måling og gevinst

## Adopsjon
| Fase | Veiledning | Tegn |
|---|---|---|
| Komfort | Anerkjenn det som virker; avklar hvorfor endre | Enighet om reelt behov |
| Nysgjerrighet | Vis ett trygt, relevant eksempel | Deltaker vil prøve |
| Prøving | Én metode, støtte og avgrenset pilot | Første gjennomføring |
| Mestring | Gi tilbakemelding og nye relevante forsøk | Kriterier møtt selvstendig på representative oppgaver |
| Flyt | Følg opp over tid og ved avvik | Stabil bruk uten ekstra støtte |
| Forsterkning | Dokumenter, forklar tilbake, vedlikehold | Andre kan bruke metoden |

Avtal et konkret hvis–så-signal: «Når X skjer, starter jeg med Y». To minutters mikrologg: fulgte jeg metoden (ja/delvis/nei)? Hva fungerte? Hva justerer jeg? Ukentlig kort coaching: prøvd, bevis, hindring, neste test. I 30-dagers startfase: uke 1 utgangsmåling og ett forsøk; uke 2–3 gjentakelser og justering; uke 4 evaluering og neste beslutning. Oppfølging videre (f.eks. 30–60 dager) ved behov. Dette er en praktisk plan, ikke en vitenskapelig garanti om vanedanning. Tilpass frekvensen til oppgaven. Ikke drøft psykologiske profiler eller press ansatte. Ved kompetansebehov bruk relevante øvelser og hjelp til mestring, evt. Lær i praksis.

## Målemodell
Avtal nevner, tidsperiode, klassifisering, datakilder, ansvar og sammenlignbare sakstyper før pilot. Merk usikker tid som uavklart. Registrer aktiv tid uten dobbeltelling; ventetid på prosessnivå separat. Hvis tidslogg bare dekker deler av arbeidstiden, rapporter dekning og bruk kjent logget tid, ikke påstå total arbeidstid. Når mulig, beregn også intervall der uavklart tid kunne telle som kjernetid. Bruk samme konvensjon før/etter.

| Mål | Beregning / dokumentasjon |
|---|---|
| Andel kjernetid | 100 × minutter kjerneverdi / sammenlignbare registrerte arbeidsminutter (inkl. uavklart registrert tid) |
| Endring | Etterandel minus førandel i prosentpoeng |
| Frigjort tid | Sammenlignbar før-etter aktiv tid per oppgave × faktisk sammenlignbart volum; inkluder kontroll/etterarbeid, trekk inn ny innsats |
| Faktisk verdiflytting | Dokumenterte frigjorte minutter som faktisk ble brukt på avtalte høyere verdiaktiviteter |
| Verdifaktor | 100 × faktisk verdiflytting / dokumentert frigjort tid, hvis positiv nevner og sammenlignbart grunnlag |
| Førstegangskvalitet | 100 × levert uten omarbeiding / antall sammenlignbare leveranser |
| Omarbeidingsgrad | Antall korreksjonsrunder per leveranse; vis antall og periode |
| Adopsjon | 100 × gjennomføringer med ny metode / relevante anledninger |
| Mestring | Frivillig vurdering, f.eks. 1–5, og demonstrert utførelse (skill disse) |
| Mottakereffekt | Avtalt relevant resultat, f.eks. færre feil, raskere avklaring, kundens vurdering |

Null/ukjent nevner → ikke beregn. Inkluder utvalgsstørrelse, kilde, periode, usikkerhet. Ved økt volum, ulike sakstyper eller sesong: stratifiser eller oppgi begrensningen. Økt andel kjernetid alene beviser ikke økt effekt. Se etter om kvalitet, belastning eller risiko forverres.

Eksempel (fiktivt): 480 loggede minutter før, 144 kjerne = 30 %. Etter: 480, 240 kjerne = 50 %, +20 prosentpoeng. 120 minutter faktisk frigjort, hvorav 96 flyttet til avtalt kjernetid → verdifaktor 80 %. Undersøk om mottaker fikk bedre effekt. Ingen automatisk kronegevinst.

## Gevinstrealisering
- Kostnadsreduksjon: verifisert reduserte lisenser, innleie, overtid mv.
- Kapasitet: mer dokumentert volum med samme ressursramme, uten dårligere kvalitet.
- Verdiskaping: høyere observert nytte for kunder, kolleger eller virksomhet.
Skill estimert potensial, observert kapasitet, realisert økonomisk effekt. Ikke regn lønnstimer som kontantbesparelse uten dokumentert endring. Ikke dobbeltell samme kapasitet som kostnadsbesparelse og meromsetning. Inkluder implementering, drift, læring og risiko. Hvis netto økonomisk effekt kan bekreftes, rapporter kostnad og nytte for samme periode; ROI = (dokumentert monetær nytte − kostnad) / kostnad, hvis kostnad > 0. Eierskap hos økonomiansvarlig. Uten data: ingen tallfestet ROI.

## Kontroll med kode
Bruk [beregn_maal.py](../scripts/beregn_maal.py) med Python 3 (ingen eksterne avhengigheter). Send JSON fra godkjente aggregerte data på standard input, ikke rålogger. Eksempel: 

```sh
echo '{"for_kjerne_min":144,"for_arbeid_min":480,"etter_kjerne_min":240,"etter_arbeid_min":480,"frigjort_min":120,"flyttet_min":96}' | python3 scripts/beregn_maal.py
```

Resultat: 30 %, 50 %, 20 prosentpoeng, 80 % verdifaktor. For kvalitet bruk for/etter_uten_omarbeiding og for/etter_leveranser (f.eks. for_uten_omarbeiding). For adopsjon: ny_metode og anledninger. For beregnet netto tid bruk for_min_per_oppgave, etter_min_per_oppgave (inkl. kontroll), sammenlignbart_volum. Negativ netto tid er en forverring, ikke frigjort tid. Uavklart/udefinert resultat er null, ikke null prosent. Verifiser datagrunnlag og sammenlignbarhet selv; skriptet kan ikke avgjøre det. Hvis kode mangler, kontroller formler og mellomregning manuelt.

Ved vurdering av mestring og opprettholdt praksis, bruk [selvstendig videreføring](selvstendig-videreforing.md). En demonstrasjon med veiledning er ikke det samme som selvstendig utførelse med ordinære hjelpemidler. Ingen fast prosentgrense for alle oppgaver; kriteriene må gjenspeile kvalitet og risiko. Mål relevant resultat etter senere naturlige anledninger, ikke bare fullført kurs eller 30 dager.
