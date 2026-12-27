#!/usr/bin/env python3
"""Style at Home landdomeinen: onepager-previews sah-lu, sah-rs, sah-me.

    python3 _sah-landen/build.py

Schrijft per land een zelfstandige map (index.html per taal + Dockerfile + assets).
Assets (foto's, logo, fonts) staan in _sah-landen/assets en worden gekopieerd.
Feiten komen uit styleathome.eu en styleathome.be; niets toevoegen dat daar niet staat.
Vertalingen zijn niet door een moedertaalspreker nagelezen.
"""
import html
import shutil
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
ASSETS = Path(__file__).resolve().parent / "assets"
MAIL = "info@styleathome.be"
TEL = "+32477397695"
TEL_TXT = "+32 477 39 76 95"


def url(cc, path=""):
    return f"https://sah-{cc}.preview.sherlockseo.com/{path}"


# Per taalversie. Volgorde binnen een land: eerste = root.
T = {}

T["fr"] = dict(
    lang="fr-LU", path="", label="FR", og="Français",
    title="Home staging au Luxembourg : devenez partenaire | Style at Home",
    desc="Style at Home, home staging et location de meubles depuis 2010, cherche des partenaires au Luxembourg : stylistes, agents immobiliers et promoteurs.",
    skip="Aller au contenu", langnav="Langue", join="Devenir partenaire", see="Voir ce que nous faisons",
    h1="Développez le home staging au Luxembourg avec Style at Home",
    lead="Nous meublons des biens à vendre avec du mobilier temporaire, pour qu’ils se vendent plus vite et à un meilleur prix. Pour le Luxembourg, nous cherchons des partenaires sur place.",
    motto="Notre devise : « We style, you sell! »",
    facts=["Actif depuis 2010", "Plus de 400 projets d’ameublement temporaire par an", "Basé à Aartselaar, en Belgique"],
    h_do="Ce que fait Style at Home",
    cards=[
        ("Home staging", "Nous présentons le bien de façon à ce que l’acheteur s’y voie tout de suite : meubles temporaires, décoration et espaces qui paraissent plus grands."),
        ("Location de mobilier", "Des ensembles confort, luxe ou en carton pour appartements témoins, maisons modèles et biens vides."),
        ("Meubles en carton", "Depuis 2014, nous travaillons aussi avec des meubles en carton. Le home staging devient ainsi abordable pour les agents et les propriétaires."),
    ],
    h_partner="Pourquoi devenir partenaire",
    partner_intro="Style at Home travaille avec un réseau de stylistes et de partenaires, et cherche des franchisés pour étendre la marque. Voici comment la collaboration fonctionne aujourd’hui depuis la Belgique.",
    roles=[
        ("Styliste", "Vous apprenez le métier en suivant la formation de deux jours, en ligne ou dans notre showroom. Ensuite, vous pouvez meubler des biens avec notre équipe et compléter votre portfolio avec les reportages photo de Style at Home."),
        ("Agent immobilier", "Nous meublons les biens que vous mettez en vente. Vous gardez la relation avec le client, nous livrons l’image."),
        ("Promoteur immobilier", "Vous louez ou achetez des ensembles de meubles. Les ensembles achetés suivent votre projet suivant et y sont réinstallés ; entre deux projets, nous pouvons les stocker."),
    ],
    h_local="Sur place au Luxembourg",
    local="Virginie est responsable de Style at Home Luxembourg.",
    h_net="Le réseau",
    net_intro="Style at Home est présent en Belgique, en France, en Espagne, au Luxembourg, en Serbie et au Monténégro.",
    countries=dict(be="Belgique", es="Espagne", eu="Europe", lu="Luxembourg", rs="Serbie", me="Monténégro"),
    h_contact="Parlons de votre région",
    contact="Dites-nous qui vous êtes, où vous travaillez et ce que vous voulez lancer. Vous écrivez à l’équipe en Belgique.",
    mail_btn="Envoyer un e-mail", subject="Partenariat Style at Home Luxembourg", tel_label="Téléphone", mail_label="E-mail",
    alt_hero="Salon avec canapé d’angle gris, table basse ronde et grande baie vitrée vers la terrasse",
    alt_stag="Pièce de vie avec escalier noir, fauteuil blanc et fauteuil arrondi en tissu bouclé",
    alt_rent="Chambre meublée avec lit dressé, rideaux clairs et fauteuil brun",
    alt_card="Salon meublé avec des tables et des sièges en carton, canapé brun et coussins",
    alt_part="Grand séjour avec canapé courbe clair, tapis et table à manger près des fenêtres",
    alt_virg="Portrait de Virginie, responsable de Style at Home Luxembourg",
)

