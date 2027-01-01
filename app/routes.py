import os

from flask import abort, render_template, url_for

from app import app
from app.transformers import SERVICE
from app.switching import SWITCH
from app.copy_site import PAGES
from app.privacy import PRIVACY


COMPANY = {
    "name": "Progress-Elektro UG (haftungsbeschränkt)",
    "director": "Natallia Samak",
    "street": "Sandkaulerweg 8",
    "postcode": "50354",
    "city": "Hürth",
    "court": "Amtsgericht Köln",
    "registration": "HRB 123593",
}


TEMPLATES = {"schalthandlungen": "switching.html", "index": "base.html", "transformatorenwartung": "transformer.html", "impressum": "impressum.html", "datenschutz": "datenschutz.html"}


def preview_name(lang, section):
    if section == "index":
        return "index.html" if lang == "de" else f"{lang}.html"
    return f"{section}.html" if lang == "de" else f"{section}-{lang}.html"


def home(lang="de", offline=False, *, section="index"):
    if lang not in PAGES:
        abort(404)

    def asset(name):
        return "../static/" + name if offline else url_for("static", filename=name)

    def page(code, target=section):
        if offline:
            return preview_name(code, target)
        return url_for(target, lang=code)

    return render_template(
        TEMPLATES[section],
        lang=lang, t=PAGES[lang], asset=asset, page=page, company=COMPANY,
        service=SERVICE[lang], switch=SWITCH[lang], is_legal=section in ("impressum", "datenschutz"), section=section, privacy=PRIVACY[lang],
        homepage=page(lang, "index"), imprint_url=page(lang, "impressum"),
        privacy_url=page(lang, "datenschutz"),
        email=os.getenv("PROGRESS_CONTACT_EMAIL", "info@progress.cx").strip(),
        languages={"de": "Deutsch", "ru": "Русский", "en": "English"},
        pictures=("solar-koeln", "speicher", "wallbox"),
    )


@app.route("/", defaults={"lang": "de"})
@app.route("/<lang>/")
def index(lang):
    return home(lang)


@app.route("/impressum/", defaults={"lang": "de"})
@app.route("/<lang>/impressum/")
def impressum(lang):
    return home(lang, section="impressum")


@app.route("/datenschutz/", defaults={"lang": "de"})
@app.route("/<lang>/datenschutz/")
def datenschutz(lang):
    return home(lang, section="datenschutz")


@app.route("/transformatorenwartung/", defaults={"lang": "de"})
@app.route("/<lang>/transformatorenwartung/")
def transformatorenwartung(lang):
    return home(lang, section="transformatorenwartung")


@app.route("/schalthandlungen/", defaults={"lang": "de"})
@app.route("/<lang>/schalthandlungen/")
def schalthandlungen(lang):
    return home(lang, section="schalthandlungen")
