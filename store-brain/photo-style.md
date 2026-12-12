# Fotostijl & prompts (Figma Weave)

_Opgesteld 12/12. Doel: alle productfoto's ogen als één echte, high-end fotoshoot (niveau Luca Faloni / Aurélien), zonder AI-look. Foto's worden gemaakt door de eigenaar in Figma Weave; Claude verwerkt en uploadt ze._

## 1. Stijlregels (altijd)

| Onderdeel | Regel |
|---|---|
| Formaat | **4:5 staand**, minstens 2000 × 2500 px (2K) |
| Achtergrond studio | Effen warm zand/greige, **#EBE6DD**. Geen grijs, geen wit, geen zwart |
| Licht | Zacht daglicht van links (groot venster/softbox), zachte schaduwen, geen harde flits |
| Kleur | Natuurlijk, iets warm. Geen verzadigde kleuren, geen HDR, geen glans |
| Camera | Medium format of full frame, 80–100 mm, f/5.6–f/8 (alles scherp), ooghoogte |
| Model | Man 28–40 jaar, verzorgd, natuurlijke huid, rustige uitdrukking, kijkt meestal weg |
| Styling | Alleen onze kleuren: zand, steen, crème, camel, navy, bruin, olijf. **Geen zwart**, geen logo's |
| Schoenen | Suède of leren loafers (bruin/taupe), nooit sneakers bij nette broeken |
| Kleding | Moet **exact** het echte product zijn (kleur, kraag, knopen, stof). Nooit verzinnen |
| Niet | Geen tekst, watermerk, logo, extra accessoires die we niet verkopen, geen perfect-plastic huid |

## 2. Fotoset per product (per kleur) — DOEL (eigenaar, 12/12)

Eigenaar gaf een voorbeeldset (ONLY "Amour"-trui, damesmode — enkel als **stijlvoorbeeld**) als "dit moeten we uiteindelijk bekomen". Per product/kleur 5 beelden, **steeds hetzelfde model**, zelfde studio, zelfde licht:

1. **Vooraanzicht, halflang** (hoofd tot heup), recht in de camera, armen los → hoofdfoto
2. **Pose-close-up**: hoofd licht gedraaid, handen bij kraag/nek → toont kraag en stof van dichtbij
3. **Volledig lichaam vooraan** (hoofd tot schoenen), bv. armen gekruist → toont pasvorm + styling
4. **Volledig lichaam achteraan** → toont rugzijde en lengte
5. **Packshot**: kledingstuk plat/zwevend zonder model, recht van voor, zelfde lichte achtergrond

Kenmerken voorbeeld: effen licht koel-grijze studioachtergrond, zachte gelijkmatige belichting, geen schaduwdrama, natuurlijke huid, rustige neutrale styling (lichtgrijze jeans), consistente kadrering over alle 5 beelden.
Voor ons: herenmodel 28–40, geen zwart, loafers. **Achtergrond productfoto's: licht koel-grijs (#EDEDEF), zoals het voorbeeld** (eigenaar, 12/12). Zand #EBE6DD blijft enkel de site-kleur.

## 2a-0. HUIDIGE STANDAARD (eigenaar, 12/12 — vervangt §2a en §2a-bis voor de hoofdfoto)
**Volledig hoofd in beeld**, met maximale focus op een echt ogend gezicht. Goedgekeurde basisprompt = "v4":

```
Unretouched real catalogue photograph for a premium menswear webshop, looks like a genuine studio shoot, not CGI. Model: Black man, about 30, very dark brown skin, short low fade haircut with a crisp hairline, strong defined jawline, high cheekbones, athletic slim build, clean-shaven, calm neutral expression, mouth closed. Skin must look photographically real: visible pores, subtle uneven skin tone, tiny natural imperfections, faint natural sheen only on forehead and nose, no airbrushing, no smoothing, no symmetry perfection, natural asymmetry of the face, realistic eyes with natural catchlights, real individual hairs at the hairline. Framing: head to mid-thigh, front view, upper body turned about 15 degrees, his left hand casually in the trouser pocket, right arm hanging loosely with a slightly bent elbow, relaxed shoulders. He wears exactly the [GARMENT] from the reference image: [GARMENT DETAILS + COLOUR], regular fit, natural soft creases. [TROUSERS, e.g. Ecru off-white pleated wool trousers]. Plain seamless light cool grey studio backdrop, soft frontal diffused light, almost no shadow. Muted, true-to-life colours, no HDR, no saturation boost. Shot on Hasselblad medium format, 90mm, f/8, slight natural film grain. Keep the garment's colour and details identical to the reference. No logos, no text, no jewellery, no watch, no black clothing, no plastic or waxy skin.
```
Model: Higgsfield `nano_banana_3`, 4:5, 2k, productfoto als `image_references` (0,75 credit). Output soms niet exact 4:5 → bijsnijden.
Look gebaseerd op type (niet op de persoon) uit een foto van eigenaar; nooit een bestaand gezicht kopiëren.
Kleur-aandachtspunt: camel kwam telkens te taupe uit → kleur expliciet + nacontrole.

