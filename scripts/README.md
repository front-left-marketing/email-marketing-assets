# Scripts

## build_hero.py
Deterministic email hero builder. See ../CONVENTIONS.md and the email-marketing
skill's hero-builder.md for full docs.

Setup:
    pip install -r requirements.txt

Run:
    python3 build_hero.py --bg <photo> --logo <logo.png> \
        --title "CITY" --subtitle "PRESALE INFO" --out <output.jpg>

Locked layout: logo centred top-third, title lower-third, bottom scrim.
Drop a brand .ttf in scripts/fonts/ and wire into load_font() for branded type.
