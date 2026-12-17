# 1. Collections (7 min)
# Make a headlines list of 6 made-up strings
headlines = ["Bank X beats Q3 earnings estimates", "Regulator fines custodian over settlement delays", "Private banking reset coming month", "India's banks looking for new regulations", "Many small banks are facing new challenges after recent policy changes", "Banking reset on the cards"]

# count how often each word appears across all headlines, then print the top 3
word_count = dict()

for headline in headlines:
    headline_words = headline.split()
    for word in headline_words:
        count = word_count.get(word, 0) + 1
        word_count[word] = count
print(word_count)

# make a labels list such as ["positive", "negative", "positive", "neutral"] and print its unique values.

labels_list =  ["positive", "negative", "positive", "neutral"]
labels_set = set(labels_list)
print(labels_set)

# 2. Comprehensions (6 min)
# keep only the headlines with more than 5 words. Hint: len(h.split()), plus an if at the end of the comprehension.

more_than_5_words_headlines = [headline for headline in headlines if len(headline.split()) > 5]
print(more_than_5_words_headlines)

# build {headline: number_of_characters}. The syntax is {key: value for x in items}

dict_word_count_per_headline = {headline: len(headline.split()) for headline in headlines if len(headline.split()) > 5}
print(dict_word_count_per_headline)

# 3. Functions (5 min)
# Write clean(text: str, lower: bool = True) -> str. It strips whitespace, and it lowercases only when lower is True.

def clean (text: str, lower: bool=True):
    no_white_space_str = text.strip()
    if lower:
        no_white_space_str = no_white_space_str.lower()
    return no_white_space_str

str_with_whitespace = " I am a genius ! "
print(clean(str_with_whitespace))
print(clean(str_with_whitespace, False))
print(f"strip -->> {str_with_whitespace.strip()}")


# Call it three ways: clean("  Hello "), clean("  Hello ", False), and clean("  Hello ", lower=False). 
# Notice the keyword call in the last one, which Java doesn't have.

print(clean("  Hello "))
print(clean("  Hello ", False))
print(clean("  Hello ", lower=False))

# Then apply it to every headline with a comprehension.

clean_headlines = [clean(headline) for headline in headlines]
print(clean_headlines)

# 4. Dataclasses (7 min)

from dataclasses import dataclass, field

@dataclass(frozen=True)
class Trade:
    ticker: str
    qty : int
    side : str = "BUY"
    # tags: list[str] = []
    tags: list[str] = field(default_factory = list)

# Create an instance (using the default side="BUY")
t1 = Trade("Apple", 100)
t2 = Trade("Apple", 80, "BUY")
t3 = Trade("Apple", 20, "SELL")
t4 = Trade("Apple", 100, "BUY")
# t5 = Trade() Won't compile because of absence of default constructor __init()__

# Free __repr__ gives a clean, readable string output
print(t1) 
print(t2)
print(t3)

# Free __eq__ compares field values rather than memory addresses
print(t1 == t4)

# print(t5) 

t6 = Trade("Apple", 120)
# t6.tags = ["Tech", "Mobile"] // with frozen = True, becomes an immutable object
print(t6)

t7 = Trade("Apple", 120, tags=["US", "Major"])
print(t7)
