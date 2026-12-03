# -*- coding: utf-8 -*-
"""All copy, prices and media references for the ATOMAT LAB shop.

Prices are in euro cents and are the single source of truth: build.py writes them
into the pages AND into api/create-checkout-session.js, so the server never has to
trust a price that came from a browser.
"""

SITE = "https://atomatlab.com"
EMAIL = "contact@atomatlab.com"
TAGLINE = "tools that listen"

SOCIALS = [
    ("Instagram", "@atomatlab", "https://instagram.com/atomatlab"),
    ("YouTube", "@atomatlab", "https://youtube.com/@atomatlab"),
    ("SoundCloud", "atomat-lab", "https://soundcloud.com/atomat-lab"),
    ("TikTok", "@atomatlab", "https://tiktok.com/@atomatlab"),
    ("Personal page", "denisflueraru.com", "https://denisflueraru.com"),
]

SHIP_NOTE = "Handmade in Romania · in stock, ships within a few days · 14-day EU returns"

# ---------------------------------------------------------------- products
# price: euro cents.  freq: (low, high) in Hz for the spec ruler.
PRODUCTS = [
    dict(
        slug="field5", name="FIELD5", serial="AL-F5", price=15000, cat="mic",
        tagline="48V phantom-powered contact microphone",
        seo_title="FIELD5 — 48V Phantom Powered Contact Microphone | ATOMAT LAB",
        seo_desc=("FIELD5 is a submersible 48V phantom-powered contact microphone with Neutrik XLR "
                  "output for field recording and sound design. Includes magnet, suction cup and "
                  "velcro mounts. Handmade in the EU."),
        schema_desc=("Submersible 48V phantom-powered contact microphone with Neutrik XLR output, "
                     "epoxy-sealed and copper-shielded, for field recording and sound design. "
                     "Includes magnet, suction cup, probe and velcro mounts."),
        claim=("FIELD5 is a 48V phantom-powered contact microphone designed to listen in any "
               "circumstance. With the included accessories it fits most structures and objects."),
        body=("Use it for field recording, sound design and experimental music: attach it to metal, "
              "wood, glass or ice with the included magnet, suction cup or velcro mounts, submerge it "
              "for underwater recording, and capture the vibrations travelling inside materials "
              "directly into any recorder or audio interface with 48V phantom power. Epoxy-sealed and "
              "copper-shielded, with a male Neutrik XLR, it is built for both field and studio work — "
              "no external preamp required."),
        short="Submersible · 48V phantom · Neutrik XLR",
        grid_specs=["Frequency 10 Hz – 17 kHz", "48V phantom powered · 87 g",
                    "2 m cable · mounting kit included", "Submersible"],
        specs=[("Frequency", "10 Hz – 17 kHz"), ("Power", "48V phantom"),
               ("Output", "Male Neutrik XLR"), ("Cable", "2 m"), ("Weight", "87 g"),
               ("Build", "Epoxy-sealed, copper-shielded")],
        freq=(10, 17000),
        included="Microphone, magnet, suction cup, probe, velcro support, extra weight",
        values=[("Waterproof", "Epoxy-coated PCB, submersible for underwater recording."),
                ("Field &amp; studio", "Copper shielding and a male Neutrik XLR output."),
                ("Phantom powered", "Runs on 48V from any recorder — no external preamp.")],
        review=("Very good, as described! Quality and sound top notch!", "Verified buyer"),
        loop=None, hero="field5-5.jpg",
        gallery=["field5-1.jpg", "field5-2.jpg", "field5-3.jpg", "field5-shop.jpg", "field5-5.jpg",
                 "field5-6.jpg", "field5-7.jpg", "field5-8.jpg", "field5-9.jpg"],
        playlist="2189812859", playlist_name="FIELD5 MIC SAMPLES",
        playlist_url="https://soundcloud.com/atomat-lab/sets/field5-mic-samples",
    ),
    dict(
        slug="crt2", name="CRT2", serial="AL-C2", price=6000, cat="mic",
        tagline="Submersible contact microphone",
        seo_title="CRT2 — Submersible Contact Microphone | ATOMAT LAB",
        seo_desc=("CRT2 is a submersible contact microphone with copper shielding and velcro mounting "
                  "for surface and underwater recording. Handmade by ATOMAT LAB, ships from the EU."),
        schema_desc=("Submersible contact microphone with copper shielding, internal capacitor and "
                     "velcro mounting, for surface and underwater recording."),
        claim=("CRT2 is a rugged, multi-purpose contact microphone designed for surface and underwater "
               "sound exploration. A refined version of the CRT1."),
        body=("Sink it in creeks, aquariums and rain barrels as a compact alternative to a hydrophone, "
              "or strap it to pipes, trees, machines and instruments with the velcro strap and textured "
              "mounting base. The copper shielding and internal capacitor tame harsh upper frequencies "
              "for a smoother, more musical tone — a rugged contact microphone for field recording on "
              "land and underwater."),
        short="Copper shielded · velcro mount",
        grid_specs=["Frequency 10 Hz – 15 kHz", "Copper shielding · tamed highs",
                    "1.5 m cable · 55 g", "Submersible"],
        specs=[("Frequency", "10 Hz – 15 kHz"), ("Output", "6.3 mm mono TS jack"),
               ("Cable", "1.5 m"), ("Weight", "55 g"),
               ("Build", "Copper-shielded, velcro hole, textured base")],
        freq=(10, 15000),
        included="CRT2 mic, 1.5 m cable, 6.3 mm mono TS jack, 40 cm velcro strap",
        values=[("Surface &amp; underwater", "Designed for both dry and submerged environments."),
                ("Flexible mounting", "Textured base for Blu Tack and a velcro hole.")
                , ("Refined sound", "Copper shielding and an internal capacitor tame the harsh highs.")],
        review=("Excellent microphone and excellent service by Dennis!", "Verified buyer"),
        loop=None, hero="crt2-1.jpg",
        gallery=["crt2-1.jpg", "crt2-2.jpg", "crt2-3.jpg", "crt2-4.jpg", "crt2-5.jpg", "crt2-6.jpg"],
        playlist=None, playlist_name=None, playlist_url=None,
    ),
    dict(
        slug="crt1", name="CRT1", serial="AL-C1", price=4500, cat="mic",
        tagline="Entry contact microphone",
        seo_title="CRT1 — Entry Contact Microphone for Experimental Recording | ATOMAT LAB",
        seo_desc=("CRT1 is an affordable waterproof piezo contact microphone — the entry point to "
                  "experimental recording. Capture vibrations inside objects and liquids. Handmade to "
                  "order, ships from the EU."),
        schema_desc=("Waterproof piezo contact microphone for experimental recording, capturing "
                     "vibrations inside solid objects and liquids. 1 m cable, 6.3 mm mono jack."),
        claim=("CRT1 is our entry point into the world of experimental recording. It captures the "
               "vibration hidden inside solid objects and liquids, revealing sound where microphones "
               "normally fail."),
        body=("A piezo contact mic picks up vibration travelling inside materials instead of sound "
              "moving through air — press it against fences, radiators, strings, machines or ice and "
              "record what is happening inside the object. CRT1 is waterproof, weighs only 13 grams, "
              "and plugs straight into any recorder or audio interface with a 6.3 mm jack, making it an "
              "ideal first microphone for experimental field recording."),
        short="Waterproof piezo · 1 m cable",
        grid_specs=["Frequency 10 Hz – 17 kHz", "All-rounder · entry point",
                    "1 m cable · 13 g", "Waterproof"],
        specs=[("Frequency", "10 Hz – 17 kHz"), ("Output", "6.3 mm mono TS jack"),
               ("Cable", "1 m"), ("Weight", "13 g"), ("Build", "Waterproof piezo")],
        freq=(10, 17000),
        included="CRT1, rubber band",
        values=[("Capture the unseen", "Internal vibration, not air pressure."),
                ("Built to explore", "Hands-on, robust and intuitive."),
                ("Entry point", "A good way to break the ice of experimental recording.")],
        review=("Great Mic. I really like it and ordered one more.", "Verified buyer"),
        loop=None, hero="crt1-shop.jpg",
        gallery=["crt1-1.jpg", "crt1-2.jpg", "crt1-3.jpg", "crt1-shop.jpg"],
        playlist=None, playlist_name=None, playlist_url=None,
    ),
    dict(
        slug="ert", name="ERT", serial="AL-E1", price=4000, cat="mic",
        tagline="Electromagnetic (EMF) microphone",
        seo_title="ERT — EMF Microphone for Listening to Electronics | ATOMAT LAB",
        seo_desc=("ERT is an electromagnetic (EMF) microphone that makes the hidden fields of "
                  "electronics audible: screens, chargers, routers, motors. For sound design and sonic "
                  "exploration. Handmade in the EU."),
        schema_desc=("Electromagnetic (EMF) microphone with double inductors that makes the "
                     "electromagnetic fields of electronics audible. 1 m cable, 6.3 mm jack."),
        claim=("ERT is an electromagnetic field microphone that reveals the hidden soundscape of "
               "electronic devices — clocks, screens, chargers and invisible ambient hum."),
        body=("Sweep it over laptops, phone screens, chargers, routers, LED signs and motors to record "
              "glitchy tones, data-like pulses and hidden electrical hums. An EMF microphone (inductive "
              "coil pickup) is a staple tool for sound designers, electroacoustic composers and sonic "
              "explorers — plug and play with any recorder or audio interface via 6.3 mm jack."),
        short="Hear screens, chargers, motors",
        grid_specs=["Frequency 10 Hz – 18 kHz", "Clocks, phones, displays, TVs",
                    "Double inductors · 1 m cable", "Plug and play"],
        specs=[("Frequency", "10 Hz – 18 kHz"), ("Pickup", "Double inductors"),
               ("Output", "6.3 mm male jack"), ("Cable", "1 m")],
        freq=(10, 18000),
        included="ERT mic",
        values=[("Electrical fields", "Listens to EMF emissions, not acoustic sound."),
                ("Mobile exploration", "Walk, scan and discover electronic environments."),
                ("Immediate feedback", "Direct connection to recorders and interfaces.")],
        review=("Amazing mic, picks up loads of sounds", "Verified buyer"),
        loop=None, hero="ert-shop.jpg",
        gallery=["ert-1.jpg", "ert-2.jpg", "ert-3.jpg", "ert-shop.jpg"],
        playlist="2190450968", playlist_name="ERT1 Microphone",
        playlist_url="https://soundcloud.com/atomat-lab",
    ),
    dict(
        slug="raincatcher", name="RAINCATCHER", serial="AL-RC", price=4500, cat="acc",
        tagline="Rain plate for FIELD5",
        seo_title="RAINCATCHER — Rain Recording Attachment for FIELD5 | ATOMAT LAB",
        seo_desc=("Raincatcher is a 30cm resonant plate attachment for the FIELD5 contact microphone, "
                  "built for recording rain and other transient sounds. Handmade by ATOMAT LAB."),
        schema_desc=("30 cm engraved plexiglass resonant plate attachment for the FIELD5 contact "
                     "microphone, built for recording rain and other transients."),
        claim=("A FIELD5 attachment built to isolate and capture transients — rain, birds and similar "
               "sounds."),
        body=("Raindrops strike the 30 cm engraved plexiglass disc and the FIELD5 picks up every impact "
              "directly from the material — a percussion instrument played by the weather. Beyond rain, "
              "the resonant plate isolates other transient sources for close, detailed field recording "
              "of environmental micro-events."),
        short="30 cm resonant plate",
        grid_specs=["Isolates rain and similar transients", "3D-printed support · 4 mm plexi board",
                    "30 cm diameter", "FIELD5 attachment"],
        specs=[("Plate", "30 cm engraved 4 mm plexiglass"), ("Mount", "3D-printed support, M4 knob"),
               ("Fits", "FIELD5 contact microphone"), ("Built for", "Transients and micro-detail")],
        freq=None,
        included="Raincatcher attachment module, support, M4 knob, 4 mm engraved plexi board",
        values=[("Rain as percussion", "Every drop is an impact read straight from the material."),
                ("Isolates transients", "Close, detailed recording of environmental micro-events."),
                ("FIELD5 attachment", "Mounts to the FIELD5 with an M4 knob — no tools needed.")],
        review=None,
        loop=None, hero="raincatcher-2.jpg",
        gallery=["raincatcher-1.jpg", "raincatcher-2.jpg", "raincatcher-3.jpg", "raincatcher-4.jpg"],
        playlist="2189812859", playlist_name="FIELD5 MIC SAMPLES",
        playlist_url="https://soundcloud.com/atomat-lab/sets/field5-mic-samples",
    ),
]

