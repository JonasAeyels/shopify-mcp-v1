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

## 2026-12-22
- Eigenaar bouwt een **nieuwe store**, opnieuw fashion, en wil **binnen 2 weken launchen** (rond 5 januari 2027). Er is nog geen naam; naamkeuze loopt. Nog te bevestigen: verhouding tot UK Foxistore (aparte store of vervanging) en doelgroep.
- **Eigenaar: de nieuwe store is herenmode.**
- Shortlist namen (voorstel Claude, nog niet gekozen; .com niet geregistreerd op 22/12, merkenregisters nog niet gecheckt): Valdorini (favoriet Claude), Sartovelli, Orsovalli, Montesalvo, Morandieri.
- **Eigenaar kiest de naam Valdorini** voor de nieuwe herenmode store. Nog te doen door eigenaar: check bij EUIPO + UKIPO, daarna valdorini.com kopen en Instagram-naam vastleggen.
- **Eigenaar: Valdorini wordt een aparte, nieuwe Shopify-store**, los van UK Foxistore. Er is nog geen MCP-koppeling voor de nieuwe store.
- **Eigenaar: stijl van Valdorini is quiet luxury.**
- **Eigenaar: doelgroep van Valdorini is mannen van 35 tot 55 jaar.**
- **Eigenaar: Valdorini lanceert eerst in het VK.** Gevolg: hoofdvaluta GBP, taal Engels.
- **Eigenaar: Valdorini lanceert met een volledige garderobe** (knitwear, jassen, hemden, broeken, schoenen), niet enkel knitwear en jassen.
- **Eigenaar: Valdorini krijgt middenklasse prijzen** (niet premium). Richtprijzen (voorstel Claude, nog te toetsen aan inkoop): knitwear £70–110, jassen/overshirts £120–200, hemden £55–80, broeken £65–95, schoenen £100–140. Voorstel aantal: 18 producten (6/4/3/3/2).
- Productlijst met inkoopprijzen voor Valdorini is er nog niet; eigenaar moet die nog opvragen bij de leverancier.
- Eigenaar heeft de Shopify-store voor Valdorini aangemaakt. Volgende stap: myshopify-adres noteren en MCP-koppeling opzetten.
