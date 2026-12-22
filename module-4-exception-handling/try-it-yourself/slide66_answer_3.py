# Module 4, slide 66: BlockedWordError: helper raises, caller catches
class BlockedWordError(Exception):
    pass


BLOCKED = ["scam", "casino"]


def check_post(text):
    for word in BLOCKED:
        if word in text.lower():
            raise BlockedWordError(f"Blocked word: {word}")


posts = ["Clean-up drive on Saturday!", "Win big at the CASINO!"]

for post in posts:
    try:
        check_post(post)
    except BlockedWordError as e:
        print("Rejected:", e)
    else:
        print("Posted:", post)
