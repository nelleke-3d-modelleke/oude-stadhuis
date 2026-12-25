# Oude Stadhuis, Grote Markt 1, Bergen op Zoom - FreeCAD

![oude-stadhuis](renders/markt.png)


Buitenkant van het voormalige stadhuis (rijksmonument 9112): het stadhuis zelf met de gevel uit 1611, het poorthuis De Olifant over de St. Annastraat, de achterbouw, de traptoren en de binnenplaats met de galerij uit 1638.

- `model/Oude-Stadhuis.FCStd` - model (mm, x = langs de voorgevel naar het oosten, y = naar achteren, z 0 = straat = NAP + 8,6 m, 12 graden gedraaid t.o.v. RD).
- `scripts/bouw.sh` - bouwt het model opnieuw (ca. 20 s; FreeCAD moet draaien). OVERSCHRIJFT het FCStd: document eerst sluiten. Daarna in FreeCAD `scripts/inkleuren.py` draaien.
- `scripts/bouw_stadhuis.py` = voorgevel, topgevel, bordes; `deel_achter.py` = De Olifant, daken, achterzijde, binnenplaats, terrein.
- `scripts/bekleding.py`, `gereedschap.py`, `beelden.py` - gedeelde functies uit het Markiezenhof-model.
- `scripts/renders.sh` - alle vaste beelden; `render.sh --camera markt|topgevel|bordes|... --zon richting,hoogte` voor een los beeld; `proef.sh` = kleine proefbeelden naast elkaar.
- Herhaalde onderdelen zijn een keer getekend (`0 Onderdelen`) en als koppeling geplaatst.

## Herkomst maten
- Laserhoogtemeting AHN (0,5 m raster) en BAG-omtrek: daken, nokken, platte daken. Controle: `python3 scripts/controle_hoogte.py scripts/lokaal`.
- Geveltekening restauratie H. van Heeswijk (RCE 20032317) en opmeting P.G. Schreurs 1890-91 (RCE 20032352/53/54): indeling en hoofdmaten.
- Rechtgetrokken kleurenfoto's (+-0,1 a 0,2 m): vensters, bogen, kantelen, topgevel, bordes, De Olifant.
- RCE-foto's van de binnenplaats (20324383/84/95, 20324472/73, 20032325/26): traptoren, achtergevel, galerij, poort. Geschat, ca. +-0,3 m.
- Aangenomen: ramen aan de St. Annastraat, de oostzijde en de achtertopgevels, diepte van muren en profielen, steenindeling, kleuren, houten hek. Beelden, leeuwen en stadswapen zijn vereenvoudigd. Het interieur is niet gemodelleerd.
- De binnenplaats is getekend naar foto's uit ca. 1930-1990; latere wijzigingen zijn niet gecontroleerd.

## Geschiedenis (bronnen)
- Monumentenregister 9112: https://monumentenregister.cultureelerfgoed.nl/monumenten/9112
- DBNL, monumentengids. Jaartal op de traptoren: DBNL noemt 1589, het register leest 1389. In het model staat 1589.

## Renders
- Buurpanden zijn bouwmassa's uit 3D BAG (3dbag.nl); hun ramen en kleuren zijn verzonnen, behalve de vier gevels direct naast het stadhuis, die vrij naar een foto zijn gemaakt.
- Buurpanden, bomen, bloemen, marktlantaarns en wolken zijn aankleding in `render.py` en zitten niet in het FreeCAD-model. `--kaal` laat ze weg.
- Foto's in `referentie/` komen van Wikimedia Commons; maker en licentie per foto staan in `referentie/commons.json`.

## Licentie
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.nl): vrij te gebruiken en aan te passen met naamsvermelding (*nelleke-3d-modelleke*), niet commercieel. Gemaakt met hulp van Claude.

Uitgezonderd zijn gegevens van anderen, die hun eigen voorwaarden houden: hoogtekaart AHN en BAG (open data), luchtfoto's PDOK (CC BY 4.0) en buurpanden 3DBAG (CC BY 4.0, 3D geoinformation / 3DGI).

De foto's in `referentie/` zijn niet opgenomen, omdat de rechten bij de makers liggen. Herkomst en licentie van de Commons-foto's staan in `referentie/commons.json`.

De scripts zijn geschreven voor een map `~/Programming/oude-stadhuis` en een eigen Blender-omgeving in `~/.cache/klussen-render`; pas die paden zo nodig aan.