BY_SLUG = {p["slug"]: p for p in PRODUCTS}

# What each product photo shows, for image search and screen readers (alt text).
# A photo not listed here is described from the product's name and tagline.
ALTS = {
    "field5-1.jpg": "FIELD5 contact microphone on a glass of water as water is poured in",
    "field5-2.jpg": "FIELD5 contact microphone with its suction cup, magnet and probe mounts",
    "field5-3.jpg": "FIELD5 contact microphone stuck to a glass of water, recorder and headphones behind",
    "field5-shop.jpg": "FIELD5 contact microphone kit in its box: XLR cable, mounts and stickers",
    "field5-5.jpg": "FIELD5 contact microphone close-up with magnet and suction cup mounts",
    "field5-6.jpg": "FIELD5 contact microphone recording an old wooden fence in the fog",
    "field5-7.jpg": "FIELD5 contact microphone on a rusty metal gate hinge",
    "field5-8.jpg": "FIELD5 contact microphone hanging from barbed wire",
    "field5-9.jpg": "FIELD5 contact microphone on grass, plugged into a field recorder",
    "crt2-1.jpg": "Green CRT2 contact microphone strapped to a tree trunk with velcro",
    "crt2-2.jpg": "CRT2 contact microphone on a tree trunk, red cable hanging down",
    "crt2-3.jpg": "Hand holding the CRT2 submersible contact microphone",
    "crt2-4.jpg": "CRT2 contact microphone pressed against a rock",
    "crt2-5.jpg": "CRT2 contact microphone with red cable and velcro strap on a rock",
    "crt2-6.jpg": "CRT2 contact microphone with jack cable and velcro strap",
    "crt1-1.jpg": "CRT1 piezo contact microphone with black cable and 6.3 mm jack",
    "crt1-2.jpg": "CRT1 contact microphone, back of the waterproof piezo",
    "crt1-3.jpg": "CRT1 contact microphone in its ATOMAT LAB evidence bag packaging",
    "crt1-shop.jpg": "CRT1 contact microphone with red cable in its packaging",
    "ert-1.jpg": "ERT electromagnetic EMF microphone with black cable and jack",
    "ert-2.jpg": "ERT EMF microphone in its ATOMAT LAB evidence bag packaging",
    "ert-3.jpg": "ERT EMF microphone packaging, back with instructions",
    "ert-shop.jpg": "ERT EMF microphone listening to a quartz clock",
    "raincatcher-1.jpg": "Raincatcher plexiglass rain plate on the FIELD5, recording rain on wet ground",
    "raincatcher-2.jpg": "Raincatcher rain plate with FIELD5 contact microphone, set up outdoors",
    "raincatcher-3.jpg": "Raincatcher engraved plexiglass plate seen from above with raindrops",
    "raincatcher-4.jpg": "Raincatcher 30 cm rain plate on its 3D-printed stand",
}


