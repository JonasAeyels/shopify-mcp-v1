# Store build

## Platform
- Shopify. We bouwen in de **UK Foxistore** (MCP-koppeling: `Uk_store_foxistore_juist`).
  - Domein: foxistore.com (myshopify: yhnfvn-df.myshopify.com)
  - Plan: Grow. Valuta: GBP (enige actieve presentment currency). Taal: en. Tijdzone: Europe/London.
  - Bedrijfsadres: Hong Kong. Store is live (geen wachtwoord). Belastingen inbegrepen in prijzen.

## Shopify-app voor de MCP
- Naam: **Claude agent all** (handle `claude-agent-all`, Dev Dashboard). **Volledige toegang** (beslissing eigenaar). Werkt sinds 11/12; Railway gebruikt SHOPIFY_CLIENT_ID/SECRET van deze app.
- Credentials moeten in Railway staan (SHOPIFY_ACCESS_TOKEN of SHOPIFY_CLIENT_ID/SECRET).

## Thema's (11/12)
- Dawn = live (MAIN). Niet gepubliceerd: "FOXISTORE" = Impulse 8.0.0 (premium, Archetype; licentie onbekend) (10/11), "Kopie van Dawn" = Dawn 16.2.0 (24/11).
- Beslissing eigenaar: starten met een **gratis thema** → **Dawn**. Impulse is niet gekocht (geüpload door derde, geen licentie) → niet gebruiken.
- Werkwijze: bouwen op een niet-gepubliceerde kopie, pas live na akkoord eigenaar.
- **Werkthema: "BRAND BUILD (werkversie)"** = kopie van Dawn, gid://shopify/OnlineStoreTheme/214729490762, NIET gepubliceerd. Preview: Admin → Online Store → Thema's → BRAND BUILD → Voorbeeld.

### Basisstijl (stap 1, 11/12 — toegepast op werkthema)
- Kleurschema's: 1 = crème #F7F4EE + bijna-zwart #1C1A17 (standaard); 2 = licht steen #EFEAE1; 3 = taupe #8A7B6A met crème tekst; 4 = warme zand/kaki #CCC2A7 met witte tekst (zoals Aurélien-footer; was eerst bijna-zwart); 5 = donkerbruin #3B3029.
- Lettertypes: titels **Cormorant** (serif, gewicht 500, schaal 115%), tekst **Jost** (strakke sans).
- Knoppen, variant-knopjes, invoervelden, badges: rechthoekig (radius 0). Knop = bijna-zwart met crème tekst.
- Paginabreedte 1400px, sectie-ruimte 40px, productgrid 16/32px witruimte, kaarten op crème zonder rand/schaduw.
- Winkelwagen = drawer (schuift in), prijs zichtbaar in zoeksuggesties, valutacode zichtbaar.
- Logo/naam nog niet ingesteld (tijdelijke naam) → later in theme-instellingen, op één plek.

