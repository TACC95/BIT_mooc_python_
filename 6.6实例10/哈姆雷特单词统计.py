from collections import Counter
def getText():
    txt = open("hamlet.rtf", 'r').read().lower()
    for ch in '!"$%^&*()_+-[]{}@#<>,.\|/=;:~?1234567890':
        txt = txt.replace(ch, ' ')

    for ch in "'":
        txt = txt.replace(ch, ' ')

    return txt

def main():
    hamletTxt = getText().split()
    counts = Counter()
    for txt in hamletTxt:
        counts[txt]+=1
    items = list(counts.items())
    items = sorted(items, key = lambda x : x[1], reverse = True)

    print("前10出现次数最多的单词")
    for i in range(10):
        word, count = items[i]
        print(f"{word:<10}{count:>5}")

if __name__ == "__main__":
    main()