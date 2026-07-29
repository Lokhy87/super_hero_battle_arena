from pathlib import Path

from superhero_battle_arena.scraping.parser import parse_hero


html_path = Path("data/raw/batman.html")
html = html_path.read_text(encoding="utf-8")

hero = parse_hero(html)

print(hero)