"""Builds pilgrimages.html and thank-you.html (Retreats in the Wild, ad landing pages).
The enquiry form appears twice on the landing page, so it is written once here.
Run:  python3 tools/build_pilgrimage.py
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

TICK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><path d="m5 12 5 5 9-10"/></svg>'
LOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>'
BACK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="m15 6-6 6 6 6"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CHEV = '<i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="m6 9 6 6 6-6"/></svg></i>'
WA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 20l1.2-3.6A8 8 0 1 1 8 19.1L4 20Z"/></svg>'
PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2Z"/></svg>'
MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'
GIFT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="8" width="18" height="13" rx="1.5"/><path d="M3 12h18M12 8v13M12 8c-2-4-6-4-6-1.5S10 8 12 8Zm0 0c2-4 6-4 6-1.5S14 8 12 8Z"/></svg>'
ALERT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 3 2 20h20L12 3Z"/><path d="M12 10v4M12 17v.5"/></svg>'
DOWN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 4v12M6 11l6 6 6-6M5 20h14"/></svg>'

HEAD = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Roboto+Serif:ital,opsz,wdth,wght@0,8..144,50..150,200..500;1,8..144,50..150,200..500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/ritw.css">
<link rel="stylesheet" href="css/ritw-shell.css">
<link rel="stylesheet" href="css/pilgrimage.css">
</head>
'''

PILGRIMAGES = [
    ("india", "The Incredible India Pilgrimage"),
    ("egypt", "Awaken the Temple Within – Egypt"),
    ("peru", "A Pilgrimage to Purpose – Machu Picchu"),
    ("more", "More than one"),
    ("unsure", "I'd like to find out more"),
]
REASONS = [
    "A deeper connection with myself", "Spiritual growth and self-discovery",
    "Time away from everyday responsibilities", "A new sense of purpose or direction",
    "Personal growth and reflection", "Exploring ancient cultures and traditions",
    "Connecting with like-minded people", "Experiencing a meaningful adventure",
    "Something else",
]


def radio(name, value, label, req=False):
    r = ' required' if req else ''
    return f'<label class="opt"><input type="radio" name="{name}" value="{value}"{r}><span class="dot"></span>{label}</label>'


def check(name, value, label):
    return f'<label class="opt ck"><input type="checkbox" name="{name}" value="{value}"><span class="dot">{TICK}</span>{label}</label>'


def form(p, heading_tag="p"):
    """Three-step enquiry form. p = id prefix (h = hero, r = repeat)."""
    opts = "".join(radio("pilgrimage", v, l, req=(i == 0)) for i, (v, l) in enumerate(PILGRIMAGES))
    reasons = "".join(check("calling", r.lower().replace(" ", "-"), r) for r in REASONS)
    return f'''<form class="ecard msform pform" id="{p}-form" novalidate aria-labelledby="{p}-ft">
          <div class="top"><div><{heading_tag} class="ft" id="{p}-ft">Begin here</{heading_tag}><p class="fs">Three gentle steps. Two minutes.</p></div><span class="stepno">Step 1 of 3</span></div>
          <div class="prog" aria-hidden="true"><i class="on"></i><i></i><i></i></div>

          <fieldset class="fstep on">
            <legend>Step 1: Which pilgrimage is calling you?</legend>
            <p class="q">Which Pilgrimage Is Calling You?</p>
            <div class="opts">{opts}</div>
          </fieldset>

          <fieldset class="fstep">
            <legend>Step 2: Where can we reach you?</legend>
            <p class="q">Where Can We Reach You?</p>
            <div class="fld"><label for="{p}-name">Full name</label><input id="{p}-name" name="name" autocomplete="name" required></div>
            <div class="fld"><label for="{p}-email">Email address</label><input id="{p}-email" name="email" type="email" autocomplete="email" required></div>
            <div class="fld"><label for="{p}-wa">Phone or WhatsApp number <span class="opt-l">(including country code)</span></label><input id="{p}-wa" name="phone" type="tel" autocomplete="tel" placeholder="+27 82 000 0000" required></div>
            <div class="fld"><label for="{p}-country">Country of residence</label><input id="{p}-country" name="country" autocomplete="country-name" required></div>
            <label class="consent"><input type="checkbox" name="consent" required><span class="dot">{TICK}</span><span>I am happy to be contacted by WhatsApp and email.*</span></label>
          </fieldset>

          <fieldset class="fstep">
            <legend>Step 3: A little more about you</legend>
            <p class="q">Are You Travelling Alone?</p>
            <div class="opts three">{radio("room", "sharing", "Sharing")}{radio("room", "single", "Single")}{radio("room", "not-sure", "Not sure yet")}</div>
            <p class="q gap">What Is Calling You to This Experience?<small>Choose all that feel true.</small></p>
            <div class="opts two">{reasons}</div>
            <div class="fld gap"><label for="{p}-note">Anything you would like us to know <span class="opt-l">(optional)</span></label><textarea id="{p}-note" name="note"></textarea></div>
          </fieldset>

          <div class="fnav">
            <button class="back" type="button" data-back hidden>{BACK}Back</button>
            <button class="btn btn-fill" type="button" data-next>Continue</button>
            <button class="btn" type="submit" data-send hidden>Submit My Enquiry</button>
          </div>
          <p class="priv">{LOCK}Private and unhurried. No payment is taken here.</p>
        </form>'''


def li(items):
    return "".join(f'<li><i>{n:02d}</i>{t}</li>' for n, t in enumerate(items, 1))


def faq(items):
    out = []
    for i, (q, a) in enumerate(items):
        op = " open" if i == 0 else ""
        out.append(f'<details{op}><summary>{q}{CHEV}</summary><p>{a}</p></details>')
    return "\n      ".join(out)


FAQS = [
    ("Do I need to be spiritual to join a pilgrimage?", "No. You do not need to follow a particular faith or have previous experience with meditation, personal development or spiritual practices. Each pilgrimage welcomes people who are curious, open to new experiences and willing to engage with the journey."),
    ("Can I travel on my own?", "Yes. You are welcome to join on your own. Each group is limited to 18 guests, creating an opportunity to connect with others who have chosen a similar journey."),
    ("What if I am unsure which pilgrimage is right for me?", "You do not need to have everything figured out before getting in touch. Submit an enquiry and our team can talk you through the different journeys, their focus and what each involves."),
    ("Are the pilgrimages physically demanding?", "The physical requirements differ between journeys. The Machu Picchu pilgrimage involves multi-day hiking at altitude and requires proper physical and medical preparation. The Egypt journey includes early mornings, walking at temples and uneven desert terrain. If you have questions about your readiness, speak to our team before booking."),
    ("What is included in the pilgrimage price?", "Inclusions vary by destination and are explained in the individual itinerary and booking information. Contact our team for a full breakdown of the relevant pilgrimage’s accommodation, transport, experiences and other inclusions."),
    ("Do I need to arrange my own international flights?", "International travel arrangements and arrival information are provided as part of the booking process. Please speak to our team about the specific requirements for your chosen pilgrimage before making travel arrangements."),
    ("How many people will be in each group?", "Each pilgrimage is designed for a small group of up to 18 guests."),
    ("Can I find out more before committing?", "Absolutely. Submit an enquiry and our team will share the relevant itinerary, investment information and practical details. You can ask questions and decide whether the experience is right for you."),
    ("Are the pilgrimages suitable for beginners?", "You do not need previous retreat or pilgrimage experience. However, each journey has its own expectations. Machu Picchu requires physical preparation for multi-day hiking at altitude, while Egypt and India involve their own travel and activity requirements."),
    ("Will the pilgrimage guarantee a personal transformation?", "No two people experience a journey in exactly the same way. Our intention is to create meaningful opportunities for reflection, connection and personal growth. We cannot promise a particular outcome, but we can offer experienced guidance and thoughtfully designed experiences."),
]

GUIDES = [
    ("tinolla", "img/pilgrimage/fac-tinolla.jpg", "Tinolla Rodgers", "Founder &amp; Co-Facilitator",
     "As founder of Retreats in the Wild, Tinolla hosts and co-facilitates the pilgrimages. Her experience in retreat hosting and personal connection with the destinations help shape the experiences guests share.",
     ["India", "Egypt", "Machu Picchu"]),
    ("brett", "img/pilgrimage/fac-brett.jpg", "Brett Shuttleworth", "Consciousness Pioneer",
     "Brett left behind careers as an international rugby player, South Africa’s first male supermodel and a Hollywood actor to dedicate himself to personal development. He founded Smiling Soul Retreats and created the 7 Sacred Miracles, a teaching framework that took shape on the banks of the Ganges. Having hosted more than 60 retreats around the world and trained over 200,000 people globally, Brett brings decades of experience and a distinctive perspective to the pilgrimages he leads.",
     ["India", "Egypt"]),
    ("rupali", "img/pilgrimage/fac-rupali.jpg", "Rupali Mahendra", "Devotional Guide and Retreats Angel",
     "Rupali brings a deep connection to India’s devotional traditions and more than 20 years of experience in Rishikesh. She supports guests through their journey, helping them connect with the places, practices and traditions they encounter.",
     ["India"]),
    ("cobus", "img/pilgrimage/fac-cobus.jpg", "Cobus Visser", "Facilitator, A Pilgrimage to Purpose",
     "Known as The Viking, Cobus brings his lived experience of challenge, resilience and purpose to the Machu Picchu pilgrimage. His journey up Kilimanjaro shaped the teachings he now shares around courage, faith, mindset and living without regret.",
     ["Machu Picchu"]),
    ("mahmoud", None, "Mahmoud Marai, PhD", "Egyptian Guide",
     "Mahmoud brings his knowledge of Egypt’s landscapes, history and ancient sites to Awaken the Temple Within. He guides the group through the country’s remarkable places and helps guests experience Egypt beyond the familiar tourist route.",
     ["Egypt"]),
]


def guides():
    out = []
    for i, (gid, img, name, role, bio, tags) in enumerate(GUIDES):
        flip = " flip" if i % 2 else ""
        if img:
            fig = f'<figure><img src="{img}" alt="{name.split(",")[0]}" width="900" height="1100" loading="lazy"></figure>'
        else:
            fig = '<!-- [IMAGE TBC] portrait of Mahmoud Marai --><figure><div class="mono" role="img" aria-label="Portrait to come">MM</div></figure>'
        t = "".join(f'<span class="tag lt">{x}</span>' for x in tags)
        out.append(f'''<article class="gd{flip} rv" id="g-{gid}">
        {fig}
        <div><p class="ey">{role}</p><h3>{name}</h3><p>{bio}</p><div class="on">{t}</div></div>
      </article>''')
    return "\n      ".join(out)


landing = HEAD.format(
    title="Pilgrimages to India, Egypt and Machu Picchu | Retreats in the Wild",
    desc="Three small-group pilgrimages through India, Egypt and Peru, guided by Brett Shuttleworth, Tinolla Rodgers, Rupali Mahendra and Cobus Visser. Up to 18 guests.",
    robots="") + f'''<body data-page="pilgrimages">
<div data-ritw="header" data-variant="lp" data-cta="#enquire" data-label="Begin here"></div>
<main id="main">

<!-- ================= 1 HERO: headline, short introduction, enquiry form on the right ================= -->
<section class="lp-hero" id="top" aria-labelledby="hero-h">
  <img class="bgimg" src="img/pilgrimage/hero.jpg" alt="" width="2000" height="1250">
  <div class="shade"></div>
  <div class="wrap grid">
    <div class="copy on-photo rv">
      <p class="ey">Retreats in the Wild · Pilgrimages 2027</p>
      <h1 id="hero-h">Pilgrimages That Bring You Closer to Yourself</h1>
      <p>Retreats in the Wild invites you to experience three remarkable pilgrimages through India, Egypt and Peru. Each brings together extraordinary destinations, ancient wisdom, meaningful encounters and transformative teachings that create space to reconnect with yourself and reflect on what matters most.</p>
      <p>Whether you’re drawn to India’s devotional traditions, Egypt’s ancient wisdom or the challenge of the Inca Trail, each pilgrimage offers a different way to explore the world and your relationship with yourself.</p>
      <div class="btns"><a class="btn btn-o btn-lg" href="#pilgrimages">Explore the Pilgrimages</a></div>
      <div class="trust"><span><i></i>Up to 18 guests per group</span><span><i></i>Guided by Brett, Tinolla, Rupali and Cobus</span><span><i></i>60+ retreats hosted</span></div>
    </div>
    <div class="rv d1" id="enquire">
      {form("h")}
    </div>
  </div>
</section>

<!-- ================= 2 FACT STRIP ================= -->
<section class="facts" aria-label="The pilgrimages at a glance">
  <div class="wrap">
    <ul class="rv">
      <li><b>3</b><span>Pilgrimages</span></li>
      <li><b>3</b><span>Countries</span></li>
      <li><b>10–12</b><span>Days per pilgrimage</span></li>
      <li><b>18<sup>*</sup></b><span>Guests per group</span></li>
    </ul>
    <p class="fn">*Each group is limited to a maximum of 18 guests.</p>
  </div>
</section>

<!-- ================= 3 THREE PILGRIMAGE CARDS (one row) ================= -->
<section class="section bg-grey" id="pilgrimages" aria-labelledby="three-h">
  <div class="wrap">
    <div class="center head">
      <p class="ey rv">The pilgrimages</p>
      <h2 class="sh rv" id="three-h">Explore the Three Pilgrimages</h2>
      <p class="lede-c rv">Three destinations with different experiences and perspectives.</p>
    </div>
    <div class="pcards">
      <a class="pc rv" href="#india"><figure><img src="img/pilgrimage/card-india.jpg" alt="Brett Shuttleworth framed by the gateway arch at the Taj Mahal" width="1067" height="1334" loading="lazy"><span class="cty">India</span><span class="dur">10 days · 9 nights</span></figure>
        <div class="b"><h3>India</h3><p class="pl">Agra, Rishikesh and the Himalayas</p><p class="focus"><small>The focus</small><span>Devotion and spiritual awakening</span></p><span class="btn">Explore India</span></div></a>
      <!-- [IMAGE TBC] Egypt: stand-in from Wikimedia Commons (Tim Adams, CC BY 3.0). Replace with RITW Egypt photography. -->
      <a class="pc rv d1" href="#egypt"><figure><img src="img/pilgrimage/card-egypt.jpg" alt="Carved columns in the hypostyle hall at Karnak, Luxor" width="1200" height="1500" loading="lazy"><span class="cty">Egypt</span><span class="dur">12 days · 11 nights</span></figure>
        <div class="b"><h3>Egypt</h3><p class="pl">Dahshur, the Nile, Luxor and the Western Desert</p><p class="focus"><small>The focus</small><span>Balance and inner awareness</span></p><span class="btn">Explore Egypt</span></div></a>
      <a class="pc rv d2" href="#peru"><figure><img src="img/pilgrimage/card-peru.jpg" alt="Machu Picchu in morning light" width="757" height="947" loading="lazy"><span class="cty">Machu Picchu</span><span class="dur">10 days</span></figure>
        <div class="b"><h3>Machu Picchu</h3><p class="pl">Cusco, Sacred Valley and the Inca Trail</p><p class="focus"><small>The focus</small><span>Purpose and courage</span></p><span class="btn">Explore Machu Picchu</span></div></a>
    </div>
  </div>
</section>

<!-- ================= 4 OUR PHILOSOPHY ================= -->
<section class="section bg-cream" aria-labelledby="why-h">
  <div class="wrap why">
    <figure class="rv"><img src="img/pilgrimage/why-travel.jpg" alt="Guests meditating on a hillside above the Ganges valley" width="1024" height="683" loading="lazy"></figure>
    <div class="t rv d1">
      <p class="ey">Our philosophy</p>
      <h2 class="sh">Why We Travel</h2>
      <p>We believe that experiencing the world can change the way we understand ourselves. By stepping away from familiar surroundings and immersing ourselves in different cultures, landscapes and traditions, we create space to reflect, ask new questions and see life from a different perspective.</p>
      <p>Our pilgrimages bring together the wisdom of ancient places, the natural world and the guidance of experienced facilitators. Each has its own focus, but all share the intention of helping you reconnect with yourself and carry that understanding into everyday life.</p>
    </div>
  </div>
</section>

<!-- ================= 5 THE PILGRIMAGES IN DETAIL ================= -->
<section class="section bg-white" aria-labelledby="choose-h">
  <div class="wrap">
    <div class="center head">
      <p class="ey rv">In detail</p>
      <h2 class="sh rv" id="choose-h">Choose Your Pilgrimage</h2>
    </div>

    <article class="pd first on-white" id="india" aria-labelledby="india-h">
      <div class="grid">
        <div class="l rv">
          <p class="kicker">India · 2027</p>
          <h3 id="india-h">The Incredible India Pilgrimage</h3>
          <p class="tagline">Awaken to Your True Nature</p>
          <div class="meta"><span>16–25 October 2027</span><span>10 days</span><span>India</span></div>
          <div class="txt">
            <p>India has a way of reaching beyond what we can explain, and this pilgrimage invites you to experience its spiritual traditions, vibrant culture and extraordinary landscapes first-hand.</p>
            <p>Beginning in Agra with the Taj Mahal, the journey continues to Rishikesh, where the Ganges flows through the Himalayan foothills. Along the way, you will experience meditation, devotional ceremonies, encounters with local sages and the everyday rhythms of a country where spirituality is woven into daily life.</p>
            <p>Led by Brett Shuttleworth, alongside Devotional Guide Rupali Mahendra and Tinolla Rodgers, the pilgrimage brings together personal development, devotion and meaningful experiences in the places where India’s spiritual traditions have flourished.</p>
          </div>
          <figure><img src="img/pilgrimage/india-1.jpg" alt="The evening fire ceremony on the banks of the Ganges in Rishikesh" width="1600" height="1200" loading="lazy"></figure>
        </div>
        <div class="r rv d1">
          <div class="price" aria-label="Investment">
            <div class="rg"><b>South Africa</b><span class="tag o">First 5 seats</span></div>
            <div class="cols">
              <div class="cell hl"><small>Early bird</small><strong>R59,999</strong><span>per person sharing</span></div>
              <div class="cell"><small>Standard</small><strong>R69,999</strong><span>per person sharing</span></div>
            </div>
            <hr>
            <div class="rg"><b>UK &amp; International</b></div>
            <div class="cols">
              <div class="cell"><small>Sharing</small><strong>€4,500</strong><span>per person sharing</span></div>
              <div class="cell"><small>Single</small><strong>€5,850</strong><span>per person single</span></div>
            </div>
            <p class="gift">{GIFT}<span><b>Early-bird gift:</b> an Ayurveda spa voucher for the first five South African bookings.</span></p>
          </div>
          <figure><img src="img/pilgrimage/india-2.jpg" alt="Rishikesh and the Ganges in the Himalayan foothills" width="1692" height="1269" loading="lazy"></figure>
          <div class="exp">
            <h4>What You Will Experience</h4>
            <ul>{li(["Visit the Taj Mahal in Agra.", "Spend time along the Ganges in Rishikesh.", "Practise meditation in the Himalayan foothills.", "Take part in a fire ceremony on the banks of the Ganges.", "Meet local sages and experience India’s devotional traditions.", "Go white-water rafting on the Ganges."])}</ul>
            <p class="close">The experience is designed to help you return with a more open heart, renewed joy and a deeper connection to your own nature.</p>
            <a class="btn btn-fill" href="#enquire" data-pick="india">Explore the India Pilgrimage</a>
          </div>
        </div>
      </div>
    </article>

    <!-- [IMAGE TBC] Egypt photos are stand-ins from Wikimedia Commons: Luxor Temple by Diego Delso (CC BY-SA 4.0), feluccas on the Nile by Jorge Láscar (CC BY 2.0). Replace with RITW Egypt photography. -->
    <article class="pd flip on-white" id="egypt" aria-labelledby="egypt-h">
      <div class="grid">
        <div class="l rv">
          <p class="kicker">Egypt · 2027</p>
          <h3 id="egypt-h">Awaken the Temple Within</h3>
          <p class="tagline">Reconnect with the Wisdom Within</p>
          <div class="meta"><span>23 Sept – 4 Oct 2027</span><span>12 days</span><span>Egypt</span></div>
          <p class="arr">Arrival in Cairo on 22 September</p>
          <div class="txt">
            <p>Egypt’s ancient landscapes hold a remarkable history of spiritual thought, symbolism and human achievement. This pilgrimage invites you to explore that heritage while turning your attention towards your own inner world.</p>
            <p>Beginning at the Dahshur Necropolis on the Autumn Equinox, the experience follows the Nile through Aswan, Luxor and the Western Desert. Along the way, you will explore ancient temples, experience Bedouin hospitality and spend time aboard a private dahabiya.</p>
            <p>Brett Shuttleworth and Tinolla Rodgers guide the inner work together. Brett introduces the Golden Inner Temple and the Fifteen Senses, while Tinolla explores the seven energy centres of the body. Egyptian guide Mahmoud Marai, PhD, and an Egyptologist bring local knowledge and historical context to the places you visit.</p>
          </div>
          <figure><img src="img/pilgrimage/egypt-1.jpg" alt="The colonnade of Luxor Temple under a clear sky" width="1600" height="1200" loading="lazy"></figure>
        </div>
        <div class="r rv d1">
          <figure><img src="img/pilgrimage/egypt-2.jpg" alt="Feluccas moored on the Nile at sunset" width="1600" height="1200" loading="lazy"></figure>
          <div class="exp">
            <h4>What You Will Experience</h4>
            <ul>{li(["Begin the pilgrimage at Dahshur on the Autumn Equinox.", "Explore Aswan and Priestess Island.", "Travel along the Nile aboard a private dahabiya.", "Visit the temples of Luxor with an Egyptologist.", "Experience Bedouin hospitality in the Western Desert.", "Visit the King’s Chamber."])}</ul>
            <p class="close">Through these experiences and teachings, the pilgrimage explores balance, remembrance and the possibility of developing a deeper relationship with yourself.</p>
            <a class="btn btn-fill" href="#enquire" data-pick="egypt">Explore the Egypt Pilgrimage</a>
          </div>
        </div>
      </div>
    </article>

    <!-- [IMAGE TBC] Inca Trail photo is a stand-in from Wikimedia Commons (Mx. Granger, CC0). -->
    <article class="pd on-white" id="peru" aria-labelledby="peru-h">
      <div class="grid">
        <div class="l rv">
          <p class="kicker">Peru · 2027</p>
          <h3 id="peru-h">A Pilgrimage to Purpose</h3>
          <p class="tagline">Find the Courage to Follow Your Purpose</p>
          <div class="meta"><span>18–28 May 2027</span><span>10 days</span><span>Peru</span></div>
          <div class="txt">
            <p>The ancient Inca Trail offers more than a route through the Andes; it gives you the opportunity to step beyond familiar limits and reflect on the direction of your life.</p>
            <p>Beginning in Cusco, this pilgrimage takes you through the Sacred Valley and along the Inca Trail towards Machu Picchu. The physical challenge of the trail, the scale of the mountains and the time away from everyday responsibilities create space to confront fear, build courage and reconnect with what gives your life meaning.</p>
            <p>Guided by Cobus Visser and Tinolla Rodgers, the experience combines personal development, reflection and the challenge of walking an ancient path.</p>
          </div>
          <figure><img src="img/pilgrimage/peru-2.jpg" alt="The Inca Trail winding through the valley below Dead Woman’s Pass" width="1600" height="1200" loading="lazy"></figure>
        </div>
        <div class="r rv d1">
          <figure><img src="img/pilgrimage/peru-1.jpg" alt="Machu Picchu and Huayna Picchu in morning light" width="1262" height="947" loading="lazy"></figure>
          <div class="exp">
            <h4>What You Will Experience</h4>
            <ul>{li(["Explore Cusco and the Sacred Valley.", "Walk the ancient Inca Trail.", "Take on the challenge of Dead Woman’s Pass.", "Reach the Sun Gate for the approach to Machu Picchu.", "Explore the historic site of Machu Picchu.", "Make time for reflection and integration."])}</ul>
            <p class="close">The intention is to return with renewed courage, a clearer sense of purpose and practical steps you can carry into your everyday life.</p>
            <p class="note">{ALERT}<span>This pilgrimage involves multi-day hiking at altitude. Participants must be physically prepared for the demands of the trail.</span></p>
            <a class="btn btn-fill" href="#enquire" data-pick="peru">Explore the Machu Picchu Pilgrimage</a>
          </div>
        </div>
      </div>
    </article>
  </div>
</section>

<!-- ================= 6 CTA ================= -->
<section class="lp-cta bg-white" aria-label="Hold your place">
  <div class="card rv">
    <img class="bgimg" src="img/pilgrimage/cta-blur.jpg" alt="" width="1400" height="700" loading="lazy">
    <div class="shade"></div>
    <p class="big">Some journeys stay with you long after you return home. Find the one that’s calling you.</p>
    <div class="btns"><a class="btn btn-o btn-lg" href="#enquire">Hold my place</a></div>
  </div>
</section>

<!-- ================= 7 FACILITATORS ================= -->
<section class="section bg-grey" id="facilitators" aria-labelledby="fac-h">
  <div class="wrap">
    <div class="center">
      <p class="ey rv">Your facilitators</p>
      <h2 class="sh rv" id="fac-h">The People Who Guide Your Journey</h2>
      <p class="lede-c rv" style="max-width:760px">Every place has a story, but it is the people who help you experience it in a deeper way. Our facilitators bring their own wisdom, lived experiences and perspectives to each pilgrimage, creating meaningful encounters with the places you visit, the traditions you explore and the person you are becoming.</p>
    </div>
    <div class="guides">
      {guides()}
    </div>
  </div>
</section>

<!-- ================= 8 ENQUIRY FORM (repeat) ================= -->
<section class="section bg-sand enq" id="enquire-2" aria-labelledby="r-ft">
  <div class="wrap grid">
    <div class="ph on-photo rv">
      <img class="bgimg" src="img/pilgrimage/form.jpg" alt="Guests sitting together on the lawn facing the Taj Mahal" width="1200" height="1500" loading="lazy">
      <div class="shade"></div>
      <div><p class="ey">Begin here</p><h2>Your Place in the Circle Starts With a Conversation</h2><p>Tell us which journey is calling you. Someone from our team will reach out personally, and there is no pressure to book.</p></div>
    </div>
    <div class="rv d1">
      {form("r")}
    </div>
  </div>
</section>

<!-- ================= 9 FAQs ================= -->
<section class="section bg-white" id="faq" aria-labelledby="faq-h">
  <div class="faq-wrap">
    <div class="center head">
      <p class="ey rv">Questions</p>
      <h2 class="sh rv" id="faq-h">Honest Answers</h2>
    </div>
    <div class="acc rv">
      {faq(FAQS)}
    </div>
  </div>
</section>

<!-- ================= 10 FINAL CTA ================= -->
<section class="final on-photo" aria-labelledby="final-h">
  <img class="bgimg" src="img/pilgrimage/final.jpg" alt="" width="2000" height="1200" loading="lazy">
  <div class="shade"></div>
  <div class="rv">
    <p class="ey">Three countries · Three pilgrimages</p>
    <h2 id="final-h">Your next journey begins with a single decision.</h2>
    <p>Three countries. Three distinct pilgrimages. One opportunity to step away from the familiar and experience the world, and yourself, differently.</p>
    <p class="lead">Find the journey that speaks to you.</p>
    <div class="btns"><a class="btn btn-o btn-lg" href="#enquire">Request my place</a></div>
  </div>
</section>

</main>
<div data-ritw="footer" data-variant="mini"></div>
<script src="js/ritw-shell.js"></script>
<script src="js/site.js"></script>
<script src="js/pilgrimage.js"></script>
</body>
</html>
'''

VARIANTS = [
    ("india", "The Incredible India Pilgrimage", "You’ve enquired about The Incredible India Pilgrimage. We look forward to sharing more about the journey through India’s spiritual traditions, the sacred Ganges and the Himalayan foothills."),
    ("egypt", "Awaken the Temple Within – Egypt", "You’ve enquired about Awaken the Temple Within, 23 September–4 October 2027. We look forward to sharing more about the journey through Egypt’s ancient landscapes, the Nile and the wisdom that lies within."),
    ("peru", "A Pilgrimage to Purpose – Machu Picchu", "You’ve enquired about A Pilgrimage to Purpose, 18–28 May 2027. We look forward to sharing more about the ancient Inca Trail, the challenge of the mountains and the journey towards a clearer sense of purpose."),
    ("more", "More than one, or not sure yet", "You’re exploring more than one pilgrimage, or perhaps you’re not sure which one is right for you. That’s absolutely fine. We’ll help you understand the different journeys and find the one that feels right."),
]


def variants():
    out = []
    for i, (k, t, p) in enumerate(VARIANTS):
        on = " on" if i == 0 else ""
        out.append(f'<div class="yours{on}" data-p="{k}"><small>Your enquiry</small><h2>{t}</h2><p>{p}</p></div>')
    return "\n        ".join(out)


CONTACT_NAME = "Rupali Mahendra"
thanks = HEAD.format(
    title="Thank You | Retreats in the Wild Pilgrimages",
    desc="Your enquiry is with us. Here is what happens next.",
    robots='<meta name="robots" content="noindex">\n') + f'''<body data-page="thank-you" class="head-solid">
<div data-ritw="header" data-variant="lp" data-cta="pilgrimages.html#pilgrimages" data-label="The pilgrimages"></div>
<main id="main">

<!-- ================= THANK YOU: message changes with ?p=india | egypt | peru | more ================= -->
<section class="ty" id="top" aria-labelledby="ty-h">
  <div class="wrap grid">
    <div class="rv">
      <span class="tick" aria-hidden="true">{TICK}</span>
      <h1 id="ty-h">Thank you.</h1>
      <p class="lede">Your details are with us. Something in you felt drawn to one of these journeys, and we’re glad you’ve taken the step to find out more.</p>
      <div class="vars">
        {variants()}
      </div>
    </div>
    <!-- [CONFIRM] the named contact for pilgrimage enquiries, phone and email -->
    <figure class="rv d1">
      <img src="img/pilgrimage/ty-side.jpg" alt="Rupali Mahendra in front of the Taj Mahal" width="1200" height="1400">
      <figcaption><img src="img/rupali.jpg" alt="" width="88" height="88"><span><b>{CONTACT_NAME}</b>will be in touch by WhatsApp or phone.</span></figcaption>
    </figure>
  </div>
</section>

<!-- ================= WHAT HAPPENS NEXT ================= -->
<section class="section bg-white" aria-labelledby="next-h">
  <div class="wrap">
    <div class="center head">
      <p class="ey rv">From here</p>
      <h2 class="sh rv" id="next-h">What Happens Next</h2>
    </div>
    <div class="steps">
      <div class="stp rv"><span class="n">01</span><h3>We reach out personally.</h3><p>Someone from our team will contact you by WhatsApp or phone to hear what drew you here and understand which journey you’re considering.</p></div>
      <div class="stp rv d1"><span class="n">02</span><h3>You ask us anything.</h3><p>The itinerary, the facilitators, travelling alone, the physical requirements, the investment or the practical arrangements. We’re here to answer your questions.</p></div>
      <div class="stp rv d2"><span class="n">03</span><h3>You decide in your own time.</h3><p>There’s no pressure to book. We’ll share the information you need so you can decide whether the pilgrimage is right for you.</p></div>
    </div>
    <div class="contact rv">
      <div class="who"><img src="img/rupali.jpg" alt="" width="112" height="112"><div><small>Your contact</small><b>{CONTACT_NAME}</b></div></div>
      <div class="ways"><a href="https://wa.me/264811252122">{WA}WhatsApp</a><a href="tel:+264811252122">{PHONE}+264 (0)81 125 2122</a><a href="mailto:hello@retreatsinthewild.com">{MAIL}hello@retreatsinthewild.com</a></div>
    </div>
  </div>
</section>

<!-- ================= WHILE YOU WAIT ================= -->
<section class="section bg-cream wait" aria-labelledby="wait-h">
  <div class="wrap">
    <div class="center head">
      <p class="ey rv">While you wait</p>
      <h2 class="sh rv" id="wait-h">Take a Closer Look at the Journeys</h2>
      <p class="lede-c rv">Three countries, three different experiences and three invitations to step away from the familiar. Explore the places, people and ideas behind the Retreats in the Wild pilgrimages.</p>
    </div>
    <div class="minis">
      <a class="mini rv" href="pilgrimages.html#india"><img src="img/pilgrimage/card-india.jpg" alt="" width="1067" height="1334" loading="lazy" style="object-position:50% 40%"><div class="b"><small>India · 16–25 Oct 2027</small><b>The Incredible India Pilgrimage</b><span>Agra, Rishikesh and the Himalayas</span></div></a>
      <a class="mini rv d1" href="pilgrimages.html#egypt"><img src="img/pilgrimage/egypt-1.jpg" alt="" width="1600" height="1200" loading="lazy"><div class="b"><small>Egypt · 23 Sept – 4 Oct 2027</small><b>Awaken the Temple Within</b><span>Dahshur, the Nile, Luxor and the Western Desert</span></div></a>
      <a class="mini rv d2" href="pilgrimages.html#peru"><img src="img/pilgrimage/peru-1.jpg" alt="" width="1262" height="947" loading="lazy"><div class="b"><small>Peru · 18–28 May 2027</small><b>A Pilgrimage to Purpose</b><span>Cusco, Sacred Valley and the Inca Trail</span></div></a>
    </div>
    <div class="btns rv">
      <a class="btn btn-fill btn-lg" href="pilgrimages.html#pilgrimages">Explore the Pilgrimages</a>
      <!-- Optional: link to the brochure PDF when it exists [CONFIRM] -->
      <a class="tlink dl" href="#">{DOWN}Download the Pilgrimage Brochure (PDF)</a>
    </div>
  </div>
</section>

<!-- ================= SIGN-OFF ================= -->
<section class="final sign on-photo" aria-labelledby="sign-h">
  <img class="bgimg" src="img/pilgrimage/ty-hero.jpg" alt="" width="2000" height="1250" loading="lazy">
  <div class="shade"></div>
  <div class="rv">
    <img class="mark" src="img/butterfly-mark.png" alt="" width="82" height="67">
    <h2 id="sign-h">We look forward to sharing the journey with you.</h2>
    <p class="team">The Retreats in the Wild team</p>
    <div class="q"><b>Questions before we speak?</b><span>{CONTACT_NAME}<a href="tel:+264811252122">+264 (0)81 125 2122</a><a href="mailto:hello@retreatsinthewild.com">hello@retreatsinthewild.com</a></span></div>
  </div>
</section>

</main>
<div data-ritw="footer" data-variant="mini"></div>
<script src="js/ritw-shell.js"></script>
<script src="js/site.js"></script>
<script src="js/pilgrimage.js"></script>
</body>
</html>
'''

(ROOT / "pilgrimages.html").write_text(landing)
(ROOT / "thank-you.html").write_text(thanks)
print("wrote pilgrimages.html and thank-you.html")