T["de"] = dict(
    lang="de-LU", path="de/", label="DE", og="Deutsch",
    title="Home Staging in Luxemburg: Partner werden | Style at Home",
    desc="Style at Home, Home Staging und Möbelvermietung seit 2010, sucht Partner in Luxemburg: Stylisten, Immobilienmakler und Projektentwickler.",
    skip="Zum Inhalt", langnav="Sprache", join="Partner werden", see="Was wir machen",
    h1="Bauen Sie mit Style at Home das Home Staging in Luxemburg aus",
    lead="Wir richten Immobilien, die verkauft werden sollen, mit Möbeln auf Zeit ein, damit sie schneller und zu einem besseren Preis verkauft werden. Für Luxemburg suchen wir Partner vor Ort.",
    motto="Unser Motto: „We style, you sell!“",
    facts=["Seit 2010 aktiv", "Mehr als 400 temporäre Einrichtungen pro Jahr", "Sitz in Aartselaar, Belgien"],
    h_do="Was Style at Home macht",
    cards=[
        ("Home Staging", "Wir zeigen die Immobilie so, dass sich Käufer sofort darin wohnen sehen: Möbel auf Zeit, Dekoration und Räume, die größer wirken."),
        ("Möbelvermietung", "Komfort-, Luxus- oder Kartonpakete für Musterwohnungen, Musterhäuser und leer stehende Objekte."),
        ("Möbel aus Karton", "Seit 2014 arbeiten wir auch mit Kartonmöbeln. So wird Home Staging für Makler und Eigentümer bezahlbar."),
    ],
    h_partner="Warum Partner werden",
    partner_intro="Style at Home arbeitet mit einem Netzwerk aus Stylisten und Partnern und sucht Franchisenehmer, die die Marke weiter ausbauen. So läuft die Zusammenarbeit heute von Belgien aus.",
    roles=[
        ("Stylist", "Sie lernen das Handwerk im zweitägigen Kurs, online oder in unserem Showroom. Danach können Sie mit unserem Team Objekte einrichten und Ihr Portfolio mit den Fotoreportagen von Style at Home ergänzen."),
        ("Immobilienmakler", "Wir richten die Objekte ein, die Sie zum Verkauf anbieten. Die Kundenbeziehung bleibt bei Ihnen, wir liefern das Bild."),
        ("Projektentwickler", "Sie mieten oder kaufen Möbelpakete. Gekaufte Pakete ziehen in Ihr nächstes Projekt um und werden dort neu arrangiert; zwischen zwei Projekten können wir sie lagern."),
    ],
    h_local="Vor Ort in Luxemburg",
    local="Virginie verantwortet Style at Home Luxemburg.",
    h_net="Das Netzwerk",
    net_intro="Style at Home ist in Belgien, Frankreich, Spanien, Luxemburg, Serbien und Montenegro aktiv.",
    countries=dict(be="Belgien", es="Spanien", eu="Europa", lu="Luxemburg", rs="Serbien", me="Montenegro"),
    h_contact="Sprechen wir über Ihre Region",
    contact="Schreiben Sie uns, wer Sie sind, wo Sie arbeiten und was Sie aufbauen möchten. Ihre Nachricht geht an das Team in Belgien.",
    mail_btn="E-Mail schreiben", subject="Partnerschaft Style at Home Luxemburg", tel_label="Telefon", mail_label="E-Mail",
    alt_hero="Wohnzimmer mit grauem Ecksofa, rundem Couchtisch und großer Fensterfront zur Terrasse",
    alt_stag="Wohnraum mit schwarzer Treppe, weißem Sessel und rundem Bouclé-Sessel",
    alt_rent="Eingerichtetes Schlafzimmer mit bezogenem Bett, hellen Vorhängen und braunem Sessel",
    alt_card="Wohnzimmer mit Tischen und Sitzmöbeln aus Karton, braunem Sofa und Kissen",
    alt_part="Großer Wohnbereich mit hellem geschwungenem Sofa, Teppich und Esstisch am Fenster",
    alt_virg="Porträt von Virginie, verantwortlich für Style at Home Luxemburg",
)