## 2a. Gezicht afsnijden (eigenaar, 12/12) — VERVANGEN door 2a-0 voor hoofdfoto

Eigenaar: "al die brands gebruiken halve gezichten, enkel de kaaklijn". → **Standaard: kadrering vanaf de neus/lippen of kin naar beneden** — ogen nooit in beeld. Kaaklijn, mond, hals en kraag wel zichtbaar.
Voordelen: geen AI-gezicht (grootste bron van AI-look), geen vast model/gezicht nodig, geen rechtenprobleem, focus op het product.
Promptregel: "cropped just below the eyes / framed from the lips down, eyes out of frame".
(Gecheckt: Pirloni en Maendonati tonen op de hoofdfoto wél volledige gezichten, maar snijden af bij detail- en pose-shots. Luca Faloni-beelden kon ik niet laden (storyblok-host geblokkeerd).)

### 2a-bis. Kadrering-norm (voorbeeld eigenaar: lichtblauwe kabeltrui, 12/12)
Eigenaar: "de mond is ook nog te AI". Analyse voorbeeld:
- **Bovenrand snijdt dóór de onderlip**: enkel onderkant lip + kin + hals zichtbaar. Geen neus, geen volledige mond.
- **Gladgeschoren**, jong (25–32), mat natuurlijke huid met lichte oneffenheden — geen stoppelbaard (stoppels ogen snel AI).
- **Losse, asymmetrische pose**: bovenlichaam licht gedraaid (±10–15°), één hand in de broekzak, andere arm hangt los met licht gebogen elleboog. Nooit beide armen recht naast het lichaam (= etalagepop).
- **Strak kader**: trui vult ±75% van de breedte; schouders/ellebogen raken bijna de zijranden; onderrand halverwege dij.
- Trui valt **op de heup**, zoom net over de broekband; natuurlijke plooien bij oksel en elleboog.
- Broek: **ecru/gebroken wit, met bandplooi** (pleated) — rustig contrast.
- Achtergrond: effen licht koelgrijs, heel lichte verloop, zacht frontaal licht, nauwelijks schaduw.
- Kleuren licht gedempt (geen verzadiging/HDR), editorial-catalogus.
Promptregel: "top edge of the frame cuts through the lower lip, nose and eyes out of frame, clean-shaven chin".

## 2b. Altijd referentiebeelden van modellen (mentor-regel, 12/12)

Mentor: "telkens image references van modellen, anders wordt het te AI". → Elke generatie krijgt naast de productfoto **ook een of meer echte foto's als referentie** voor pose, kadrering, licht en huid.
- **Pose/licht/kadrering**: echte studiofoto's (zoals de voorbeeldset van eigenaar) als compositie-referentie. Niet het gezicht of merk van iemand anders overnemen.
- **Gezicht/model**: één vast model voor alle producten. Bron: (a) Higgsfield Soul-character getraind op 5–20 foto's van een model waarvoor we de rechten hebben (eigen shoot, betaalde stock met commerciële licentie, of een model dat toestemming geeft), of (b) een AI-gezicht dat we één keer maken en daarna als vaste referentie hergebruiken. Nooit het gezicht van een bestaand persoon/merkmodel zonder toestemming.
- Referentie-bibliotheek bewaren in `store-brain/assets/refs/` (pose_1 … pose_5 volgens de 5-beeldenset).

## 3. Weave-workflow (voorstel)

**Claude ↔ Weave (12/12, mentor-tip, bevestigd via zoekopdracht):** Weave-modellen zijn aan te sturen vanuit Claude via de **officiële Figma MCP-connector** (mcp.figma.com). Vereist: Weave-account gekoppeld aan Figma-account (Weave → Settings & Billing → Profile → Linked accounts), Figma-connector toegevoegd in Claude, en een betaald Weave-plan (Starter of hoger). Runs gebruiken Weave-credits.


