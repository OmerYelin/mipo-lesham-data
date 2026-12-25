import json
from datetime import datetime, timezone
import holidays

def main():
    now_utc = datetime.now(timezone.utc)
    years = [now_utc.year, now_utc.year + 1]
    by_country = {}

    for code in sorted(holidays.list_supported_countries().keys()):
        if len(code) != 2:
            continue
        try:
            country_holidays = holidays.country_holidays(code, years=years)
        except Exception:
            continue

        items = [
            {
                "date": day.isoformat(),
                "name": name,
                "country_code": code,
            }
            for day, name in sorted(country_holidays.items())
        ]
        if items:
            by_country[code] = items

    output = {
        "updated_at": now_utc.isoformat(),
        "years": years,
        "source": "python-holidays",
        "holidays": by_country,
    }

    with open("holidays.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    main()