# Engels: een basis, per land de landgebonden zinnen.
_EN = dict(
    path="en/", label="EN", og="English",
    skip="Skip to content", langnav="Language", join="Become a partner", see="See what we do",
    motto="Our motto: “We style, you sell!”",
    facts=["Active since 2010", "More than 400 temporary furnishing projects a year", "Based in Aartselaar, Belgium"],
    h_do="What Style at Home does",
    cards=[
        ("Home staging", "We present a property so buyers can picture themselves living there: temporary furniture, decoration and rooms that look bigger."),
        ("Furniture rental", "Comfort, luxury or cardboard packages for show apartments, model homes and empty properties."),
        ("Cardboard furniture", "Since 2014 we have also worked with cardboard furniture. It makes home staging affordable for estate agents and homeowners."),
    ],
    h_partner="Why become a partner",
    partner_intro="Style at Home works with a network of stylists and partners, and is looking for franchisees to grow the brand. This is how working together works today, from Belgium.",
    roles=[
        ("Stylist", "You learn the trade in the two-day course, online or in our showroom. After that you can furnish properties alongside our team and add Style at Home photo reports to your portfolio."),
        ("Estate agent", "We furnish the properties you put up for sale. You keep the client relationship, we deliver the picture."),
        ("Property developer", "You rent or buy furniture packages. Bought packages move to your next project and are restyled there; between two projects we can store them."),
    ],
    h_net="The network",
    net_intro="Style at Home is active in Belgium, France, Spain, Luxembourg, Serbia and Montenegro.",
    countries=dict(be="Belgium", es="Spain", eu="Europe", lu="Luxembourg", rs="Serbia", me="Montenegro"),
    h_contact="Let’s talk about your market",
    contact="Tell us who you are, where you work and what you want to start. Your message goes to the team in Belgium.",
    mail_btn="Send an email", tel_label="Phone", mail_label="Email",
    alt_hero="Living room with a grey corner sofa, round coffee table and a wide window onto the terrace",
    alt_stag="Living space with a black staircase, white lounge chair and a rounded bouclé armchair",
    alt_rent="Furnished bedroom with a made bed, light curtains and a brown armchair",
    alt_card="Living room with cardboard tables and seats, a brown sofa and cushions",
    alt_part="Large living area with a curved light sofa, rug and a dining table by the windows",
    alt_virg="Portrait of Virginie, in charge of Style at Home Luxembourg",
)

T["en-lu"] = dict(
    _EN, lang="en",
    title="Home staging in Luxembourg: become a partner | Style at Home",
    desc="Style at Home, home staging and furniture rental since 2010, is looking for partners in Luxembourg: stylists, estate agents and property developers.",
    h1="Grow home staging in Luxembourg with Style at Home",
    lead="We furnish properties for sale with temporary furniture, so they sell faster and at a better price. In Luxembourg we are looking for local partners.",
    h_local="On the ground in Luxembourg",
    local="Virginie is in charge of Style at Home Luxembourg.",
    subject="Style at Home partnership Luxembourg",
)
T["en-rs"] = dict(
    _EN, lang="en",
    title="Home staging in Serbia: become a partner | Style at Home",
    desc="Style at Home, home staging and furniture rental since 2010, is looking for partners in Serbia: stylists, estate agents and property developers.",
    h1="Bring home staging to more homes in Serbia with Style at Home",
    lead="We furnish properties for sale with temporary furniture, so they sell faster and at a better price. Style at Home has been present in Serbia and Montenegro since 2025, and we are looking for local partners.",
    subject="Style at Home partnership Serbia",
)
T["en-me"] = dict(
    _EN, lang="en",
    title="Home staging in Montenegro: become a partner | Style at Home",
    desc="Style at Home, home staging and furniture rental since 2010, is looking for partners in Montenegro: stylists, estate agents and property developers.",
    h1="Bring home staging to more homes in Montenegro with Style at Home",
    lead="We furnish properties for sale with temporary furniture, so they sell faster and at a better price. Style at Home has been present in Serbia and Montenegro since 2025, and we are looking for local partners.",
    subject="Style at Home partnership Montenegro",
)

