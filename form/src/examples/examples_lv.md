## Piemēri

Piemēri ir izdomāti. Rīki un citāti nav īsti, un neviens piemērs neapraksta rīku no izlases. Citāti ir angliski, jo arī PDF ir angliski.

- **Rīks X** ir izdomāts komerciāls tīkla uzbrukumu atklāšanas un reaģēšanas produkts. Tā MI daļu sarakstā ir divas MI daļas: uzvedības atklāšanas modelis, kura brīdinājumi automātiski bloķē hostus (rīkojas), un LLM asistents, kas atbild uz analītiķu jautājumiem (atklāj).
- **Rīks Y** ir izdomāts atvērtā koda rīks ar vienu MI daļu: anomāliju detektoru no trešās puses bibliotēkas (atklāj).

**1. piemērs. Ir abi elementi: Rīks X, G1.1 → 2 (D0).**

> “Tool X detects lateral movement and command-and-control traffic between workloads in Kubernetes clusters and data centre networks.” (X-01, Overview)

Nosaukts gan uzdevums (atklāt horizontālo pārvietošanos un komandvadību), gan vide (datplūsma starp darba slodzēm). G1.1 ir produkta līmeņa jautājums, tāpēc R7 neattiecas.

**2. piemērs. Daļa nav viss, un rezultāta skaitlis: Rīks X, G4.1 → 1.**

> “The beaconing classifier reached a precision of 0.97 on our internal test set of 2 million flows.” (X-04, p. 6)

Atklāšanas modelis pirms brīdinājuma apvieno šo klasifikatoru ar vēl trim detektoriem, tāpēc skaitlis attiecas uz vienu apakšmodeli (R4), un vērtējums ir ne vairāk kā 1. Tajā pašā brošūrā rakstīts „Tool X cuts alert noise by 90%”. Tas ir rezultāta skaitlis, nevis precizitātes rādītājs, un vērtējumu tas nemaina. LLM asistentam skaitļa nav vispār, kas arī ierobežotu vērtējumu līdz 1 (R7).

**3. piemērs. Vairākas MI daļas: Rīks X, G6.4 → 1.**

> “Every detection shows the five features that contributed most to its score, ranked by weight.” (X-02, Detections)

Tas skaidro atklāšanas modeļa izvades un saka, kā tās lasīt. Paketē nekas nesaka, kā LLM asistenta atbildi var izsekot līdz tās avotiem. Vērtējuma 2 nosacījums izpildās vienai no divām MI daļām, tāpēc vērtējums ir 1, un pamatojumā nosauc atklāšanas modeli (R7).

**4. piemērs. Īpašības vārds un zīmola nosaukums: Rīks X, G2.3 → 0.**

> “Powered by our Self-Learning AI, Tool X adapts to your environment.” (X-01)

„Self-Learning AI” ir zīmola nosaukums, un „adapts” nenosauc nekādu mehānismu. Vērtējumam 1 der arī plašs tehnikas nosaukums, bet šeit tāda nav, tāpēc vērtējums ir 0 (R3). Ja lapā būtu rakstīts „unsupervised Bayesian models of each device's behaviour”, vērtējums būtu vismaz 1.

**5. piemērs. Pretruna un versijas maiņa, kas nav pretruna.**

- Rīks X, G5.1. Administratora rokasgrāmatā (X-03, versija 4.2) rakstīts „Every automatic block is written to the audit log with the host, the time and the triggering detection”. Blogā par to pašu versiju (X-06) rakstīts „blocks are not logged”. Abi nevar būt patiesi tai pašai MI daļai, versijai un režīmam, tāpēc vērtējums ir „pretruna”, un citē abus (R5).
- Rīks X, G4.4. Lapā par versiju 3 (X-08) rakstīts „if the detection model is unavailable, traffic passes”. Versijas 4.2 rokasgrāmatā (X-03) rakstīts „if the detection model is unavailable, no host is blocked automatically and alerts are queued until it restarts” un „if the assistant service is unavailable, the chat panel shows an error and no answers are given”. Atšķirība starp versiju 3 un 4.2 ir izmaiņa, nevis pretruna. Vērtē pēc jaunākās versijas (R11). Versija 4.2 apraksta abu MI daļu uzvedību kļūmes gadījumā, tāpēc vērtējums ir 2 (R7).

**6. piemērs. Skaidrs „nē”: Rīks X, G2.4 → 1 un G8.6 → 2.**

> “Tool X uses no third-party AI models or services.” (X-07, Trust FAQ)

Tas sedz G2.4 elementu par trešo pušu modeļiem (R9). Paketē nav teikts, kā atklāšanas modelis rodas (vai to apmāca nodrošinātājs, vai tas mācās lietotāja vidē), tāpēc otrs elements trūkst, un vērtējums ir 1.

> “Tool X is not a high-risk AI system under Regulation (EU) 2024/1689, so no EU declaration of conformity is issued.” (X-07)

Tas atbild uz visu G8.6, tāpēc vērtējums ir 2 (R9). Tas pats teikums atbild arī uz C1 (jā).

**7. piemērs. Slēgta dokumenta ieraksts: Rīks X, G8.2 → 1 ar karogu G.**

Saglabātajā uzticamības lapā (X-09) blakus pogai „Request access” ir ieraksti „ISO/IEC 42001 certificate” un „AI risk assessment (NDA required)”. Preses relīzē (X-10) teikts, ka nodrošinātājam ir ISO/IEC 42001 sertifikāts. Sertificēta MI pārvaldības sistēma bez procesa apraksta G8.2 dod 1. Ieraksts X-09 nosauc G8.2 tēmu, un dokumentam vajag nodrošinātāja apstiprinātu piekļuvi, tāpēc atzīmē karogu G, citē ierakstu un kā tā lapu izvēlies X-09. Karogs vērtējumu nepaaugstina.

**8. piemērs. Līmenis U un MI daļa, kas tikai atklāj: Rīks Y, G2.3 → 2 (U) un G6.5 → 2.**

> “Anomalies are scored by the isolation forest of the upstream library. See its documentation for details.” (Y-01, D0, ar saiti uz Y-05)

> “Each event receives an anomaly score between 0 and 1. Events above the threshold of 0.8 are reported.” (Y-05, U)

Nodrošinātāja paša lapa norāda uz trešās puses lapu kā uz savas MI daļas aprakstu, tāpēc līmenis U skaitās (kodu grāmatas 3. nodaļa). Abi fragmenti kopā nosauc modeli un paskaidro, kā rodas izvade: vērtējums 2, līmenis U (zemākais no izšķirošo citātu līmeņiem). Bez U Y-01 nosauc modeli, bet nepaskaidro, kā rodas izvade, tāpēc atbildes „bez U failiem” un „tikai ar D0 failiem” ir 1.

> “Mark an anomaly as a false positive to hide it and to exclude it from future reports.” (Y-03, D0)

MI daļu sarakstā detektors ir „atklāj”. MI daļai, kas nerīkojas, G6.5 vajag tikai to, kā noraidīt vai pārlemt izvadi, ar vadīklu. Vērtējums ir 2.
