import feedparser

NewsFeed = feedparser.parse("http://feeds2.feedburner.com/settrade/researchAll?format=xml")

print("------keys of feed--------")
print(NewsFeed.entries[0].keys())
entry = NewsFeed.entries[0]

print("------News Published--------")
print(entry.published)
print("------News Title--------")
print(entry.title)
print("------News Link--------")
print(entry.link)
print("------News picture--------")
print(entry.links[1].href)
print("------News Description--------")
print(entry.description)