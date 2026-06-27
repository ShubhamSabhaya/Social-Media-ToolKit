hashtags = {
    "fitness": ["#fitness", "#gym", "#workout", "#health", "#bodybuilding"],
    "gaming": ["#gaming", "#gamer", "#freefire", "#bgmi", "#esports"],
    "travel": ["#travel", "#wanderlust", "#trip", "#explore", "#adventure"],
    "fashion": ["#fashion", "#style", "#ootd", "#model", "#trend"]
}

niche = input("Enter your niche: ").lower()

if niche in hashtags:
    print("Suggested Hashtags:")
    for tag in hashtags[niche]:
        print(tag)
else:
    print("Niche not found. Try fitness/gaming/travel/fashion")

captions = {
    "fitness": [
        "No pain no gain ",
        "Push yourself every day ",
        "Strong body, strong mind."
    ],
    
    "gaming": [
        "Born to play ",
        "Winner winner chicken dinner ",
        "Level up everyday!"
    ],
    "travel": [
        "Collect memories, not things ",
        "Adventure awaits ",
        "Lost but loving it."
    ]
}

import random

post_type = input("Enter post type: ").lower()

if post_type in captions:
    print("Suggested Caption:")
    print(random.choice(captions[post_type]))
else:
    print("Post type not found.")
def engegment_rate(likes,followers,comments):
    return((likes+comments)/followers)*100
followers = int(input("followers:"))
likes = int(input("likes:") )
comments = int(input("comments:"))
rate = engegment_rate(likes,followers,comments)
print("engagment rate:",round(rate,2),"%")