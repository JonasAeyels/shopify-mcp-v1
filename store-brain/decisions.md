# Decision log

## 2026-12-11
- Start project: high-ticket fashion store voor Foxistore. Verkoop via Meta, kleding van Chinese leverancier (hoge kwaliteit), doel hoge AOV, later opschalen naar brand.
- Werkwijze: Claude helpt met alles (code + strategie), stelt vragen één voor één, slaat alles op in `store-brain/`. Later wordt hieruit een agent-team gebouwd.
- Store = UK Foxistore (foxistore.com). Daar bouwen we de high-ticket store in.
- Markten: worldwide, behalve landen in oorlog.
- Eigenaar wil Markets + lokale valuta's aanzetten. Kan (nog) niet via de MCP: geen Markets-tools en geen `write_markets` scope. Eigenaar doet het manueel via Settings → Markets; optie: Markets-tools aan `server.py` toevoegen (GraphQL) voor het agent-team.
- MCP server uitgebreid met GraphQL-tools: shopify_graphql (alles), list/create/update_market, list_currencies, list/enable_language. Nodig: merge naar main (Railway deploy) + scopes in de Shopify-app van UK Foxistore.
- Nieuwe Shopify-app 'claude agent' aangemaakt in UK Foxistore voor de MCP server.
- Test markets-tools (na deploy): tools zijn live. `list_currencies` werkt (GBP = enige actieve valuta; USD bekend maar uit). `list_markets` faalt (mist `read_markets`), `list_languages` faalt (mist `read_locales`). → Railway gebruikt waarschijnlijk nog het token van de oude app, of de scopes van 'claude agent' zijn niet geïnstalleerd/goedgekeurd.
- Na deploy PR #14 opnieuw getest: markets/talen nog steeds geweigerd. Bevestigd via `currentAppInstallation`: de MCP draait op de **oude app "Claude MCP"** (handle claude-mcp-1785) met enkel customers/fulfillments/inventory/orders/products-scopes. Railway-credentials moeten vervangen worden door die van 'claude agent' (daarna redeploy).
- Railway omgezet naar Client ID + Secret van 'claude agent' (eigenaar). Eerste test: `Token refresh failed (400)` bij client_credentials-grant → reden staat in Railway-logs (te checken: app geïnstalleerd in UK Foxistore? juiste ID/secret zonder spaties? SHOPIFY_STORE = yhnfvn-df?).
- App 'claude agent' geïnstalleerd + Railway-vars aangepast (eigenaar). Hertest: nog steeds `Token refresh failed (400)`. Exacte Shopify-reden uit Railway-logs nodig.
- Redeploy gedaan (eigenaar). Nog steeds `Token refresh failed (400)` → deploy is niet het probleem; ligt aan credentials of app↔store-koppeling. Wachten op exacte logregel.
- Railway-log: `POST https://yhnfvn-df.myshopify.com/admin/oauth/access_token → 400 Oauth error invalid_request`. Winkeladres klopt; Shopify herkent de combinatie Client ID/Secret niet voor deze winkel (verkeerde/onvolledige ID of secret, app-versie niet released of niet op deze store geïnstalleerd, of app in andere organisatie dan de store).
- 'claude agent' staat in het Dev Dashboard, versie `claude-agent-1` is Actief (released 11/12 04:48). Token refresh blijft 400 → volgende check: installatie op yhnfvn-df + ID/secret opnieuw kopiëren.
- Scopes van versie `claude-agent-1` gecontroleerd: markets, locales, translations, themes, content, navigation, files, shipping, discounts. **Ontbreken: products, orders, customers, inventory, fulfillments** (+ read_reports/read_analytics niet nodig). Zonder die scopes vallen de bestaande tools (producten, orders, winstrapport) uit → nieuwe versie maken met volledige lijst en opnieuw goedkeuren in de store.
- **Eigenaar: app 'claude agent' krijgt volledige toegang** — de agent wordt voor alles in Shopify gebruikt. Nieuwe versie met (bijna) alle Admin API-scopes; scopes die speciale goedkeuring vragen (read_all_orders, Shopify Payments, gift cards/users = Plus) voorlopig niet.
- Versie met volledige scopes vrijgegeven + goedgekeurd + redeploy (eigenaar). Token refresh blijft `400 invalid_request` → resterende oorzaken: ID/secret-combinatie of app en store niet in dezelfde Shopify-organisatie. Volledige foutomschrijving uit log nodig.
- Railway-log knipt de Shopify-foutpagina af na 500 tekens (uitleg valt weg). `server.py` aangepast: token-fout toont nu de leesbare Shopify-reden rechtstreeks in de tool-output (HTML/JSON → tekst). Moet nog naar main voor Railway-deploy.
- PR #15 gemerged + gedeployed. Shopify-reden nu zichtbaar: **`invalid_request: Missing or invalid client secret`** → SHOPIFY_CLIENT_SECRET in Railway klopt niet (fout/oud secret, spatie, of ID en secret omgewisseld). Store + client ID worden aanvaard.
- Secret aangepast + redeploy. Nieuwe fout: `application_cannot_be_found` voor client ID `5a17fd96071f1ecd61c638f1e2f7fb57` → de Client ID in Railway hoort niet bij een bestaande app (fout gekopieerd of van een andere/verwijderde app). Moet de Client ID van 'claude agent' zijn.
- ✅ **MCP werkt met de nieuwe app** "Claude agent all" (handle claude-agent-all), volledige scopes (67, o.a. products/orders/customers/markets/locales/translations/themes/content/files/shipping/discounts/metaobjects). Oude app "Claude MCP" niet meer in gebruik.
- Huidige stand Markets (11/12): 1 market "Verenigd Koninkrijk" (GB, actief, region). Valuta: alleen GBP (USD bekend, uit). Taal: alleen English (primair, gepubliceerd). 4 domeinen, allemaal en: yhnfvn-df.myshopify.com, moondistricts.myshopify.com, studioalua.com, foxistore.com — geen enkel domein aan een market gekoppeld. Store: 23 producten, 0 orders.
- **Eigenaar: iedereen betaalt in zijn eigen lokale valuta** (per land de lokale currency, niet enkel een paar hoofdvaluta's).
- **Uitsluitlijst landen (eigenaar akkoord + Indonesië toegevoegd):** Rusland (RU), Oekraïne (UA), Belarus (BY), Israël (IL), Palestina (PS), Syrië (SY), Jemen (YE), Soedan (SD), Zuid-Soedan (SS), Myanmar (MM), Afghanistan (AF), Somalië (SO), Libië (LY), DR Congo (CD), Mali (ML), Burkina Faso (BF), Haïti (HT), Iran (IR), Noord-Korea (KP), Cuba (CU), **Indonesië (ID)**. Alle andere landen open, met lokale valuta.
- ✅ **Market "International" aangemaakt** (gid://shopify/Market/128941392202, handle `international`, ACTIVE): 219 landen = alle landen behalve UK (eigen market) en de 21 uitgesloten (+ BV/HM/AN, niet ondersteund door Shopify). Lokale valuta AAN, basisvaluta GBP, afronding UIT. 100 valuta's nu actief (was enkel GBP).
- Let op: ±30 landen krijgen toch GBP omdat de betaalprovider hun valuta niet ondersteunt voor deze store, o.a. Brazilië, Mexico, Zuid-Afrika, Noorwegen, Turkije, Argentinië, Chili, Colombia, Koeweit, Oman, Jordanië, Georgië, Ghana.
- `server.py`: create_market filtert BV/HM/AN nu zelf weg (gaven UNSUPPORTED_COUNTRY_REGION).
- **Eigenaar: betalingen via Shopify Payments.** Check: de lijst beschikbare valuta's van de store bevat o.a. geen BRL, MXN, ZAR, NOK, TRY, ARS, CLP, COP — Shopify biedt ze nu niet aan (geen digitale wallets actief → Shopify Payments lijkt nog niet geactiveerd). Na activatie valuta-lijst opnieuw checken; market International staat al op lokale valuta.
- Start store-bouw. Werkwijze: eigenaar zegt wat er moet gebeuren, Claude bouwt via de MCP (thema-code, pagina's, producten, collecties, menu's, metafields, vertalingen, kortingen, markets). Wat via de Shopify-admin moet (apps installeren, Shopify Payments, domeinen, thema kopen, abonnementen) doet de eigenaar.
- Thema's in de store: **Dawn** (live/MAIN), "FOXISTORE" (niet gepubliceerd, laatst gewijzigd 10/11), "Kopie van Dawn" (niet gepubliceerd, 24/11).
- **Eigenaar: start met een gratis thema** (nu geen geld voor premium thema).
- Ontdekt: thema "FOXISTORE" = **Impulse 8.0.0** (Archetype Themes, premium/betalend), niet gepubliceerd. "Kopie van Dawn" = Dawn 16.2.0. Onbekend of Impulse ooit gekocht is (dan gratis te gebruiken) of enkel een proefversie is.
- Impulse (thema "FOXISTORE") is **niet gekocht** — door iemand anders geüpload, geen licentie → niet gebruiken. **We bouwen op Dawn** (gratis), op een niet-gepubliceerde kopie.
- **Naam: Foxistore is tijdelijk.** Iemand gaat de store reviewen onder de huidige naam; vóór de echte launch verandert de naam, zodat de reviewer de definitieve store niet kent (geen rechtstreekse concurrentie). → Bouwen met naam/logo/domein makkelijk vervangbaar (naam centraal in thema-instellingen, geen naam hardcoded in teksten/afbeeldingen).
- **Inspiratie-brands: Suitsupply en Aurélien** (eigenaar). Eigenaar heeft nog meer competitors om naar te kijken. Stijlrichting die daaruit volgt: quiet luxury / old money, verzorgd en tijdloos (interpretatie Claude, te bevestigen samen met de lijst).
- Competitors volgens eigenaar: **Aurélien** en **"maendonati"** (exacte naam/link te bevestigen), naast inspiratie Suitsupply.
- Extra competitor: **Pirloni** (eigenaar).
- Competitors geanalyseerd (Maen Donati, Pirloni) → `store-brain/competitors.md`. Netwerk-omgeving "shopify-mcp-v1" aangemaakt met toegang tot maendonati.us, pirloni.com, suitsupply.com.
- **Doelgroep: enkel menswear** (voorlopig).
- **Shop the Look** komt er, om de AOV te verhogen.
- **Kortingsbeleid: nooit korting**, alleen op speciale dagen (Black Friday e.d.). Volle prijs = standaard.
- **Packaging:** eigenaar bekijkt premium packaging met de supplier → sterke customer experience → returning customers.
- Huidige 23 producten (vendor Foxistore): 11 heren actief (bomber, loafers, corduroy/straight trousers, chelsea boots, zip-up jacket), 3 heren draft (casual/printed/waffle jackets), 9 dames actief (jackets, ankle boots, trousers, top). Dames past niet bij menswear-focus → beslissing eigenaar nodig.
- **Packaging (start): geen box** (te zwaar/duur om te verzenden). Wel: mooie verzendzak met logo/naam + tissue-papier dat de kleding bedekt. Box mogelijk later.
- **9 damesproducten gearchiveerd** (eigenaar akkoord): belted short jacket, black ankle boots, color block bomber, corduroy trousers, knit ankle boots, linen top, platform ankle boots, straight-leg pants, vintage moto jacket. Terug te zetten via status "active". Store heeft nu 11 actieve herenproducten + 3 drafts.
- Opgemerkt: huidige producten kosten £35–55 (bv. dames £34,95–54,95) — veel lager dan high-ticket positionering (Maen Donati $150–590).
- **Nieuw assortiment:** er komt een volledig nieuwe productmix van hogere kwaliteit en met hogere prijzen. De huidige producten waren een test om live te gaan via Google; **Google Merchant Center werd niet goedgekeurd** → **switch naar Meta** als verkoopkanaal.
- **Assortiment:** shirts, polo's, broeken, knitwear, loafers. **Prijsklasse €150–800.** Doelgroep: echt high-end klanten.
- Shipping competitors onderzocht (zie competitors.md): Aurélien gratis vanaf €500 + vast tarief per regio (€5,95–24,95); Maen Donati gratis vanaf $350/€300/£250; Pirloni gratis vanaf €50 (NL/BE altijd). Suitsupply blokkeert scraping.
- **Shippingbeleid (eigenaar):** gratis verzending vanaf **€300**; daaronder vast **€15 Europa** en **€25 rest van de wereld** per order. (Nog in te stellen in Shopify; base currency is GBP → omrekening nodig.)
- Verzendkost supplier nog onbekend; eigenaar past tarieven aan na eerste verkopen.
- Ontdekt: verzendprofiel had alleen GB (gratis) → International-klanten konden niet afrekenen. **Verzending ingesteld** (General profile): zone **Europe** (GB + EU/EER + CH + Balkan, zonder RU/UA/BY) en zone **Rest of World**. Per zone: Complimentary Shipping vanaf £246 (≈€300), Standard Shipping £12,30 (≈€15) Europa / £20,50 (≈€25) rest. Bedragen in GBP omdat de store-valuta GBP is (koers 11/12 ±1,222 EUR/GBP) → in euro schommelen ze licht met de wisselkoers.
- Bouwplan in 8 stappen opgesteld (store-build.md); start met werkkopie Dawn + basisstijl.

## 2026-12-11 — Start bouw: werkthema + basisstijl
- Eigenaar: "begin met de basisstijl". Dawn gedupliceerd → **"BRAND BUILD (werkversie)"** (gid OnlineStoreTheme/214729490762), niet gepubliceerd. Live Dawn blijft ongewijzigd.
- **Basisstijl toegepast** (quiet luxury): crème achtergrond #F7F4EE, bijna-zwarte tekst #1C1A17, taupe/bruin accenten, titels Cormorant, tekst Jost, alles rechthoekig, ruimere witruimte, paginabreedte 1400, cart drawer. Details in store-build.md. Wacht op akkoord eigenaar.

## 2026-12-11 — Nieuwe referentie: Luca Faloni
- Eigenaar deelt **lucafaloni.com** als goede high-ticket store (aanbevolen door iemand die succesvol is in high ticket fashion). Geanalyseerd → competitors.md.
- Kern: prijzen £110–525 (zelfde klasse als wij), nooit sales/geen BF, gratis express vanaf £300, gratis retour 60 dagen, "Style with" op elke productpagina, model + materiaal als productnaam, loyaltyprogramma. Enige korting: 10% bij nieuwsbriefinschrijving.

## 2026-12-11 — Retourbeleid nog open
- Eigenaar weet nog niet of er gratis retour komt en voor hoeveel dagen → op de lijst "Vragen voor de high-ticket mentor" gezet (open-questions.md).

## 2026-12-11 — Basisstijl goedgekeurd, stap 2 uitgevoerd
- Eigenaar keurt basisstijl goed ("ja nu zie ik het, ga verder met stap 2").
- Stap 2 op werkthema: aankondigingsbalk (3 roterende berichten), gecentreerde header met nieuw menu (Shirts, Polos, Knitwear, Trousers, Loafers, The Looks, About), nieuwe footer (Shop / Customer care / The house + nieuwsbrief zonder korting). 6 nieuwe lege collecties aangemaakt + 3 nieuwe menu's (brand-*). Live thema en live menu's niet aangeraakt. Details: store-build.md.

## 2026-12-11 — Aurélien-homepage als voorbeeld
- Eigenaar vindt de homepage van aurelien-online.com "meeeeega clean" en rustgevend, vooral de sectie "Colour of the Season – Sargasso Blue". Opbouw geanalyseerd → competitors.md. Dient als basis voor onze homepage (stap 3).

## 2026-12-11 — Stap 3: homepage eerste versie
- Eigenaar akkoord met homepage-opbouw naar Aurélien-voorbeeld, maar: "daarna gaan we ze nog aanpassen want 1 op 1 kopiëren werkt bij dit businessmodel niet".
- Gebouwd op werkthema: hero, New Arrivals, Shop by category, Colour of the Season (+4 kleurproducten), Shop the Look, The House, voordelenbalk. Placeholders voor beelden/teksten. Details: store-build.md.

## 2026-12-11 — Homepage tijdelijk gevuld met test-producten
- Eigenaar: "doe het visueel eens te zien met producten die op onze shop staan". Alleen werkthema aangepast: hero-beeld Beige.jpg, New Arrivals = collectie men, categorieën = tops/bottoms/shoes, Colour of the Season = "Sand & Stone" met 4 producten uit bottoms (featured-collection i.p.v. lege vakken), Shop the Look-beeld doublekhaki.jpg.
- TIJDELIJK: terugzetten naar nieuwe collecties (shirts, polos, knitwear, trousers, loafers, the-looks) zodra het nieuwe assortiment er is. Productdata niet gewijzigd.

## 2026-12-11 — Studio-look voor productfoto's + nieuwe banner
- Eigenaar: "laat het echter lijken: alle producten dezelfde achtergrond, en een mooie bannerfoto".
- Van de 11 actieve test-producten de eerste 2 foto's vrijgesteld (rembg) en op één warme steenkleur gezet (#EBE6DD, staand 1200×1500, zachte schaduw). Toegevoegd als nieuwe media (alt "Studio 1"/"Studio 2") en vooraan gezet. **Originele foto's blijven staan** (positie 3+) → terug te draaien door de Studio-foto's te verwijderen. Let op: dit is ook zichtbaar in de live winkel (zelfde producten).
- Banner: stilleven van 4 paar loafers op een stenen sokkel, warme achtergrond (bestand hero_banner_studio.jpg in Files). Hero op werkthema: lichte achtergrond, donkere tekst (schema 1), geen overlay. Shop the Look-beeld = studio-foto kaki loafer.
- Geen echte modelfoto mogelijk (geen beeldgenerator) → bij nieuw assortiment echte fotoshoot/modelbeelden voorzien.

## 2026-12-11 — Footer donker voor meer kleurvariatie
- Eigenaar: footer had dezelfde kleur als de voordelenbalk erboven → geen verschil tussen homepage en footer; "er moet meer kleurvariatie zijn". Footer → schema 4 (bijna-zwart #1C1A17, crème tekst). Regel: opeenvolgende secties nooit dezelfde achtergrondkleur; footer altijd duidelijk anders.

## 2026-12-11 — Geen zwart: footer en aankondigingsbalk in zandkleur
- Eigenaar: "je gaat toch geen zwart gebruiken? Dat heb je bij geen enkele competitor gezien." Gecontroleerd: Aurélien-footer = warme zand #CCC2A7 met witte tekst; Luca Faloni = lichte accentkleur.
- Kleurschema 4 aangepast van bijna-zwart naar zand #CCC2A7 (witte tekst) → footer, aankondigingsbalk en sale-badge niet meer zwart. Regel opgeslagen in brand.md.

## 2026-12-11 — Banner met twee mannen
- Eigenaar: "maak van de homepage banner een man of twee mannen die kleren aanhebben van ons". Geen beeldgenerator → samengesteld uit bestaande productfoto's: man in witte trui + zwarte corduroy broek (corduroy pants) en man in olijfgroene suède jas (zip-up jacket), vrijgesteld en samen op warme achtergrond met vloerschaduw (hero_men_studio.jpg in Files). Tekst nu links in het midden. Vorige banner (stilleven loafers) blijft in Files.

## 2026-12-11 — Feedback: "dit is helemaal niet high ticket"
- Eigenaar over banner met twee uitgeknipte mannen + huidige homepage: "dit is helemaal niet high ticket. We moeten echt gaan focussen op secties bouwen zoals onze concurrenten."
- Conclusie: standaard Dawn-secties + samengestelde beelden ogen goedkoop. Aanpak voortaan: **eigen (custom) secties bouwen die de opbouw van Aurélien / Luca Faloni / Maen Donati volgen** (indeling, typografie, witruimte), i.p.v. standaard Dawn-blokken. Geen samengestelde "nep"-modelfoto's meer.
- Start: custom sectie "Colour of the Season" (Aurélien-opbouw).

## 2026-12-11 — Eerste custom sectie: Colour story (Aurélien-opbouw)
- Gebouwd als eigen sectie (niet Dawn-standaard), exact naar Aurélien-indeling (70/30, 4 producten + grote foto, gecentreerde tekst). Vervangt de oude rich-text + productrij.
- Knoppen globaal van bijna-zwart naar zand #CCC2A7 met witte tekst (Aurélien-stijl, eigenaar wil geen zwart).
- Banner met twee uitgeknipte mannen verwijderd → terug naar stilleven loafers (tijdelijk tot echte fotoshoot).

## 2026-12-11 — Luca Faloni-productpagina als voorbeeld
- Eigenaar: productpagina van Luca Faloni (white cashmere-cotton shirt) is "echt niet normaal goed". Opbouw geanalyseerd → competitors.md. Basis voor onze productpagina (stap 4).

## 2026-12-11 — "View all colours at once" komt er
- Eigenaar over de knop "View all colours at once" van Luca Faloni: "crazy, zo wil ik het ook gaan doen". → Onze productpagina krijgt een knop die alle kleuren van een product in één overzicht toont (foto per kleur, klik = die kleur kiezen).
- Start stap 4: productpagina naar Luca Faloni-opbouw.

## 2026-12-11 — Plan: Gemini-koppeling voor beelden
- Eigenaar: "morgen gaan we de connectie met Gemini in orde brengen zodat je ook foto's kan maken en ineens kan uploaden in het thema." → Morgen: Gemini (beeldgeneratie) koppelen, daarna echte modelbeelden/banners genereren en via staged upload + fileCreate in het thema zetten.

## 2026-12-11 — Stap 4 productpagina gebouwd (werkversie)
- Productpagina in BRAND BUILD naar Luca Faloni-opbouw: grote foto's links, info rechts (sticky), View all colours at once, Style with (metaveld custom.style_with), You may like. Geen retour-/cadeauclaims tot die beslist zijn. Details → store-build.md.

## 2026-12-11 — Kleurkeuze met variantfoto's
- Eigenaar: "ik zou wel nog de variant images erbij willen laten zien, niet gewoon zo een vierkantje met de kleur." → Kleurkeuze op de productpagina toont nu per kleur een fotootje van die variant (4:5), gekozen kleur met zandrand. Geldt voor alle producten met variantfoto's.

## 2026-12-11 — Productfoto's zoals Luca Faloni + beschrijving in uitklapper
- Eigenaar (screenshot Luca Faloni): productfoto's moeten zo — kleine foto's links, grote foto met pijltjes; foto's kleiner zodat er meer ruimte is voor de tekst; beschrijving in een uitklapper boven Shipping enz. → Doorgevoerd in BRAND BUILD (pdp-gallery snippet, media medium, Description-uitklapper, icoontjes weg).

## 2026-12-11 — Stofkeuze: weg van polyester
- Eigenaar: "low ticket wordt meest polyester verzonden = low quality. Naar welke stof moeten we kijken om kwaliteit te sturen zonder te veel refunds?" → Richtlijn natuurlijke stoffen per categorie vastgelegd in store-build.md (Producten → Stofrichtlijn). Vraag over stoffen/leveranciers toegevoegd aan mentorlijst.
- Eigenaar zei "oke" op: links alleen foto's van de gekozen kleur tonen (zoals Luca Faloni). → To-do productpagina.

## 2026-12-11 — Footer compacter
- Eigenaar: "onze footer is veel te groot voor al hetgeen er staat, mag ingekrompen worden." → Nieuwsbrief als 4e kolom naast Shop/Customer care/The house, minder witruimte (padding 36/20, kleinere tussenruimtes via custom CSS in footer-group.json). Hoogte desktop 717 → 477 px.

## 2026-12-11 — Merino-trui als kandidaat
- Eigenaar stuurde listing "100% merino wool" polo-kraag trui (7 kleuren) en vroeg of dat goede stof is voor hogere prijzen. → Ja, merino past bij high ticket, mits echt: staal bestellen, label + brandtest, kleuren beperken (geen zwart/fel), regular fit i.p.v. loose. Zie store-build.md Stofrichtlijn.
- Eigenaar: de merino-polo kost €20 op AliExpress (excl. verzending). → Grensgeval: kan dunne echte merino zijn, maar ook een mix. Eerst 1–2 stalen testen; alleen "100% merino" vermelden als label + test dat bevestigen (textieletikettering EU/UK).
- Eigenaar: "dit zijn wel goede producten denk ik om te gaan listen." → Merino gebreide polo (polo-kraag) = eerste kandidaat voor het nieuwe assortiment (categorie Knitwear/Polos). Voorwaarde blijft: staal testen voor live.

## 2026-12-11 — Plan morgen: productresearch → Excel → listen
- Eigenaar: geen concept nu. Morgen doet eigenaar productresearch en levert een **Excel-sheet** met producten die Claude mag listen. Claude maakt per product foto's met Gemini (na koppeling) en we laden ze samen op in Shopify.

## 2026-12-12 — Gemini-koppeling
- Gemini API-sleutel opgeslagen als network secret op de omgeving "shopify-mcp-v1" (host generativelanguage.googleapis.com, Authorization: Bearer → OpenAI-compatibel endpoint `/v1beta/openai/`). Sleutel werkt (70 modellen zichtbaar, o.a. gemini-3-pro-image, gemini-3.1-flash-image).
- Beelden maken lukt nog niet: free tier heeft 0 quota voor beeldmodellen (429 RESOURCE_EXHAUSTED). → Eigenaar moet in Google AI Studio billing koppelen. Abonnement van de Gemini-app geldt niet voor de API.
- 12/12: eigenaar zette £16 op de API en maakte een nieuwe sleutel (betaald project) → vervangen. **Beeldgeneratie werkt** via `POST /v1beta/openai/images/generations` met model `gemini-2.5-flash-image` (response_format b64_json). Beperking: chat/completions geeft geen beelden terug; gemini-3-pro-image/3.1-flash-image werken enkel via het native endpoint (header x-goog-api-key), wat de proxy-secret (Bearer) niet ondersteunt. Eerste testbeeld: camel merino-polo op kalksteen.

## 2026-12-12 — Foto's: beste kwaliteit, geen AI-look
- Eigenaar: "we hebben echt de beste kwaliteit nodig voor onze foto's. High-end uitstraling, geen AI-look, het moet echt lijken." → Gemini 3 Pro Image nodig (native endpoint). Daarvoor moet de sleutel in de omgevingsinstellingen als network secret met header `x-goog-api-key` (i.p.v. Bearer) — eigenaar doet dat zelf.
- Aanpak realisme: echte productfoto's als referentie (Gemini bewerkt/plaatst het echte kledingstuk i.p.v. het te verzinnen), natuurlijke lichtinval, camera-/lensbeschrijving, geen perfecte symmetrie, lichte korrel + kleurgrading achteraf. Productpagina: kledingstuk moet exact kloppen met wat de klant krijgt (anders refunds). AI vooral voor sfeer/banners/modelbeelden met het echte product.
- 12/12: eigenaar zette de sleutel als network secret met header `x-goog-api-key` → **Gemini 3 Pro Image (`gemini-3-pro-image-preview`) werkt** via native endpoint, 2K in ±16 s. Script: `tools/gemini_image.py`. Testbeeld (camel merino-polo op travertin, Hasselblad-stijl prompt) duidelijk realistischer dan 2.5 Flash. Standaard voortaan: 3 Pro, fotografie-prompts (camera/lens/natuurlijk licht/korrel), geen tekst/logo's.

## 2026-12-12 — Beeldbudget: kosten besparen
- Eigenaar: "wij doen geen fotoshoots. Enige dat moet gedaan worden is kosten besparen." → Werkwijze: productfoto's = leveranciersfoto's, lokaal (gratis) bewerkt (achtergrond weg, zelfde studio-achtergrond, kleurcorrectie). AI (Gemini 3 Pro, ±€0,13/beeld) alleen voor de paar beelden die het verschil maken: homepagebanner, collectie-/sfeerbanners, eventueel 1 sfeerbeeld per bestseller. Eerst schets met goedkoop model (±€0,04), pas dan Pro. Max 2 Pro-versies per beeld.

## 2026-12-12 — Andere weg: Composio voor connecties
- Eigenaar: "we gaan composio gebruiken voor de connecties in claude." → Koppelingen (o.a. Gemini, mogelijk Shopify) via Composio als connector in claude.ai (claude.ai/customize/connectors), daarna nieuwe sessie starten. Huidige Gemini-sleutel (network secret) en Shopify-MCP blijven werken tot de overstap klaar is. Banner-keuze (3 opties gemaakt, aanbevolen nr. 1 villaterras) staat nog open.
- Eigenaar: "we moeten weavy.ai gebruiken voor foto's enzo, en Higgsfield voor video's." → Beeldtool = **Weavy.ai**, videotool = **Higgsfield**. Gemini-sleutel blijft als reserve. Nog uit te zoeken: hoe Claude Weavy/Higgsfield bereikt (Composio-connector, eigen API/MCP of eigenaar bedient de tool zelf).
- 12/12: **Composio-connector toegevoegd en verbonden** in claude.ai (custom connector, https://connect.composio.dev/mcp, OAuth). 12 tools o.a. COMPOSIO_SEARCH_TOOLS, COMPOSIO_MANAGE_CONNECTIONS, COMPOSIO_MULTI_EXECUTE_TOOL. Werkt pas in een **nieuwe sessie** (connectors worden bij sessiestart ingelezen).
- 12/12: Composio werkt al in deze sessie. Zoekresultaat: **Higgsfield zit in Composio** (video: Seedance 2/2.5, DOP Lite image-to-video; beeld: Soul V2, image-with-references) — nu via Composio "instant account" (betaald uit Composio-wallet, ±tot $2–2,50 per video), of via eigen Higgsfield-account koppelen. **Weavy.ai zit niet in Composio** (alternatieven die er wel zijn: PhotoRoom, Luma). Weavy enkel via custom MCP in Composio of als Weavy een API heeft.
- 12/12: **Eigen Higgsfield-account gekoppeld via Composio** (account "eigen account", status active, standaard). Higgsfield-calls lopen nu over het eigen account/de eigen API-credits i.p.v. de Composio-wallet. Let op: Higgsfield-API-credits staan mogelijk los van het app-abonnement (dashboard toonde "Add card").
- 12/12: Er zijn 2 Higgsfield-toolkits in Composio: `higgsfield` (Cloud-API, aparte API-credits; gekoppeld) en **`higgsfield_mcp`** (officiële Higgsfield MCP, werkt met het **gewone abonnement/app-credits**, kan saldo tonen). → `higgsfield_mcp` gekoppeld/te koppelen en voortaan voorkeur (abonnement = geen extra kosten).
- 12/12: `higgsfield_mcp` (abonnement) actief gekoppeld. Saldo: **1.200 credits, plan Plus**. Voortaan beeld/video via higgsfield_mcp (abonnementscredits) i.p.v. de betaalde API-varianten. Voor grote/dure runs eerst kost in credits melden.
- 12/12: Kosten Higgsfield (abonnement, 2K, gemeten met get_cost): GPT Image 2.6 high = **2 credits**, Marketing Studio (product/ads) = **2 credits**, Nano Banana 3 = **0,75 credit**, Soul 2 (mode/editorial met model) = **±0,12 credit**. Met 1.200 credits ≈ 600+ productfoto's. → Higgsfield via abonnement is de goedkoopste route; Gemini-API alleen nog als reserve.
- 12/12: Eigenaar overweegt Gemini-abonnement (app) op te zeggen en "via weavy.ai alles goed te zetten". → Advies: Gemini-app-abonnement wordt door Claude niet gebruikt (opzeggen kan; let op: Google AI Pro bevat ook 2 TB opslag); £16 API-tegoed blijft als reserve. Weavy kan Claude niet bedienen (niet in Composio); Higgsfield via abonnement doet hetzelfde en is gekoppeld. Weavy alleen zinvol als eigenaar er zelf in werkt.
- 12/12: Gemini "Pro" bij eigenaar = Google Workspace-account ("Werk • Pro") → Gemini vermoedelijk inbegrepen in Workspace, niets apart op te zeggen. Eigenaar: "geen probleem dan". Afgesloten.
- 12/12: Eigenaar: "je moet die broek nog niet maken want we moeten onze foto's maken met **Figma Weave** (Weavy)." → Geen testbeelden maken. Figma Weave is niet beschikbaar in Composio (gezocht: enkel PhotoRoom/Luma/FLUX/OpenRouter). Werkwijze: eigenaar bouwt/draait de workflow in Figma Weave; Claude levert prompts, referentiebeelden en stijlregels, en verwerkt + uploadt de resultaten naar Shopify. Higgsfield blijft beschikbaar voor video.
- 12/12: Stijlregels + standaardprompts voor Figma Weave opgesteld → `store-brain/photo-style.md` (4:5, achtergrond #EBE6DD, zacht daglicht links, geen zwart, echte product als referentie, fotoset 1–5 per kleur, negatieve prompt, controle vóór upload).
- 12/12: Eigenaar bouwt eerste Weave-workflow (nodes: Upload → Nano Banana 3 + Prompt → Output; Replace Background niet gebruiken). Eigenaar gaat eerst via YouTube leren hoe Weavy werkt ("masteren"). → Claude wacht op eerste resultaten/screenshots; dan QC + upload.
- 12/12: Eerste Weave-test: leveranciersfoto **merino mock neck trui** (lange mouw, camel/havermout gemêleerd, fijn gebreid, ribboord), niet de polo. Referentie: `store-brain/assets/ref_merino_mockneck.jpg` (800×800). Styling: grijze flanel broek (contrast met zandachtergrond), bruine suède loafers.
- 12/12: Advies Claude: productfoto's via **Higgsfield** (volautomatisch, zelfde Nano Banana 3, ±0,75 credit/foto, al gekoppeld); Weave alleen voor eigen experimenten/hero-beelden. Eigenaar: "ja maak die eens aan alsof het een listing is" → eerste test merino mock neck via Higgsfield.
- 12/12: Eerste Higgsfield-test geslaagd: Nano Banana 3, 2K (1817×2272, 4:5), **0,75 credit**. Werkwijze: referentie → Shopify Files (staged upload) → Higgsfield media_import_url → generate → resultaat via Shopify fileCreate (cloudfront-host niet toegelaten in sessie). Concept-listing aangemaakt: **The Merino Mock Neck** (DRAFT, handle merino-mock-neck, Camel, S–XXL, €149, tag test-higgsfield). Kleur iets grijzer dan referentie → bij volgende run "warm camel" benadrukken.
- 12/12: Eigenaar toont doel-fotoset (5 beelden: halflang voor, pose-close-up, full body voor, full body achter, packshot; zelfde model, effen lichte studio) → vastgelegd in photo-style.md §2 als nieuwe standaard.
- 12/12: Mentor: "Weavy kan ook met Claude". Bevestigd: via officiële Figma MCP-connector kan Claude Weave-modellen draaien (betaald Weave-plan nodig, Weave-credits). Nog niet gekoppeld.
- 12/12: Mentor: altijd image references van (echte) modellen meegeven, anders te AI. → Regel §2b in photo-style.md: echte foto's als pose/licht-referentie + één vast model (rechten in orde), referentiebibliotheek in assets/refs/.
- 12/12: Eigenaar: modelfoto's met **halve gezichten** (enkel kaaklijn, geen ogen) zoals de merken. → Standaard kadrering vanaf lippen/kin, ogen buiten beeld (photo-style.md §2a). Vast gezicht/model niet meer nodig.
- 12/12: Eigenaar: productfoto-achtergrond **licht grijs zoals voorbeeld** (#EDEDEF), niet zand. Vraagt 1 testfoto.
- 12/12: Eigenaar: mond nog te AI; voorbeeld gegeven (kabeltrui, kader snijdt door onderlip, gladgeschoren, hand in zak, licht gedraaid, ecru plooibroek). → Kadrering-norm §2a-bis in photo-style.md.
- 12/12: Testfoto v3 (kadrering-norm §2a-bis toegepast): kader door onderlip, gladgeschoren, hand in zak, ecru plooibroek, lichtgrijs. Kost 0,75 credit. Let op: output 1817×2193 (niet exact 4:5) → bij upload bijsnijden naar 4:5. Kleur nog iets taupe i.p.v. warm camel.
- 12/12: Eigenaar stuurt portretfoto van een bestaand (vermoedelijk professioneel) model: "gebruik dit hoofd voor het product". → Niet gedaan zonder bewijs van toestemming/rechten (gezicht van echte persoon = portretrecht). Alternatief voorgesteld: zelfde type/look (donkere huid, korte fade, atletisch, chocoladebruin hemd-stijl) laten genereren zonder deze persoon te kopiëren. Vraag uitstaand: herkomst/rechten van de foto.
- 12/12: Eigenaar koos optie 1 (zelfde look, niet die persoon) + "echt letten op echtheid gezicht". Testfoto v4: donkere huid, korte fade, poriën/oneffenheden in prompt, volledig hoofd + bijgesneden versie door onderlip (4:5, 1440×1800). 0,75 credit.
- 12/12: Eigenaar over v4: "deze foto is al veeeeel beter". → Prompt v4 (realistische huid, model-look, hand in zak, ecru plooibroek, lichtgrijs) is de basis voor volgende foto's.
- 12/12: Eigenaar kiest standaard **met volledig hoofd** (v4), niet de lip-crop. → photo-style.md §2a-0 met goedgekeurde basisprompt.