T["sr"] = dict(
    lang="sr-Latn-RS", path="", label="SR", og="Srpski",
    title="Home staging u Srbiji: postanite partner | Style at Home",
    desc="Style at Home, home staging i iznajmljivanje nameštaja od 2010. godine, traži partnere u Srbiji: stiliste, agente za nekretnine i investitore.",
    skip="Preskoči na sadržaj", langnav="Jezik", join="Postanite partner", see="Šta radimo",
    h1="Razvijajte home staging u Srbiji uz Style at Home",
    lead="Nekretnine koje se prodaju opremamo privremenim nameštajem, da se prodaju brže i po boljoj ceni. Style at Home je od 2025. prisutan u Srbiji i Crnoj Gori i tražimo lokalne partnere.",
    motto="Naš moto: „We style, you sell!“",
    facts=["Radimo od 2010. godine", "Više od 400 privremenih opremanja godišnje", "Sedište u Artselaru, u Belgiji"],
    h_do="Čime se bavi Style at Home",
    cards=[
        ("Home staging", "Nekretninu predstavljamo tako da kupac odmah može da zamisli život u njoj: privremeni nameštaj, dekoracija i prostorije koje deluju veće."),
        ("Iznajmljivanje nameštaja", "Komfor, luksuzni ili kartonski paketi za ogledne stanove, model kuće i prazne nekretnine."),
        ("Nameštaj od kartona", "Od 2014. radimo i sa nameštajem od kartona. Tako je home staging pristupačan i agentima i vlasnicima stanova."),
    ],
    h_partner="Zašto postati partner",
    partner_intro="Style at Home radi sa mrežom stilista i partnera i traži primaoce franšize koji će dalje širiti brend. Ovako saradnja danas funkcioniše iz Belgije.",
    roles=[
        ("Stilista", "Zanat učite na dvodnevnom kursu, onlajn ili u našem izložbenom salonu. Posle toga možete da opremate nekretnine zajedno sa našim timom i da portfolio dopunite foto-reportažama Style at Home."),
        ("Agent za nekretnine", "Mi opremamo nekretnine koje prodajete. Odnos sa klijentom ostaje vaš, a mi isporučujemo sliku."),
        ("Investitor u gradnji", "Pakete nameštaja možete da iznajmite ili kupite. Kupljeni paketi se sele na vaš sledeći projekat i tamo ponovo uređuju; između dva projekta možemo da ih čuvamo."),
    ],
    h_net="Mreža",
    net_intro="Style at Home je aktivan u Belgiji, Francuskoj, Španiji, Luksemburgu, Srbiji i Crnoj Gori.",
    countries=dict(be="Belgija", es="Španija", eu="Evropa", lu="Luksemburg", rs="Srbija", me="Crna Gora"),
    h_contact="Razgovarajmo o vašem tržištu",
    contact="Napišite nam ko ste, gde radite i šta želite da pokrenete. Poruka stiže timu u Belgiji.",
    mail_btn="Pošaljite imejl", subject="Partnerstvo Style at Home Srbija", tel_label="Telefon", mail_label="Imejl",
    alt_hero="Dnevna soba sa sivom ugaonom garniturom, okruglim stočićem i velikim prozorom ka terasi",
    alt_stag="Dnevni prostor sa crnim stepeništem, belom foteljom i zaobljenom foteljom od bukle tkanine",
    alt_rent="Opremljena spavaća soba sa nameštenim krevetom, svetlim zavesama i braon foteljom",
    alt_card="Dnevna soba sa stolovima i sedištima od kartona, braon kaučem i jastucima",
    alt_part="Veliki dnevni boravak sa zaobljenom svetlom sofom, tepihom i trpezarijskim stolom kraj prozora",
)