def alt(p: dict, photo: str, i: int = 0) -> str:
    return ALTS.get(photo, f"{p['name']} — {p['tagline'].lower()}, photo {i + 1}")

FILTERS = [("all", "All"), ("mic", "Microphones"), ("acc", "Accessories"), ("app", "Apps")]

# ---------------------------------------------------------------- apps
# Apps are not sold through the cart: their row links to the app's own page
# (atomatlab.com/transmit) and the stores handle the purchase.
# Paste the store links in when the app is live; empty shows "coming soon".
APPS = [
    dict(
        slug="transmit", name="TRANSMIT OSC", serial="AL-APP1",
        url="/transmit",
        tagline="Your phone's sensors as OSC",
        price_label="Free",
        price_note="full version €4.99",
        icon="transmit-icon.png",
        shots=[("transmit-1.jpg", "Link — type a name, enter the receiver, transmit"),
               ("transmit-2.jpg", "Sense — switch every sensor on or off"),
               ("transmit-3.jpg", "Play — 16 faders, labelled from the computer"),
               ("transmit-4.jpg", "Play — 16 pads, hit or toggle")],
        grid_specs=["iPhone · Android", "Max · TouchDesigner · any OSC app",
                    "Motion, audio, camera, hands", "No accounts, no tracking"],
        play_url="",
        appstore_url="",
        updated="5 November 2026",
    ),
]


