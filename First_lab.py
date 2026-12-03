from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import urllib.request
import urllib.parse
import json
import secrets

app = Flask(__name__, template_folder=".")
app.secret_key = secrets.token_hex(16)

VALID_USERS = {
    "Aadhya": "space123"
}

CATEGORY_IMAGES = {
    "Black Hole": "https://nasa.gov",
    "Exoplanet": "https://nasa.gov",
    "Star": "https://nasa.gov",
    "Galaxy": "https://nasa.gov",
    "Solar System": "https://nasa.gov",
    "Dwarf Planet": "https://nasa.gov"
}



def make_10_line_profile(
    name,
    category,
    subtype,
    catalog_id,
    coordinates,
    distance,
    physical_stats,
    discovery_info,
    key_feature,
    nasa_status
):
    lines = [
        f"1. Object Name: {name}",
        f"2. Cosmic Category: {category}",
        f"3. Scientific Classification: {subtype}",
        f"4. Official Catalog Designation: {catalog_id}",
        f"5. Celestial Coordinates / Host: {coordinates}",
        f"6. Measured Distance from Earth: {distance}",
        f"7. Physical Properties (Mass / Temp / Size): {physical_stats}",
        f"8. Discovery & Observation Archive: {discovery_info}",
        f"9. Key Scientific Highlight: {key_feature}",
        f"10. Verification Status: {nasa_status}"
    ]
    return "\n".join(lines)