### Globale elementen (stap 2, 11/12 — toegepast op werkthema)
- **Aankondigingsbalk** (zandkleur schema 4, roteert elke 5 s): "Complimentary shipping on orders over €300" (link verzendbeleid) · "Worldwide delivery · Pay in your local currency" · "Timeless menswear, made to last". Geen retourbelofte zolang retourbeleid open is.
- **Header:** logo/naam gecentreerd bovenaan, menu `brand-main-menu` eronder, land/valuta-kiezer aan, taalkiezer uit (alleen Engels), sticky bij omhoog scrollen.
- **Hoofdmenu `brand-main-menu`:** Shirts · Polos · Knitwear · Trousers · Loafers · The Looks · About.
- **Footer** (warme zandkleur #CCC2A7 met witte tekst, schema 4): kolom Shop (`brand-footer-shop`), kolom Customer care (`brand-footer-care`: Contact, FAQ, Shipping, Returns, Track your order), kolom "The house" (korte merktekst zonder merknaam), nieuwsbrief "Be the first to discover new arrivals" (geen korting), land/valuta-kiezer, betaaliconen, policies.
- Merknaam nergens hardcoded in teksten → naamswissel = alleen winkelnaam/logo aanpassen.
- **Nieuwe collecties** (leeg, gepubliceerd op Online Store): shirts, polos, knitwear, trousers, loafers, the-looks. Oude collecties (tops, bottoms, shoes, men, women) en live menu's (main-menu, footer) ongewijzigd voor live Dawn.

### Homepage (stap 3, 11/12 — eerste versie op werkthema, gebaseerd op Aurélien)
Volgorde (templates/index.json): 
1. Hero (image-banner, donker): "The New Season" / "Refined essentials for the modern gentleman." / knop "Discover the collection" — beeld/video nog toe te voegen.
2. New Arrivals (slider, staande foto's, 4 kolommen) — collectie nog niet gekozen (placeholders).
3. Shop by category: Shirts, Polos, Knitwear, Trousers, Loafers (staande beelden, 5 kolommen).
4. Colour of the Season (rich-text, steenkleur schema 2): label + titel "Midnight Navy" (placeholder) + sfeertekst + knop "Shop the colour".
5. Kleur-producten (multicolumn, 4 staande beelden, zelfde achtergrond): The Overshirt / The Knit / The Trouser / The Loafer (placeholders).
6. Shop the Look (beeld + tekst): "The Weekend Look" → collectie the-looks.
7. The House (merktekst): "Quiet luxury, made to last" → knop "Our story".
8. Voordelenbalk (3 kolommen): Complimentary shipping (>€300) · Your local currency · Timeless quality. Geen retourbelofte.
Alle teksten zijn placeholders zonder merknaam. TIJDELIJK gevuld met test-producten (men/tops/bottoms/shoes, kleur "Sand & Stone") — terugzetten naar nieuwe collecties bij nieuw assortiment. Productfoto's in studio-look (steenkleur #EBE6DD, 4:5) en banner = twee mannen in onze kleding (hero_men_studio.jpg, tekst links; eerder stilleven loafers hero_banner_studio.jpg). **Fotostijl-richtlijn voor nieuw assortiment:** zelfde achtergrondkleur, staand 4:5, zachte schaduw. Eigenaar: "1 op 1 kopiëren werkt bij dit businessmodel niet" → homepage wordt nog aangepast.

## Producten
- Huidige herenproducten (£35–55) = test-assortiment voor Google; wordt vervangen door nieuwe high-ticket productmix.

### Kandidaten nieuw assortiment
- **Merino gebreide polo** (polo-kraag, 7 kleuren bij leverancier, ±€20 inkoop excl. verzending, AliExpress). Kleuren te kiezen zonder zwart; regular fit; staal testen. Richtprijs €129–169.

### Stofrichtlijn (11/12) — kwaliteit, weinig refunds
- Eigenaar: low-ticket = vooral polyester = lage kwaliteit. Nieuw assortiment: **natuurlijke stoffen als hoofdstof**.
- Shirts: 100% katoen (poplin, oxford, twill; liefst lange vezel: Egyptisch/Supima), linnen of katoen-linnen voor zomer.
- Polo's: katoen piqué of gemerceriseerd katoen; gebreide polo's in katoen of katoen-zijde.
- Knitwear: merinowol (extra fine), katoen-kasjmier of kasjmier. Géén acryl "cashmere feel".
- Broeken: wol (tropical wool), katoen twill/chino met 2–3% elastaan, linnen(-mix).
- Schoenen: echt leer/suède, geen PU.
- Kleine % elastaan/polyamide in een mix is oké (comfort, pasvorm); polyester als hoofdstof niet.
- Check "100% wol/merino"-claims (vaak niet waar bij lage inkoopprijs): label, brandtest (wol = geur verbrand haar + as verkruimelt; acryl/polyester = smelt tot hard bolletje), voelen en wassen.
- Altijd: staal bestellen, label checken (samenstelling + stofgewicht/GSM), wastest (krimp/pilling), eerlijke foto's + maattabel + stof en onderhoud op de productpagina.

## Huidige stand Markets (11/12)
- Market **Verenigd Koninkrijk** (GB), actief, GBP.
- Market **International** (handle international, gid://shopify/Market/128941392202), actief: 219 landen (worldwide − uitsluitlijst), lokale valuta aan, basis GBP, afronding uit.
- 100 valuta's actief. ±30 landen vallen terug op GBP (valuta niet ondersteund door betaalprovider: BR, MX, ZA, NO, TR, AR, CL, CO, KW, OM, JO, GE, GH, ...).
- Taal: alleen English (nog geen vertalingen).
- Domeinen (alle en, aan geen market gekoppeld): foxistore.com, studioalua.com, moondistricts.myshopify.com, yhnfvn-df.myshopify.com.
- 23 producten, 0 orders.

## Aandachtspunten
- Worldwide verkopen → Shopify Markets instellen: lokale valuta (nu alleen GBP), vertalingen, verzendzones, duties/taxes.

## Bouwplan (voorstel 11/12)
0. Werkkopie van Dawn (niet gepubliceerd) – live pas na akkoord.
1. Basisstijl: kleuren, lettertypes, knoppen, witruimte (quiet luxury / old money). Naam/logo centraal vervangbaar.
2. Globaal: announcement bar, header + menu, footer, USP-blok.
3. Homepage: hero, lines/collecties, Shop the Look, merkverhaal, USP's.
4. Productpagina: kleurstalen met naam, maattabel-popup, fit-advies + fit-schaal, model-info, accordeons (fit / materiaal & stofgewicht / care / shipping), Complete the Look.
5. Collecties + Shop the Look-pagina's.
6. Pagina's: About/House, Shipping, Returns, FAQ, Size guide, Contact, policies.
7. Producten invoeren zodra het nieuwe assortiment er is.
8. Laatste check: checkout, betalingen, vertalingen, mobiel, snelheid → publiceren.

## Must-haves (uit eerste briefing)
- **Shop the Look** (complete outfits kopen, AOV omhoog)
- Color swatches in brand-stijl
- Size charts in brand-stijl
- Alles wat een store "brand-waardig" maakt
- **View all colours at once** op de productpagina (Luca Faloni-stijl, gekozen 11/12)

### Custom secties (11/12) — bron ook in repo `theme-sections/`
- **colour-story** (`sections/colour-story.liquid`): Aurélien-opbouw "Colour of the Season". Links 70%: label + titel + sfeertekst + knop gecentreerd met veel witruimte, daaronder 4 staande productfoto's (product_list). Rechts 30%: grote staande sfeerfoto (image_picker). Instelbaar in de editor. Nu: "Sand & Stone", schema 2, 4 test-producten, grote foto = studio beige broek.
- **view-all-colours** (`snippets/view-all-colours.liquid`): knop "View all colours at once" onder de maten → venster met per kleur een foto (4 naast elkaar, mobiel 2). Klik = die kleur. Huidige kleur onderstreept, uitverkocht vervaagd. Werkt automatisch bij elk product met een optie Color/Colour/Kleur.
- **style-with** (`sections/style-with.liquid`): "Complete the look · Style with" onder het product, max 4 producten met maatkeuze + Add to cart. Producten per product instelbaar via metaveld `custom.style_with` (productlijst, in Shopify-admin bij het product). Reserve: producten gekozen in de editor.

### Stap 4 — Productpagina (11/12, klaar in werkversie)
- Opbouw (Luca Faloni): **galerij = kleine staande fotootjes verticaal links + één grote foto (4:5) met pijltjes** (`snippets/pdp-gallery.liquid`, via custom_liquid-blok; gallery_layout thumbnail, media_size medium, past in schermhoogte) → meer ruimte voor de tekst. Info rechts blijft staan bij scrollen. Rechts: titel · prijs · kleur (fotootjes) + maat · **View all colours at once** · Add to cart (zand) · vertrouwensregel · uitklappers **Description** (productbeschrijving) · Size & fit · Shipping & delivery (geen icoontjes).
- Daaronder: **Style with** (schema 2) → **You may like** (aanbevolen producten, 4 naast elkaar).
- **Kleurkeuze = fotootjes per kleur** (niet meer gekleurde vierkantjes). Aangepast in `snippets/product-variant-options.liquid` (kopie in `theme-sections/`): elke kleur toont de foto van die variant, gekozen kleur krijgt een zandkleurig randje. Heeft een variant geen foto, dan valt hij terug op het gewone vierkantje.
- Bewust weggelaten tot beslist: retourbelofte en cadeauverpakking.
- Style with ingevuld voor 5 test-producten; andere producten tonen niets tot het metaveld ingevuld is.
- Homepage-volgorde nu: hero (stilleven loafers, teruggezet) · New Arrivals · Shop by category · **Colour story** · Shop the Look · The House · voordelen.
- **Knoppen** (schema 1 en 2): zandkleur #CCC2A7 met witte tekst (zoals Aurélien), niet meer zwart.