# ---------------------------------------------------------------- shipping
# (code, label, cents).  The same table is emitted into the serverless function,
# so a tampered browser request can never change what a customer is charged.
SHIPPING = [
    ("RO", "Romania", 500),
    ("BG", "Bulgaria", 1000),
    ("CZ", "Czech Republic", 1000),
    ("HR", "Croatia", 1000),
    ("CY", "Cyprus", 1000),
    ("GR", "Greece", 1000),
    ("SK", "Slovakia", 1000),
    ("SI", "Slovenia", 1000),
    ("DE", "Germany", 1200),
    ("HU", "Hungary", 1200),
    ("PL", "Poland", 1200),
    ("AT", "Austria", 1300),
    ("FR", "France", 1400),
    ("IT", "Italy", 1400),
    ("PT", "Portugal", 1400),
    ("ES", "Spain", 1500),
    ("EE", "Estonia", 1500),
    ("LV", "Latvia", 1500),
    ("LT", "Lithuania", 1500),
    ("NL", "Netherlands", 1700),
    ("IE", "Ireland", 1800),
    ("LU", "Luxembourg", 2000),
    ("DK", "Denmark", 2000),
    ("BE", "Belgium", 2200),
    ("SE", "Sweden", 2500),
    ("CH", "Switzerland", 2500),
    ("US", "USA", 3000),
    ("GB", "United Kingdom", 2600),
    ("FI", "Finland", 4000),
]