T["cnr"] = dict(
    lang="sr-Latn-ME", path="", label="CG", og="Crnogorski",
    title="Home staging u Crnoj Gori: postanite partner | Style at Home",
    desc="Style at Home, home staging i iznajmljivanje namještaja od 2010. godine, traži partnere u Crnoj Gori: stiliste, agente za nekretnine i investitore.",
    skip="Preskoči na sadržaj", langnav="Jezik", join="Postanite partner", see="Šta radimo",
    h1="Razvijajte home staging u Crnoj Gori uz Style at Home",
    lead="Nekretnine koje se prodaju opremamo privremenim namještajem, da se prodaju brže i po boljoj cijeni. Style at Home je od 2025. prisutan u Srbiji i Crnoj Gori i tražimo lokalne partnere.",
    motto="Naš moto: „We style, you sell!“",
    facts=["Radimo od 2010. godine", "Više od 400 privremenih opremanja godišnje", "Sjedište u Artselaru, u Belgiji"],
    h_do="Čime se bavi Style at Home",
    cards=[
        ("Home staging", "Nekretninu predstavljamo tako da kupac odmah može da zamisli život u njoj: privremeni namještaj, dekoracija i prostorije koje djeluju veće."),
        ("Iznajmljivanje namještaja", "Komfor, luksuzni ili kartonski paketi za ogledne stanove, model kuće i prazne nekretnine."),
        ("Namještaj od kartona", "Od 2014. radimo i sa namještajem od kartona. Tako je home staging pristupačan i agentima i vlasnicima stanova."),
    ],
    h_partner="Zašto postati partner",
    partner_intro="Style at Home radi sa mrežom stilista i partnera i traži primaoce franšize koji će dalje širiti brend. Ovako saradnja danas funkcioniše iz Belgije.",
    roles=[
        ("Stilista", "Zanat učite na dvodnevnom kursu, onlajn ili u našem izložbenom salonu. Poslije toga možete da opremate nekretnine zajedno sa našim timom i da portfolio dopunite foto-reportažama Style at Home."),
        ("Agent za nekretnine", "Mi opremamo nekretnine koje prodajete. Odnos sa klijentom ostaje vaš, a mi isporučujemo sliku."),
        ("Investitor u gradnji", "Pakete namještaja možete da iznajmite ili kupite. Kupljeni paketi se sele na vaš sljedeći projekat i tamo ponovo uređuju; između dva projekta možemo da ih čuvamo."),
    ],
    h_net="Mreža",
    net_intro="Style at Home je aktivan u Belgiji, Francuskoj, Španiji, Luksemburgu, Srbiji i Crnoj Gori.",
    countries=dict(be="Belgija", es="Španija", eu="Evropa", lu="Luksemburg", rs="Srbija", me="Crna Gora"),
    h_contact="Razgovarajmo o vašem tržištu",
    contact="Napišite nam ko ste, gdje radite i šta želite da pokrenete. Poruka stiže timu u Belgiji.",
    mail_btn="Pošaljite imejl", subject="Partnerstvo Style at Home Crna Gora", tel_label="Telefon", mail_label="Imejl",
    alt_hero="Dnevna soba sa sivom ugaonom garniturom, okruglim stočićem i velikim prozorom prema terasi",
    alt_stag="Dnevni prostor sa crnim stepeništem, bijelom foteljom i zaobljenom foteljom od bukle tkanine",
    alt_rent="Opremljena spavaća soba sa namještenim krevetom, svijetlim zavjesama i smeđom foteljom",
    alt_card="Dnevna soba sa stolovima i sjedištima od kartona, smeđim kaučem i jastucima",
    alt_part="Veliki dnevni boravak sa zaobljenom svijetlom sofom, tepihom i trpezarijskim stolom kraj prozora",
)