`Productfoto leverancier (referentie)` → `Achtergrond weg` → `Beeldmodel met referentie (Nano Banana Pro / GPT Image / Flux Kontext)` + `Prompt hieronder` → `Upscale naar 2K–4K` → `Export JPG 4:5`

- Altijd de **echte productfoto** als referentiebeeld meegeven ("image reference").
- Per kleur apart draaien, met de foto van die kleur als referentie.
- Vul in de prompts alleen de `[HAAKJES]` in.


**Concrete nodes in Weave (getest met eigenaar, 12/12):** Import/Upload (leveranciersfoto) → **Gemini Nano Banana 3** (image-ingang) + **Prompt** (prompt-ingang) → (Upscale) → **Output**. Instellingen: 4:5, 2K. **Niet** "Replace Background" gebruiken (zet enkel het product op een andere achtergrond, geen model). De node-lijst scrollt; gebruik het zoekvak. Weave-account startte met 100 credits.

## 4. Prompts (Engels, kopiëren en invullen)

### 4.1 Studio – vooraanzicht op model
```
High-end e-commerce fashion photograph for a quiet-luxury menswear brand. A well-groomed man in his early thirties, natural skin texture, calm expression, looking slightly away from the camera, stands relaxed against a seamless warm sand backdrop (#EBE6DD). He wears the exact [PRODUCT, e.g. camel merino knitted polo] from the reference image, unchanged in colour, collar, buttons and knit, styled with [STYLING, e.g. cream tailored wool trousers and brown suede loafers]. Full body, centred, front view. Soft diffused daylight from the left, gentle natural shadows. Shot on a medium format camera, 90mm lens, f/8, true-to-life colour, fine grain, real fabric folds and texture. Vertical 4:5. No text, no logos, no watermark, no black clothing.
```

### 4.2 Studio – zij/achteraanzicht
```
Same model, same outfit and same studio as the previous image: seamless warm sand backdrop (#EBE6DD), soft daylight from the left. [Three-quarter side view / back view], hands relaxed, natural stance, showing the fit and drape of the exact [PRODUCT] from the reference image. Medium format, 90mm, f/8, true-to-life colour, fine grain, real fabric texture. Vertical 4:5. No text, no logos, no watermark.
```

### 4.3 Detail – close-up
```
Macro detail photograph of the exact [PRODUCT] from the reference image, focusing on [DETAIL, e.g. the knitted collar and mother-of-pearl buttons]. Soft side daylight revealing the real texture of the [FABRIC, e.g. merino knit], subtle natural imperfections. Warm sand background (#EBE6DD), shallow depth of field, 100mm macro lens, f/4, true-to-life colour, fine grain. Vertical 4:5. No text, no logos.
```

### 4.4 Flat lay / opgevouwen
```
Editorial still life of the exact [PRODUCT] from the reference image, neatly folded on a honed travertine block, late morning sunlight through a window casting soft diagonal shadows. Muted palette of sand, stone and warm cream. Medium format, 80mm, f/5.6, natural colour, fine film grain, real fabric texture. Vertical 4:5. No text, no logos, no props except a small natural stone.
```

### 4.5 Sfeerbeeld (alleen bestsellers)
```
Editorial menswear campaign photograph, quiet luxury, Mediterranean summer. A man in his early thirties wearing the exact [PRODUCT] from the reference image with [STYLING], [SCENE, e.g. standing on a sunlit limestone villa terrace with olive trees and a hazy sea horizon]. Candid, not posed, looking away. Late afternoon golden light. Shot on Kodak Portra 400, 35mm lens, natural grain, authentic skin and fabric texture. Vertical 4:5. Palette of sand, stone, cream and soft blue. No text, no logos, no watermark.
```

### Negatieve prompt (als Weave dat veld heeft)
```
text, logo, watermark, black clothing, sneakers, plastic skin, oversmoothed, CGI, 3D render, oversaturated, HDR, harsh flash, distorted hands, extra fingers, changed garment colour, changed collar, changed buttons, mannequin
```

## 5. Controle vóór upload (Claude)
- Kleding = echt product? (kleur, kraag, knopen, stof). Zo niet → afkeuren.
- Handen, vingers, schoenen normaal?
- Achtergrond overal dezelfde tint (#EBE6DD) → Claude corrigeert kleine verschillen.
- Bestandsnaam: `[product-handle]_[kleur]_[1-5].jpg` → Claude koppelt aan juiste variant in Shopify.
