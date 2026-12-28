import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
public = root / "public"
assert (public / "index.html").is_file()
assert (public / "404.html").is_file()
game = public / "wisdom-island" / "index.html"
assert hashlib.sha256(game.read_bytes()).hexdigest() == "4f827000a17a680c6ab5e5e811963c19d13850c05864a9900fc325d32f0a7aee"
cover = (public / "wisdom-island" / "cover.webp").read_bytes()
assert cover[:4] == b"RIFF" and cover[8:12] == b"WEBP"
lobby = (public / "index.html").read_text()
assert 'href="./wisdom-island/"' in lobby and 'src="./wisdom-island/cover.webp"' in lobby
config = json.loads((root / "wrangler.json").read_text())
assert config["name"] == "game-hub"
assert config["routes"] == [{"pattern": "games.haicechina.com", "custom_domain": True}]
assert config["workers_dev"] is False
assert config["assets"]["directory"] == "./public"
print("PASS: lobby, game integrity, cover, routes")
