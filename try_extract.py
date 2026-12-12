from rabbithole.extract import extract_claims
from rabbithole.tools.fetch import fetch_page

page = fetch_page("https://en.wikipedia.org/wiki/Assassination_of_John_F._Kennedy")
claims = extract_claims(page, "Did the CIA play a role in the JFK assassination?")

print("Verified claims:", len(claims))
for c in claims:
    print("-", c["claim"])
    print("  excerpt:", c["excerpt"])
    print("  relation:", c["relation"])