SITES = {"lu": ["fr", "de", "en-lu"], "rs": ["sr", "en-rs"], "me": ["cnr", "en-me"]}


def main_links(key):
    """styleathome.be/.eu in de taal van de bezoeker waar die bestaat."""
    if key == "fr":
        return "https://styleathome.be/fr/", "https://styleathome.eu/fr/"
    if key.startswith("en"):
        return "https://styleathome.be/en/", "https://styleathome.eu/"
    return "https://styleathome.be/", "https://styleathome.eu/"


def sibling(cc, other, key):
    # Zolang de landdomeinen geen site tonen, wijzen de zusterlanden naar hun preview.
    if {cc, other} == {"rs", "me"} and not key.startswith("en"):
        return url(other)
    return url(other, "en/")


CSS = """
@font-face{font-family:Oswald;font-weight:500;font-display:swap;src:url(%(a)soswald-latin.woff2) format("woff2");unicode-range:U+0000-00FF,U+2000-206F,U+20AC}
@font-face{font-family:Oswald;font-weight:500;font-display:swap;src:url(%(a)soswald-latin-ext.woff2) format("woff2");unicode-range:U+0100-02BA}
@font-face{font-family:"Open Sans";font-weight:400 700;font-display:swap;src:url(%(a)sopensans-latin.woff2) format("woff2");unicode-range:U+0000-00FF,U+2000-206F,U+20AC}
@font-face{font-family:"Open Sans";font-weight:400 700;font-display:swap;src:url(%(a)sopensans-latin-ext.woff2) format("woff2");unicode-range:U+0100-02BA}
:root{--ink:#171717;--y:#ff0}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%%}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
body{font:400 17px/1.65 "Open Sans",system-ui,sans-serif;color:var(--ink);background:#fff;overflow-wrap:break-word}
img{display:block;max-width:100%%;height:auto}
h1,h2,h3{font-family:Oswald,system-ui,sans-serif;font-weight:500;line-height:1.18;text-wrap:balance}
h1{font-size:clamp(2.1rem,4.4vw,3.3rem)}
h2{font-size:clamp(1.8rem,3.2vw,2.5rem);margin-bottom:16px}
h3{font-size:1.4rem;margin-bottom:8px}
a{color:inherit}
a:focus-visible{outline:3px solid currentColor;outline-offset:3px}
.skip{position:absolute;left:-999vw}.skip:focus{left:12px;top:12px;background:#fff;color:var(--ink);padding:8px 14px;z-index:9}
.wrap{width:min(1200px,100%% - 40px);margin-inline:auto}
.dark{background:var(--ink);color:#fff}
header .wrap{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px;padding:16px 0}
.logo{width:96px;height:96px}
header nav{display:flex;align-items:center;gap:6px}
header nav a{font:500 1rem Oswald,sans-serif;text-decoration:none;min-width:44px;min-height:44px;display:grid;place-items:center;border-radius:22px}
header nav a[aria-current]{background:#fff;color:var(--ink)}
.preview{font:600 .75rem/1 "Open Sans",sans-serif;text-transform:uppercase;letter-spacing:.08em;border:1px solid #8a8a8a;border-radius:4px;padding:5px 8px;margin-right:10px}
.pill{display:inline-block;font:500 1.15rem/1.4 Oswald,sans-serif;text-decoration:none;background:var(--y);color:var(--ink);border-radius:30px;padding:11px 28px}
.pill:hover{background:#fff000;text-decoration:underline}
.hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px;align-items:center;padding:28px 0 64px}
.hero p{margin-top:18px}
.hero .acts{display:flex;flex-wrap:wrap;align-items:center;gap:14px 26px;margin-top:28px}
.hero .motto{color:var(--y);font:500 1.25rem Oswald,sans-serif}
.hero img{width:100%%;aspect-ratio:4/3;object-fit:cover;border-radius:10px}
.facts{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;border-top:1px solid #444;padding:24px 0 30px}
.facts li{font:500 1.2rem/1.35 Oswald,sans-serif;border-left:4px solid var(--y);padding-left:14px}
section{padding:72px 0}
.grey{background:#f3f3f1}
.three{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:28px}
.card{background:#fff;border-radius:10px;overflow:hidden;box-shadow:0 4px 18px rgba(0,0,0,.1)}
.card img{width:100%%;aspect-ratio:4/3;object-fit:cover}
.card div{padding:20px 22px 24px}
.intro{max-width:760px}
.split{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:48px;margin-top:32px;align-items:start}
.roles{list-style:none}
.roles li{border-top:1px solid #444;padding:22px 0}
.roles h3{color:var(--y)}
.split>img{width:100%%;aspect-ratio:4/5;object-fit:cover;border-radius:10px;margin-top:22px}
.local{display:flex;align-items:center;gap:24px;flex-wrap:wrap}
.local img{width:150px;height:150px;border-radius:50%%;object-fit:cover;object-position:50%% 30%%;background:#fff;border:4px solid var(--y)}
.local h2{margin-bottom:6px}
.net{list-style:none;display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}
.net a{display:block;border:2px solid var(--ink);border-radius:30px;padding:8px 22px;font:500 1.1rem Oswald,sans-serif;text-decoration:none;background:#fff}
.net a:hover{background:var(--y)}
.contact p{max-width:680px;margin-bottom:26px}
.contact dl{display:grid;grid-template-columns:auto 1fr;gap:6px 20px;margin-top:30px}
.contact dt{color:#bdbdbd}
.contact dd a{display:inline-block;color:var(--y)}
address{font-style:normal;margin-top:14px}
footer{font-size:.85rem;padding:24px 0;color:#444}
@media (max-width:860px){
.hero,.split{grid-template-columns:minmax(0,1fr);gap:28px}
.three{grid-template-columns:minmax(0,1fr)}
.facts{grid-template-columns:minmax(0,1fr);gap:14px}
.split>img{aspect-ratio:4/3;margin-top:0}
.logo{width:64px;height:64px}
section{padding:52px 0}
}
"""


