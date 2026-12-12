from rabbithole.tools.search import web_search

for r in web_search("JFK assassination CIA declassified documents"):
    print(r["title"])
    print(r["url"])
    print(r["snippet"][:150])
    print()