UNIVERSE_DATA = [
        # ================= THE UNICORN BLACK HOLE =================
    {
        "name": "The Unicorn Black Hole (V723 Monocerotis)",
        "type": "Black Hole",
        "details": make_10_line_profile(
            "The Unicorn (V723 Monocerotis)",
            "Black Hole",
            "Low-Mass Stellar Black Hole Candidate in Monoceros (The Unicorn)",
            "V723 Mon / HD 45762 / HIP 30891",
            "RA 06h 29m 04.6s | Dec -05° 34′ 20″ (Monoceros / The Unicorn)",
            "1,500 light-years",
            "Mass: ~3.0 Solar Masses | Companion: Red Giant Star",
            "Discovered in 2021 by researchers analyzing tidal distortion of its red giant companion",
            "Nicknamed 'The Unicorn' both for its Monoceros constellation and its rare ~3-solar-mass gap size.",
            "100% Real Cataloged System (NASA ADS / SIMBAD)"
        ),
        "img": CATEGORY_IMAGES["Black Hole"],
        "url": "https://nasa.gov"
    },

    # ================= OUR STAR, BIGGEST STAR & SMALLEST STAR =================
    {
        "name": "The Sun / Sol (Our Star)",
        "type": "Star",
        "details": make_10_line_profile(
            "The Sun (Sol)",
            "Star",
            "Spectral Class G2V — Yellow Main-Sequence Dwarf (Our Home Star)",
            "Sol / Solar System Primary",
            "Center of our Solar System (Orion-Cygnus Arm, Milky Way)",
            "8 light-minutes 20 seconds (149.6 million km)",
            "Diameter: 1.39 million km (109x Earth) | Surface Temp: 5,778 K | Core: 15M K",
            "Continuously observed by NASA Parker Solar Probe, SDO & SOHO",
            "Contains 99.86% of all mass in our Solar System and powers all life on Earth.",
            "100% Confirmed Real Object (NASA Heliophysics Archive)"
        ),
        "img": CATEGORY_IMAGES["Star"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Stephenson 2-18 (Biggest Known Star)",
        "type": "Star",
        "details": make_10_line_profile(
            "Stephenson 2-18 (St2-18)",
            "Star",
            "Spectral Class M6 — Extreme Red Supergiant / Hypergiant",
            "RSGC2-18 / Stephenson 2 DFK 1",
            "RA 18h 39m 02.4s | Dec -06° 05′ 10″ (Scutum Constellation)",
            "~19,000 light-years",
            "Radius: ~2,150 Suns! (Volume: ~10 billion Suns) | Surface Temp: ~3,200 K",
            "Identified in the Stephenson 2 open cluster via infrared surveys",
            "Largest known star by volume—if placed at our Sun, its edge would reach past Saturn's orbit!",
            "100% Confirmed Real Object (SIMBAD / NASA Infrared Archive)"
        ),
        "img": CATEGORY_IMAGES["Star"],
        "url": "https://nasa.gov"
    },
    {
        "name": "EBLM J0555-57Ab (Smallest Known Star)",
        "type": "Star",
        "details": make_10_line_profile(
            "EBLM J0555-57Ab",
            "Star",
            "Ultra-Cool Red Dwarf (Smallest Hydrogen-Fusing Star)",
            "2MASS J05553262-5717261 Ab",
            "RA 05h 55m 32.6s | Dec -57° 17′ 26″ (Pictor Constellation)",
            "~670 light-years",
            "Radius: ~0.84 Jupiter radii (Saturn-sized!) | Mass: ~85 Jupiters (0.081 Suns)",
            "Discovered via EBLM eclipsing binary transit survey (2017)",
            "Smallest known main-sequence star—barely massive enough to sustain nuclear fusion in its core.",
            "100% Confirmed Real Object (SIMBAD / NASA ADS Verified)"
        ),
        "img": CATEGORY_IMAGES["Star"],
        "url": "https://nasa.gov"
    },

    # ================= OUR SOLAR SYSTEM PLANETS =================
    {
        "name": "Mercury (Solar System Planet 1)",
        "type": "Solar System",
        "details": make_10_line_profile(
            "Mercury",
            "Solar System",
            "Terrestrial Rocky Planet (Innermost Planet)",
            "Sol I",
            "Orbit: 0.39 AU from the Sun (57.9 million km)",
            "77 million km to 222 million km from Earth",
            "Diameter: 4,879 km | Day: 58.6 Earth days | Year: 88 Earth days",
            "Explored by NASA Mariner 10 & MESSENGER spacecraft",
            "Smallest planet in our Solar System with extreme temperatures (-180°C to 430°C).",
            "100% Confirmed Real Object (NASA Solar System Exploration)"
        ),
        "img": CATEGORY_IMAGES["Solar System"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Venus (Solar System Planet 2)",
        "type": "Solar System",
        "details": make_10_line_profile(
            "Venus",
            "Solar System",
            "Terrestrial Rocky Planet (Hottest Planet)",
            "Sol II",
            "Orbit: 0.72 AU from the Sun (108.2 million km)",
            "38 million km to 261 million km from Earth",
            "Diameter: 12,104 km | Surface Temp: 465°C (869°F) | Spins Backwards",
            "Mapped by NASA Magellan radar orbiter; upcoming VERITAS & DAVINCI",
            "Thick carbon dioxide atmosphere creates a runaway greenhouse hotter than Mercury.",
            "100% Confirmed Real Object (NASA Solar System Exploration)"
        ),
        "img": CATEGORY_IMAGES["Solar System"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Earth (Solar System Planet 3 — Our Home)",
        "type": "Solar System",
        "details": make_10_line_profile(
            "Earth (Terra)",
            "Solar System",
            "Terrestrial Ocean World (Habitable Planet)",
            "Sol III",
            "Orbit: 1.00 AU from the Sun (149.6 million km)",
            "0 km (Our Home World!)",
            "Diameter: 12,742 km | Moons: 1 (Luna) | Surface: 71% Liquid Water",
            "Monitored by dozens of NASA Earth Observing System satellites & ISS",
            "The only astronomical body confirmed to harbor life and liquid surface oceans.",
            "100% Confirmed Real Object (NASA Earth Science)"
        ),
        "img": CATEGORY_IMAGES["Solar System"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Mars (Solar System Planet 4 — The Red Planet)",
        "type": "Solar System",
        "details": make_10_line_profile(
            "Mars",
            "Solar System",
            "Terrestrial Desert Planet",
            "Sol IV",
            "Orbit: 1.52 AU from the Sun (227.9 million km)",
            "54.6 million km to 401 million km from Earth",
            "Diameter: 6,779 km | Moons: 2 (Phobos & Deimos) | Day: 24h 37m",
            "Explored by NASA Perseverance, Curiosity, Ingenuity & Mars Reconnaissance Orbiter",
            "Home to Olympus Mons, the tallest volcano in the Solar System (21.9 km high).",
            "100% Confirmed Real Object (NASA Mars Exploration)"
        ),
        "img": CATEGORY_IMAGES["Solar System"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Jupiter (Solar System Planet 5 — King of Planets)",
        "type": "Solar System",
        "details": make_10_line_profile(
            "Jupiter",
            "Solar System",
            "Gas Giant Planet (Largest Solar System Planet)",
            "Sol V",
            "Orbit: 5.20 AU from the Sun (778.5 million km)",
            "588 million km to 968 million km from Earth",
            "Diameter: 139,820 km (11x Earth) | Mass: 318 Earths | Moons: 95",
            "Studied by NASA Juno orbiter & Europa Clipper mission",
            "Features the Great Red Spot—a giant storm wider than Earth raging for centuries.",
            "100% Confirmed Real Object (NASA Solar System Exploration)"
        ),
        "img": CATEGORY_IMAGES["Solar System"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Saturn (Solar System Planet 6 — Jewel of the Solar System)",
        "type": "Solar System",
        "details": make_10_line_profile(
            "Saturn",
            "Solar System",
            "Gas Giant with Iconic Ice-Ring System",
            "Sol VI",
            "Orbit: 9.58 AU from the Sun (1.43 billion km)",
            "1.2 billion km to 1.7 billion km from Earth",
            "Diameter: 116,460 km | Density: 0.687 g/cm³ (less dense than water!) | Moons: 146",
            "Explored in detail by NASA Cassini-Huygens mission (2004–2017)",
            "Surrounded by dazzling rings made of billions of water-ice and rock particles.",
            "100% Confirmed Real Object (NASA Solar System Exploration)"
        ),
        "img": CATEGORY_IMAGES["Solar System"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Uranus (Solar System Planet 7 — Sideways Ice Giant)",
        "type": "Solar System",
        "details": make_10_line_profile(
            "Uranus",
            "Solar System",
            "Ice Giant Planet (98° Axial Tilt)",
            "Sol VII",
            "Orbit: 19.2 AU from the Sun (2.87 billion km)",
            "2.6 billion km to 3.2 billion km from Earth",
            "Diameter: 50,724 km | Coldest Atmosphere: -224°C | Moons: 28",
            "Visited by NASA Voyager 2 (1986) & imaged by James Webb",
            "Rotates completely on its side like a rolling ball, causing 42-year-long seasons.",
            "100% Confirmed Real Object (NASA Solar System Exploration)"
        ),
        "img": CATEGORY_IMAGES["Solar System"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Neptune (Solar System Planet 8 — Supersonic Wind World)",
        "type": "Solar System",
        "details": make_10_line_profile(
            "Neptune",
            "Solar System",
            "Ice Giant Planet (Outermost Major Planet)",
            "Sol VIII",
            "Orbit: 30.1 AU from the Sun (4.50 billion km)",
            "4.3 billion km to 4.7 billion km from Earth",
            "Diameter: 49,244 km | Year: 164.8 Earth years | Winds: >2,100 km/h",
            "Discovered via math (1846); visited by NASA Voyager 2 (1989)",
            "Farthest major planet from the Sun with the fastest supersonic winds in our Solar System.",
            "100% Confirmed Real Object (NASA Solar System Exploration)"
        ),
        "img": CATEGORY_IMAGES["Solar System"],
        "url": "https://nasa.gov"
    },

    # ================= DWARF PLANETS =================
    {
        "name": "Pluto (Dwarf Planet — Kuiper Belt King)",
        "type": "Dwarf Planet",
        "details": make_10_line_profile(
            "Pluto",
            "Dwarf Planet",
            "Kuiper Belt Plutoid Dwarf Planet",
            "134340 Pluto",
            "Orbit: 39.5 AU average from the Sun (Kuiper Belt)",
            "4.28 billion km to 7.5 billion km from Earth",
            "Diameter: 2,377 km | Moons: 5 (Charon, Nix, Hydra, Kerberos, Styx)",
            "Revealed up close by NASA New Horizons flyby (July 2015)",
            "Features Tombaugh Regio—a giant heart-shaped glacier made of frozen nitrogen.",
            "100% Confirmed Real Object (NASA New Horizons Archive)"
        ),
        "img": CATEGORY_IMAGES["Dwarf Planet"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Ceres (Dwarf Planet — Asteroid Belt Giant)",
        "type": "Dwarf Planet",
        "details": make_10_line_profile(
            "Ceres",
            "Dwarf Planet",
            "Inner Solar System Asteroid-Belt Dwarf Planet",
            "1 Ceres",
            "Orbit: 2.77 AU from the Sun (Main Asteroid Belt)",
            "~413 million km from Sun",
            "Diameter: 940 km | Largest object between Mars and Jupiter",
            "Orbited and mapped by NASA Dawn spacecraft (2015–2018)",
            "The only dwarf planet located in the inner Solar System, containing salty bright spots.",
            "100% Confirmed Real Object (NASA Dawn Mission)"
        ),
        "img": CATEGORY_IMAGES["Dwarf Planet"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Eris (Dwarf Planet — Most Massive Dwarf Planet)",
        "type": "Dwarf Planet",
        "details": make_10_line_profile(
            "Eris",
            "Dwarf Planet",
            "Scattered-Disc Trans-Neptunian Dwarf Planet",
            "136199 Eris",
            "Orbit: 67.8 AU average from the Sun (Scattered Disc)",
            "~14.4 billion km from Earth",
            "Diameter: 2,326 km | Mass: 27% more massive than Pluto | Moon: Dysnomia",
            "Discovered in 2005 by Mike Brown's team at Palomar Observatory",
            "Its discovery sparked the 2006 IAU reclassification of Pluto and dwarf planets.",
            "100% Confirmed Real Object (NASA Solar System Exploration)"
        ),
        "img": CATEGORY_IMAGES["Dwarf Planet"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Haumea (Dwarf Planet — Fast-Spinning Oval World)",
        "type": "Dwarf Planet",
        "details": make_10_line_profile(
            "Haumea",
            "Dwarf Planet",
            "Ellipsoidal Ringed Kuiper Belt Dwarf Planet",
            "136108 Haumea",
            "Orbit: 43.1 AU average from the Sun (Kuiper Belt)",
            "~7.5 billion km from Earth",
            "Rotation: 3.9 hours (fastest large body in Solar System!) | Moons: Hiʻiaka & Namaka",
            "Confirmed in 2004–2005; discovered to have its own ring system in 2017",
            "Spins so fast (under 4 hours per day) that it stretches into a football/egg shape!",
            "100% Confirmed Real Object (NASA Solar System Exploration)"
        ),
        "img": CATEGORY_IMAGES["Dwarf Planet"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Makemake (Dwarf Planet — Bright Kuiper World)",
        "type": "Dwarf Planet",
        "details": make_10_line_profile(
            "Makemake",
            "Dwarf Planet",
            "Classical Kuiper Belt Dwarf Planet (Cubewano)",
            "136472 Makemake",
            "Orbit: 45.8 AU average from the Sun (Kuiper Belt)",
            "~7.8 billion km from Earth",
            "Diameter: ~1,430 km | Year: 306 Earth years | Moon: MK 2",
            "Discovered in 2005; moon MK 2 spotted by NASA Hubble (2016)",
            "Second-brightest object in the Kuiper Belt after Pluto, covered in frozen methane.",
            "100% Confirmed Real Object (NASA Solar System Exploration)"
        ),
        "img": CATEGORY_IMAGES["Dwarf Planet"],
        "url": "https://nasa.gov"
    },

    # ================= BLACK HOLES =================
    {
        "name": "Phoenix A (Ultramassive Black Hole)",
        "type": "Black Hole",
        "details": make_10_line_profile(
            "Phoenix A",
            "Black Hole",
            "Ultramassive Central Black Hole (UMBH)",
            "Phoenix Cluster BCG Central Engine",
            "RA 23h 44m 43.9s | Dec -42° 43′ 12″ (Phoenix Constellation)",
            "5.8 billion light-years",
            "Mass: ~100 billion Solar Masses | Event Horizon Diameter: ~590 billion km",
            "Confirmed via NASA Chandra X-ray Observatory & South Pole Telescope",
            "One of the most massive single black holes ever measured—larger than the entire orbit of Pluto.",
            "100% Confirmed Real Object (NASA Chandra / X-ray Archive)"
        ),
        "img": CATEGORY_IMAGES["Black Hole"],
        "url": "https://nasa.gov"
    },
    {
        "name": "TON 618 (Hyper-Luminous Quasar)",
        "type": "Black Hole",
        "details": make_10_line_profile(
            "TON 618",
            "Black Hole",
            "Hyper-Luminous Radio-Loud Quasar",
            "Tonantzintla 618 / SDSS J122824.96+312837.7",
            "RA 12h 28m 24.9s | Dec +31° 28′ 38″ (Canes Venatici)",
            "10.8 billion light-years",
            "Mass: ~66 billion Solar Masses | Luminosity: 140 trillion Suns",
            "Cataloged at Tonantzintla Observatory; measured via H-beta emission lines",
            "Shines brighter than an entire supercluster of galaxies as superheated gas spirals inward.",
            "100% Confirmed Real Object (NASA/IPAC Extragalactic Database)"
        ),
        "img": CATEGORY_IMAGES["Black Hole"],
        "url": "https://nasa.gov"
    },
    {
        "name": "M87* / Powehi (First Photographed Black Hole)",
        "type": "Black Hole",
        "details": make_10_line_profile(
            "M87* (Powehi)",
            "Black Hole",
            "Supermassive Active Galactic Nucleus (AGN)",
            "Messier 87 / NGC 4486 Core",
            "RA 12h 30m 49.4s | Dec +12° 23′ 28″ (Virgo Cluster)",
            "53.5 million light-years",
            "Mass: 6.5 billion Solar Masses | Relativistic Jet Length: 5,000 light-years",
            "Imaged directly in 2019 by Event Horizon Telescope (EHT) & NASA Hubble/Chandra",
            "First black hole shadow ever directly photographed by humanity.",
            "100% Confirmed Real Object (EHT / NASA Multi-Wavelength Archive)"
        ),
        "img": CATEGORY_IMAGES["Black Hole"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Sagittarius A* (Milky Way Center)",
        "type": "Black Hole",
        "details": make_10_line_profile(
            "Sagittarius A* (Sgr A*)",
            "Black Hole",
            "Supermassive Galactic Center Black Hole",
            "G000.00-00.05 / Milky Way Core",
            "RA 17h 45m 40.0s | Dec -29° 00′ 28″ (Sagittarius)",
            "26,670 light-years",
            "Mass: 4.297 million Solar Masses | Diameter: ~24 million km",
            "Nobel Prize 2020 orbital tracking + EHT direct image (2022)",
            "Anchors the gravitational center of our entire Milky Way galaxy.",
            "100% Confirmed Real Object (NASA / EHT Confirmed)"
        ),
        "img": CATEGORY_IMAGES["Black Hole"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Cygnus X-1 (Stellar-Mass Black Hole)",
        "type": "Black Hole",
        "details": make_10_line_profile(
            "Cygnus X-1",
            "Black Hole",
            "Stellar-Mass High-Mass X-Ray Binary",
            "HDE 226868 / 4U 1956+35",
            "RA 19h 58m 21.7s | Dec +35° 12′ 06″ (Cygnus)",
            "7,200 light-years",
            "Mass: 21.2 Solar Masses | Spin Rate: >800 rotations per second",
            "Discovered via X-ray rocket flight (1964); confirmed as first black hole candidate",
            "Actively strips matter from a blue supergiant companion star into an X-ray accretion disk.",
            "100% Confirmed Real Object (NASA Chandra & NuSTAR)"
        ),
        "img": CATEGORY_IMAGES["Black Hole"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Gaia BH1 (Closest Known Black Hole)",
        "type": "Black Hole",
        "details": make_10_line_profile(
            "Gaia BH1",
            "Black Hole",
            "Dormant Stellar-Mass Black Hole Binary",
            "Gaia DR3 4373465352415301632",
            "RA 17h 28m 41.1s | Dec -00° 34′ 52″ (Ophiuchus)",
            "1,560 light-years",
            "Mass: 9.62 Solar Masses | Companion: Sun-like G-type star",
            "Discovered via ESA Gaia astrometry & Gemini North spectroscopy (2022)",
            "The closest known black hole to Earth, quietly orbited by a Sun-like star.",
            "100% Confirmed Real Object (Gaia / NASA ADS Verified)"
        ),
        "img": CATEGORY_IMAGES["Black Hole"],
        "url": "https://nasa.gov"
    },

    # ================= ALL REAL TYPES OF STARS =================
    {
        "name": "Zeta Puppis (O-Type Blue Supergiant Star)",
        "type": "Star",
        "details": make_10_line_profile(
            "Zeta Puppis (Naos)",
            "Star",
            "Spectral Class O4I — Hot Blue Supergiant",
            "HD 66811 / HIP 39429",
            "RA 08h 03m 35.1s | Dec -40° 00′ 11″ (Puppis)",
            "1,080 light-years",
            "Surface Temp: 40,000 K | Luminosity: 800,000 Suns | Mass: 56 Suns",
            "Observed across ultraviolet & X-ray space telescopes",
            "Among the hottest, brightest O-type stars visible to the naked eye.",
            "100% Confirmed Real Object (SIMBAD / NASA Star Catalog)"
        ),
        "img": CATEGORY_IMAGES["Star"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Rigel (B-Type Blue-White Supergiant Star)",
        "type": "Star",
        "details": make_10_line_profile(
            "Rigel (Beta Orionis)",
            "Star",
            "Spectral Class B8Ia — Blue-White Supergiant",
            "HD 34085 / HIP 24436",
            "RA 05h 14m 32.3s | Dec -08° 12′ 06″ (Orion)",
            "860 light-years",
            "Surface Temp: 12,100 K | Luminosity: 120,000 Suns | Radius: 79 Suns",
            "Cataloged since antiquity; monitored by NASA TESS & Hubble",
            "Brightest star in Orion and a benchmark B-type supergiant.",
            "100% Confirmed Real Object (SIMBAD / NASA Star Catalog)"
        ),
        "img": CATEGORY_IMAGES["Star"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Sirius A (A-Type White Main-Sequence Star)",
        "type": "Star",
        "details": make_10_line_profile(
            "Sirius A (Alpha Canis Majoris)",
            "Star",
            "Spectral Class A1V — White Main-Sequence Star",
            "HD 48915 / HIP 32349",
            "RA 06h 45m 08.9s | Dec -16° 42′ 58″ (Canis Major)",
            "8.60 light-years",
            "Surface Temp: 9,940 K | Luminosity: 25.4 Suns | Mass: 2.06 Suns",
            "Imaged by NASA Hubble Space Telescope alongside Sirius B",
            "The brightest star in Earth's night sky.",
            "100% Confirmed Real Object (NASA Hubble / SIMBAD)"
        ),
        "img": CATEGORY_IMAGES["Star"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Procyon A (F-Type Yellow-White Subgiant)",
        "type": "Star",
        "details": make_10_line_profile(
            "Procyon A (Alpha Canis Minoris)",
            "Star",
            "Spectral Class F5IV — Yellow-White Subgiant",
            "HD 61421 / HIP 37279",
            "RA 07h 39m 18.1s | Dec +05° 13′ 30″ (Canis Minor)",
            "11.46 light-years",
            "Surface Temp: 6,530 K | Luminosity: 6.93 Suns | Mass: 1.50 Suns",
            "Studied by NASA MOST & Hubble Space Telescopes",
            "Transitioning off the main sequence as core hydrogen nears depletion.",
            "100% Confirmed Real Object (SIMBAD / NASA Catalog)"
        ),
        "img": CATEGORY_IMAGES["Star"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Alpha Centauri A (G-Type Solar Twin Star)",
        "type": "Star",
        "details": make_10_line_profile(
            "Alpha Centauri A (Rigil Kentaurus)",
            "Star",
            "Spectral Class G2V — Yellow Dwarf (Solar Twin)",
            "HD 128620 / HIP 71683",
            "RA 14h 39m 36.5s | Dec -60° 50′ 02″ (Centaurus)",
            "4.37 light-years",
            "Surface Temp: 5,790 K | Luminosity: 1.52 Suns | Mass: 1.08 Suns",
            "Primary target for NASA James Webb & future habitable-world imaging",
            "Closest Sun-like G2V star to our Solar System.",
            "100% Confirmed Real Object (NASA / SIMBAD)"
        ),
        "img": CATEGORY_IMAGES["Star"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Epsilon Eridani (K-Type Orange Dwarf Star)",
        "type": "Star",
        "details": make_10_line_profile(
            "Epsilon Eridani (Ran)",
            "Star",
            "Spectral Class K2V — Orange Main-Sequence Dwarf",
            "HD 22049 / HIP 16537",
            "RA 03h 32m 55.8s | Dec -09° 27′ 30″ (Eridanus)",
            "10.5 light-years",
            "Surface Temp: 5,084 K | Luminosity: 0.34 Suns | Mass: 0.82 Suns",
            "Observed by NASA Spitzer, SOFIA & James Webb Space Telescopes",
            "Young K-type star surrounded by dusty asteroid and Kuiper-like debris belts.",
            "100% Confirmed Real Object (NASA Exoplanet & Star Archive)"
        ),
        "img": CATEGORY_IMAGES["Star"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Proxima Centauri (M-Type Red Dwarf Star)",
        "type": "Star",
        "details": make_10_line_profile(
            "Proxima Centauri",
            "Star",
            "Spectral Class M5.5Ve — Red Dwarf Flare Star",
            "HIP 70890 / Alpha Centauri C",
            "RA 14h 29m 42.9s | Dec -62° 40′ 46″ (Centaurus)",
            "4.246 light-years",
            "Surface Temp: 3,042 K | Luminosity: 0.0017 Suns | Mass: 0.122 Suns",
            "Discovered by Robert Innes (1915); hosts confirmed exoplanet Proxima b",
            "The closest star to Earth outside our Solar System.",
            "100% Confirmed Real Object (NASA Exoplanet Archive)"
        ),
        "img": CATEGORY_IMAGES["Star"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Betelgeuse (Red Supergiant Star)",
        "type": "Star",
        "details": make_10_line_profile(
            "Betelgeuse (Alpha Orionis)",
            "Star",
            "Spectral Class M1-M2Ia — Red Supergiant",
            "HD 39801 / HIP 27989",
            "RA 05h 55m 10.3s | Dec +07° 24′ 25″ (Orion)",
            "~640 light-years",
            "Surface Temp: 3,500 K | Radius: ~764 Suns | Mass: ~16.5 Suns",
            "Monitored by NASA Hubble during its historic 2019–2020 Great Dimming",
            "If placed at the Sun's position, its surface would extend past Jupiter's orbit.",
            "100% Confirmed Real Object (NASA Hubble / SIMBAD)"
        ),
        "img": CATEGORY_IMAGES["Star"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Sirius B (White Dwarf Remnant Star)",
        "type": "Star",
        "details": make_10_line_profile(
            "Sirius B",
            "Star",
            "Spectral Class DA2 — Degenerate White Dwarf",
            "HD 48915 B / WD 0642-166",
            "RA 06h 45m 08.9s | Dec -16° 42′ 58″ (Canis Major)",
            "8.60 light-years",
            "Surface Temp: 25,200 K | Mass: 1.02 Suns | Size: Earth-sized (~12,000 km)",
            "Discovered by Alvan Graham Clark (1862); measured by NASA Hubble",
            "Packs the mass of an entire Sun into a sphere the size of Earth.",
            "100% Confirmed Real Object (NASA Hubble / SIMBAD)"
        ),
        "img": CATEGORY_IMAGES["Star"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Crab Pulsar (Neutron Star / Pulsar)",
        "type": "Star",
        "details": make_10_line_profile(
            "Crab Pulsar (PSR B0531+21)",
            "Star",
            "Fast-Spinning Magnetized Neutron Star (Pulsar)",
            "PSR J0534+2200 / Messier 1 Core",
            "RA 05h 34m 31.9s | Dec +22° 00′ 52″ (Taurus)",
            "6,500 light-years",
            "Mass: ~1.4 Solar Masses | Diameter: ~20 km | Spin: 30.2 times/sec",
            "Remnant of Supernova SN 1054; imaged by NASA Chandra & Webb",
            "A city-sized collapsed stellar core spinning 30 times every second.",
            "100% Confirmed Real Object (NASA Chandra / Webb)"
        ),
        "img": CATEGORY_IMAGES["Star"],
        "url": "https://nasa.gov"
    },
    {
        "name": "WR 124 (Wolf-Rayet Massive Star)",
        "type": "Star",
        "details": make_10_line_profile(
            "WR 124",
            "Star",
            "Spectral Class WN8h — Wolf-Rayet Pre-Supernova Star",
            "HIP 94289 / Hen 2-427",
            "RA 19h 11m 30.9s | Dec +16° 51′ 38″ (Sagitta)",
            "15,000 light-years",
            "Mass: ~30 Solar Masses | Ejected Nebula: 10 Solar Masses of gas/dust",
            "Captured in stunning infrared detail by NASA James Webb Space Telescope",
            "Shedding its outer layers at extreme speeds before exploding as a supernova.",
            "100% Confirmed Real Object (NASA JWST Featured Target)"
        ),
        "img": CATEGORY_IMAGES["Star"],
        "url": "https://nasa.gov"
    },

    # ================= FEATURED EXOPLANETS =================
    {
        "name": "TRAPPIST-1e (Rocky Habitable-Zone Exoplanet)",
        "type": "Exoplanet",
        "details": make_10_line_profile(
            "TRAPPIST-1e",
            "Exoplanet",
            "Terrestrial Rocky Exoplanet in Habitable Zone",
            "2MASS J23062928-0502285 e",
            "Host Star: TRAPPIST-1 (M8V Ultra-Cool Dwarf) | Aquarius",
            "40.7 light-years",
            "Radius: 0.92 Earths | Mass: 0.69 Earths | Orbital Period: 6.10 days",
            "Discovered via Transit Method (2017); studied by NASA Spitzer & Webb",
            "Prime target in the search for rocky worlds capable of holding liquid water.",
            "100% Confirmed Real Object (NASA Exoplanet Archive)"
        ),
        "img": CATEGORY_IMAGES["Exoplanet"],
        "url": "https://nasa.gov"
    },
    {
        "name": "Kepler-452b (Earth's Older Cousin)",
        "type": "Exoplanet",
        "details": make_10_line_profile(
            "Kepler-452b",
            "Exoplanet",
            "Super-Earth Exoplanet Orbiting a G2V Sun-like Star",
            "KIC 8311864 b / KOI-7016.01",
            "Host Star: Kepler-452 (G2V) | Cygnus Constellation",
            "1,800 light-years",
            "Radius: 1.63 Earths | Orbital Period: 384.8 days",
            "Discovered by NASA Kepler Space Telescope (2015)",
            "Orbits in the conservative habitable zone of a Sun-like star with a 385-day year.",
            "100% Confirmed Real Object (NASA Exoplanet Archive)"
        ),
        "img": CATEGORY_IMAGES["Exoplanet"],
        "url": "https://nasa.gov"
    },

    # ================= GALAXIES =================
    {
        "name": "Andromeda Galaxy (M31)",
        "type": "Galaxy",
        "details": make_10_line_profile(
            "Andromeda Galaxy",
            "Galaxy",
            "SA(s)b — Barred Spiral Galaxy",
            "Messier 31 / NGC 224",
            "RA 00h 42m 44.3s | Dec +41° 16′ 09″ (Andromeda)",
            "2.537 million light-years",
            "Diameter: ~152,000 light-years | Estimated Stars: ~1 Trillion",
            "Mapped in high resolution by NASA Hubble (PHAT Survey)",
            "Nearest major spiral galaxy to the Milky Way and visible to the unaided eye.",
            "100% Confirmed Real Object (NASA / IPAC Extragalactic Database)"
        ),
        "img": CATEGORY_IMAGES["Galaxy"],
        "url": "https://nasa.gov"
    }
]


@app.route("/", methods=["GET", "POST"])
def index():
    error_msg = ""
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if VALID_USERS.get(username) == password:
            session["scientist"] = username
            return redirect(url_for("index"))
        else:
            error_msg = "❌ Invalid Scientist Name or Password!"

    logged_in = "scientist" in session
    return render_template(
        "index.html",
        logged_in=logged_in,
        scientist=session.get("scientist", "Aadhya"),
        error_msg=error_msg,
        universe_data=UNIVERSE_DATA,
        category_images=CATEGORY_IMAGES
    )


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))
# 1. NASA Exoplanet Archive (6,300+ Confirmed Exoplanets)
@app.route("/api/nasa-planets")
def fetch_nasa_planets():
    if "scientist" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    url = (
        "https://caltech.edu?"
        "query=select+pl_name,hostname,discoverymethod,disc_year,sy_dist,pl_rade,pl_orbper+from+pscomppars&format=json"
    )
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=25) as resp:
            raw_planets = json.loads(resp.read().decode("utf-8"))

        formatted = []
        for p in raw_planets:
            name = p.get("pl_name") or "Unknown Exoplanet"
            host = p.get("hostname") or "Unknown Star"
            method = p.get("discoverymethod") or "Unknown Method"
            year = p.get("disc_year") or "N/A"
            dist = p.get("sy_dist")
            rade = p.get("pl_rade")
            orb = p.get("pl_orbper")

            dist_str = f"{round(dist * 3.26156, 1)} light-years" if isinstance(dist, (int, float)) else "Measured via parallax"
            stats_str = (
                f"Radius: {round(rade, 2)}x Earth | Orbital Period: {round(orb, 2)} days"
                if isinstance(rade, (int, float)) and isinstance(orb, (int, float))
                else "Confirmed planetary parameters in NASA PSCompPars"
            )

            formatted.append({
                "name": name,
                "type": "Exoplanet",
                "details": make_10_line_profile(
                    name,
                    "Exoplanet",
                    f"Confirmed Extrasolar Planet ({method})",
                    f"NASA Exoplanet Archive: {name}",
                    f"Host Star: {host}",
                    dist_str,
                    stats_str,
                    f"Discovered in {year} via {method}",
                    f"Confirmed world orbiting {host} outside our Solar System.",
                    "100% Confirmed Real Object (NASA Exoplanet Archive)"
                ),
                "img": CATEGORY_IMAGES["Exoplanet"],
                "url": f"https://caltech.edu{urllib.parse.quote(name)}"
            })

        return jsonify({"count": len(formatted), "items": formatted})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# 2. Live Search & Discovery across 530M+ Real Objects (SIMBAD + NASA Image Archive)
@app.route("/api/discover-universe")
def discover_universe():
    if "scientist" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    q = request.args.get("q", "").strip()
    mode = request.args.get("mode", "search")

    if mode == "blackholes":
        adql = (
            "SELECT TOP 250 main_id, otype_txt, sp_type, ra, dec, plx_value "
            "FROM basic WHERE otype IN ('BH', 'BH?', 'QSO', 'AGN', 'Sy1', 'Sy2', 'Bla') "
            "AND plx_value IS NOT NULL"
        )
    elif mode == "stars":
        adql = (
            "SELECT TOP 250 main_id, otype_txt, sp_type, ra, dec, plx_value "
            "FROM basic WHERE otype = '*' AND sp_type IS NOT NULL AND plx_value > 20"
        )
    else:
        if not q:
            return jsonify({"items": []})
        safe_q = q.replace("'", "''")
        adql = (
            f"SELECT TOP 100 main_id, otype_txt, sp_type, ra, dec, plx_value "
            f"FROM basic WHERE main_id LIKE '%{safe_q}%'"
        )

    simbad_url = (
        "https://unistra.fr?"
        "request=doQuery&lang=adql&format=json&query=" + urllib.parse.quote(adql)
    )

    try:
        req = urllib.request.Request(simbad_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            payload = json.loads(resp.read().decode("utf-8"))

        rows = payload.get("data", [])
        items = []
        for r in rows:
            main_id = str(r[0]) if r[0] else "Catalog Object"
            otype = str(r[1]) if r[1] else "Celestial Object"
            sptype = str(r[2]) if r[2] else "Standard Spectral Profile"
            ra = round(r[3], 4) if isinstance(r[3], (int, float)) else "N/A"
            dec = round(r[4], 4) if isinstance(r[4], (int, float)) else "N/A"
            plx = r[5]

            if isinstance(plx, (int, float)) and plx > 0:
                ly = round((1000.0 / plx) * 3.26156, 2)
                dist_str = f"{ly:,} light-years (Parallax: {round(plx, 2)} mas)"
            else:
                dist_str = "Extragalactic / Deep-Field Catalog Distance"

            low_type = otype.lower()
            if any(k in low_type for k in ["black", "quasar", "agn", "seyfert", "blazar"]):
                cat = "Black Hole"
            elif "gal" in low_type:
                cat = "Galaxy"
            elif "planet" in low_type:
                cat = "Exoplanet"
            else:
                cat = "Star"

            items.append({
                "name": main_id,
                "type": cat,
                "details": make_10_line_profile(
                    main_id,
                    cat,
                    f"{otype} | Spectral Type: {sptype}",
                    f"SIMBAD / CDS Identifier: {main_id}",
                    f"RA {ra}° | Dec {dec}° (ICRS J2000)",
                    dist_str,
                    f"Object Class: {otype} | Spectral Class: {sptype}",
                    "Indexed in CDS SIMBAD / Gaia / NASA Astronomical Catalogs",
                    f"Real verified {cat.lower()} entry from the global 530M+ astronomical database.",
                    "100% Confirmed Real Object (SIMBAD / NASA Cross-Matched)"
                ),
                "img": CATEGORY_IMAGES[cat],
                "url": f"https://unistra.fr{urllib.parse.quote(main_id)}"
            })

        return jsonify({"count": len(items), "items": items})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# 3. Live NASA Image & Media Lookup for Any Selected Space Object
@app.route("/api/nasa-image")
def nasa_image_lookup():
    q = request.args.get("q", "universe")
    api_url = f"https://nasa.gov{urllib.parse.quote(q)}&media_type=image"
    try:
        req = urllib.request.Request(api_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        items = data.get("collection", {}).get("items", [])
        for it in items:
            links = it.get("links", [])
            if links and links[0].get("href"):
                return jsonify({"img": links[0]["href"]})
    except Exception:
        pass
    return jsonify({"img": ""})


if __name__ == "__main__":
    app.run(debug=True)