def img(a, name, alt, sizes, w=1600, h=1200, lazy=True):
    extra = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    big = 1024 if name == "karton" else 1600  # bronfoto karton is 1024 px breed
    return (f'<img src="{a}{name}-800.webp" srcset="{a}{name}-800.webp 800w, {a}{name}-1600.webp {big}w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{html.escape(alt)}"{extra}>')


def page(cc, key):
    t = T[key]
    e = html.escape
    a = "../assets/" if t["path"] else "assets/"
    keys = SITES[cc]
    alts = "".join(f'<link rel="alternate" hreflang="{T[k]["lang"]}" href="{url(cc, T[k]["path"])}">' for k in keys)
    alts += f'<link rel="alternate" hreflang="x-default" href="{url(cc, "en/")}">'
    switch = "".join(
        f'<a href="{url_rel(t["path"], T[k]["path"])}" lang="{T[k]["lang"]}" hreflang="{T[k]["lang"]}" '
        f'aria-label="{T[k]["og"]}"{" aria-current=\"page\"" if k == key else ""}>{T[k]["label"]}</a>'
        for k in keys)
    cards = "".join(
        f'<li class="card">{img(a, n, t["alt_" + al], "(max-width:860px) 100vw, 380px")}<div><h3>{e(h)}</h3><p>{e(p)}</p></div></li>'
        for (h, p), n, al in zip(t["cards"], ["staging", "verhuur", "karton"], ["stag", "rent", "card"]))
    roles = "".join(f"<li><h3>{e(h)}</h3><p>{e(p)}</p></li>" for h, p in t["roles"])
    local = ""
    if cc == "lu":
        local = (f'<section aria-labelledby="local"><div class="wrap local">'
                 f'<img src="{a}virginie.webp" width="400" height="410" loading="lazy" alt="{e(t["alt_virg"])}">'
                 f'<div><h2 id="local">{e(t["h_local"])}</h2><p>{e(t["local"])}</p></div></div></section>')
    be, eu = main_links(key)
    links = [("be", be), ("es", "https://styleathome.es/"), ("eu", eu)]
    links += [(o, sibling(cc, o, key)) for o in SITES if o != cc]
    net = "".join(f'<li><a href="{u}">{e(t["countries"][c])}</a></li>' for c, u in links)
    mailto = f"mailto:{MAIL}?subject={quote(t['subject'])}"
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
{alts}
<link rel="icon" href="{a}logo.svg" type="image/svg+xml">
<style>{CSS % dict(a=a)}</style>
</head>
<body>
<a class="skip" href="#main">{e(t['skip'])}</a>
<header class="dark"><div class="wrap">
<img class="logo" src="{a}logo.svg" width="138" height="138" alt="Style at Home">
<nav aria-label="{e(t['langnav'])}"><span class="preview">preview</span>{switch}</nav>
</div></header>
<main id="main">
<div class="dark">
<div class="wrap hero">
<div>
<h1>{e(t['h1'])}</h1>
<p>{e(t['lead'])}</p>
<div class="acts"><a class="pill" href="#contact">{e(t['join'])}</a><a href="#services">{e(t['see'])}</a></div>
<p class="motto">{e(t['motto'])}</p>
</div>
{img(a, "hero", t['alt_hero'], "(max-width:860px) 100vw, 580px", lazy=False)}
</div>
<div class="wrap"><ul class="facts">{''.join(f'<li>{e(f)}</li>' for f in t['facts'])}</ul></div>
</div>
<section class="grey" id="services" aria-labelledby="do"><div class="wrap">
<h2 id="do">{e(t['h_do'])}</h2>
<ul class="three">{cards}</ul>
</div></section>
<section class="dark" aria-labelledby="partner"><div class="wrap">
<h2 id="partner">{e(t['h_partner'])}</h2>
<p class="intro">{e(t['partner_intro'])}</p>
<div class="split"><ul class="roles">{roles}</ul>{img(a, "partner", t['alt_part'], "(max-width:860px) 100vw, 480px")}</div>
</div></section>
{local}
<section class="grey" aria-labelledby="net"><div class="wrap">
<h2 id="net">{e(t['h_net'])}</h2>
<p class="intro">{e(t['net_intro'])}</p>
<ul class="net">{net}</ul>
</div></section>
<section class="dark contact" id="contact" aria-labelledby="ct"><div class="wrap">
<h2 id="ct">{e(t['h_contact'])}</h2>
<p>{e(t['contact'])}</p>
<a class="pill" href="{mailto}">{e(t['mail_btn'])}</a>
<dl><dt>{e(t['mail_label'])}</dt><dd><a href="{mailto}">{MAIL}</a></dd><dt>{e(t['tel_label'])}</dt><dd><a href="tel:{TEL}">{TEL_TXT}</a></dd></dl>
<address>Style at Home · Aartselaar, {e(t['countries']['be'])}</address>
</div></section>
</main>
<footer><div class="wrap">© 2026 MRS BV · BE0807.215.291</div></footer>
</body>
</html>
"""


def url_rel(here, there):
    """Relatieve link tussen taalversies van dezelfde site."""
    up = "../" if here else ""
    return (up + there) or "./"


DOCKERFILE = """FROM nginx:alpine
RUN printf 'server{listen 80;root /usr/share/nginx/html;index index.html;absolute_redirect off;gzip on;gzip_types image/svg+xml;add_header X-Robots-Tag "noindex, nofollow, noarchive" always;location /{try_files $uri $uri/ =404;}}' > /etc/nginx/conf.d/default.conf
COPY . /usr/share/nginx/html
RUN rm /usr/share/nginx/html/Dockerfile
"""


def main():
    for cc, keys in SITES.items():
        out = ROOT / f"sah-{cc}"
        shutil.rmtree(out, ignore_errors=True)
        (out / "assets").mkdir(parents=True)
        for f in ASSETS.iterdir():
            if f.name != "virginie.webp" or cc == "lu":
                shutil.copy(f, out / "assets" / f.name)
        for k in keys:
            d = out / T[k]["path"]
            d.mkdir(exist_ok=True)
            (d / "index.html").write_text(page(cc, k), encoding="utf-8")
        (out / "Dockerfile").write_text(DOCKERFILE)


if __name__ == "__main__":
    main()