# ---------------------------------------------------------------- pages
HOME_HERO = ("Contact and electromagnetic microphones for field recording, sound design and "
             "experimental music — soldered, sealed and tested by hand in Bucharest.")

ABOUT = [
    ("It all started around 2020, when I began learning about microcontrollers, the MIDI protocol and "
     "software like Max MSP to build interactive sound installations. I was interested in sound not only "
     "as something to be heard, but as something that could react, respond, and exist physically in space."),
    ("While working with interactive systems, I became increasingly curious about what happens before "
     "sound reaches a speaker. Signals, voltages, and vibrations felt more interesting than the final "
     "audio output. Instead of shaping sound digitally, I started looking for ways to listen directly to "
     "physical phenomena, such as movement, friction, resonance, and electrical activity."),
    ("This approach became central during my dissertation, where I developed an early version of what "
     "later became the TRT. It wasn’t designed as a finished product, but as an experiment, a way to "
     "record texture rather than sound in the traditional sense. Many recordings failed, others revealed "
     "unexpected rhythms and structures hidden inside materials. That unpredictability became part of the "
     "process."),
    ("From that point on, the work evolved through trial and error. I began experimenting with different "
     "contact microphones, electromagnetic pickups, materials, and enclosures. I learned to use tools like "
     "oscilloscopes not from an engineering background, but as a way to visually understand sound, "
     "connecting what I heard with what was physically happening."),
    ("ATOMAT LAB sits somewhere between artistic research and instrument making. Interactive programming, "
     "electronics, 3D printing, and sound research all merge into the same practice."),
    ("The first instrument I started selling was the CRT1. What began as a small, self-built tool quickly "
     "received a lot of support and encouraging feedback, which made it clear that this way of listening "
     "resonated with others as well. That response pushed the work forward."),
    ("I started developing other instruments, refining both the electronics and the physical design, while "
     "keeping the same experimental, hands-on approach. This process eventually led to FIELD5, ATOMAT LAB’s "
     "top-of-the-line recording instrument: a phantom-powered contact microphone designed to work reliably "
     "across different environments, while still revealing the subtle textures and vibrations that "
     "conventional microphones often miss."),
]

