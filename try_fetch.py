from rabbithole.tools.fetch import fetch_page

page = fetch_page("https://en.wikipedia.org/wiki/Assassination_of_John_F._Kennedy")
print("Title:", page["title"])
print("Date:", page["date"])
print("Text length:", len(page["text"]))
print(page["text"][1500:2000])