import json
import urllib.request
from datetime import datetime, timezone

URL = "https://api.frankfurter.app/latest?from=USD"

def main():
    with urllib.request.urlopen(URL, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    rates = data.get("rates", {})
    rates["USD"] = 1.0

    output = {
        "base": "USD",
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "date": data.get("date"),
        "source": "Frankfurter (ECB)",
        "rates": dict(sorted(rates.items())),
    }

    with open("rates.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    main()