CONTACT_INTRO = ("We love hearing from collaborators, users and experimental audio enthusiasts. "
                 "Custom builds, workshops, repairs, or just a question about which mic to start with — "
                 "write to us.")


# ---------------------------------------------------------------- fair kiosk (atomatlab.com/fair)
# The iPad page for fairs. Prices, photos and "sold out" come from PRODUCTS above.
#
# SOUNDS: drop each recording into fair/sounds/ under the file name below
# (.m4a or .mp3; 15–30 s clips that start straight on the interesting part work best),
# then re-run the build. Entries whose file is missing are left off the page and listed
# by the build, so you can't ship a dead button.
#   kind:  "contact" (vibration inside things) or "emf" (electromagnetic fields)
#   mic:   product slug that recorded it
#   image: a photo from media/ for the card; leave it out to use the mic's own photo
FAIR_SOUNDS = [
    # FIELD5 — from the "FIELD5 MIC SAMPLES" set on SoundCloud
    dict(file="field5-heartbeat.m4a", title="Heartbeat", where="A pulse, picked up straight through the skin",
         kind="contact", mic="field5", image="field5-6.jpg"),
    dict(file="field5-metal-plate.m4a", title="Metal plate taps", where="Fingertips on a sheet of metal",
         kind="contact", mic="field5", image="field5-3.jpg"),
    dict(file="field5-water.m4a", title="Drinking water", where="Every swallow, heard from the inside",
         kind="contact", mic="field5", image="field5-2.jpg"),
    dict(file="field5-guitar.m4a", title="Guitar", where="The mic on the body of an acoustic guitar",
         kind="contact", mic="field5", image="field5-7.jpg"),
    dict(file="field5-plate-resampled.m4a", title="Metal plate, resampled", where="The plate taps, turned into an instrument",
         kind="contact", mic="field5", image="field5-5.jpg"),
    # ERT — from the "ERT1 Microphone" set on SoundCloud
    dict(file="ert-wifi.m4a", title="Wi-Fi router", where="Data pulses, as heard by a coil",
         kind="emf", mic="ert", image="ert-1.jpg"),
    dict(file="ert-laptop.m4a", title="Laptop", where="The hidden hum of a computer at work",
         kind="emf", mic="ert", image="ert-2.jpg"),
    dict(file="ert-clock.m4a", title="Clock", where="The electromagnetic tick of a clock",
         kind="emf", mic="ert", image="ert-3.jpg"),
    dict(file="ert-guitar.m4a", title="Electric guitar", where="The field around the pickups, not the strings",
         kind="emf", mic="ert"),
    dict(file="ert-guitar-sustain.m4a", title="Guitar sustain", where="Long notes, heard as electricity",
         kind="emf", mic="ert", image="ert-2.jpg"),
]

# After this many seconds with nobody touching the iPad, the sound stops and the
# page goes back to the start screen.
FAIR_IDLE_SECONDS = 90


# ---------------------------------------------------------------- invoice generator (atomatlab.com/invoice)
# A hidden page that builds an invoice in the browser and saves it as a PDF. Nothing typed into
# it (client names, addresses) ever leaves the device. Products and shipping come from PRODUCTS
# and SHIPPING above, so prices match the shop; every line can still be edited before printing.
COMPANY = dict(
    name="ATOMAT LAB SRL",
    cui="52150655",
    rc="J2025051599002",
    capital="200 RON",
    address="POPESTI LEORDENI str. AMURGULUI NR.8 bl. C1 ap. 25 jud. ILFOV",
    bank="ING BANK ROMANIA",
    iban="RO26INGB0000999917985795",
    signer="Flueraru Denis",
)
INVOICE = dict(
    series="ATO",
    currency="EUR",
    unit="BUC",
    first_number=18,   # suggested number on a device that hasn't issued any invoice yet (ATO 17 was 29.03.2026)
    note="Factura este valabila fara semnatura si stampila cf.Art.319(alin29) din Lg.227/2015 Cod Fiscal",
)
