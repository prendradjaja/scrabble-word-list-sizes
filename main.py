import sys

def main(path):
    words = []
    for line in open(path):
        word = line.strip().split()[0]
        words.append(word)
    tiers = [
        [
            ('2 letter words', [w for w in words if len(w) == 2]),
        ],
        [
            ('3 letter words', [w for w in words if len(w) == 3]),
            ('JXQZ 4s', fours_1 := [w for w in words if len(w) == 4 and has_jxqz(w)]),
            ('Three vowel 4s', fours_2 := [w for w in words if len(w) == 4 and count_vowels(w) >= 3]),
            ('Q words with no U', [w for w in words if 'Q' in w and 'U' not in w]),
            ('Top 100 7s and 8s', dummy_list(200)), # 100 * 2
        ],
        [
            ('4s with scoring tiles', fours_3 := set(w for w in words if len(w) == 4 and has_scoring_tile(w)) - set(fours_1) - set(fours_2)),
            ('Four vowel 5s', fives_1 := [w for w in words if len(w) == 5 and count_vowels(w) >= 4]),
            ('JQXZ 5s', fives_2 := [w for w in words if len(w) == 5 and has_jxqz(w)]),
            ('Top 500 7s and 8s', dummy_list(800)), # Remainder of the 500 is 400, 400 * 2 = 800
        ],
        [
            ('Rest of the 4s', set(w for w in words if len(w) == 4) - set(fours_1) - set(fours_2) - set(fours_3)),
            ('5s with scoring tiles', fives_3 := set(w for w in words if len(w) == 5 and has_scoring_tile(w)) - set(fives_1) - set(fives_2)),
            ('Top 1000 7s and 8s', dummy_list(1000)), # Remainder of the 1000 is 500, 500 * 2 = 1000
        ],
        [
            ('Rest of the 5s', set(w for w in words if len(w) == 5) - set(fives_1) - set(fives_2) - set(fives_3)),
            ('Top 2000 7s and 8s', dummy_list(2000)), # Remainder of the 2000 is 1000, 1000 * 2 = 2000
        ],
    ]

    for n, tier in enumerate(tiers, 1):
        tier_total = 0
        lines_to_print = []
        for name, lst in tier:
            lines_to_print.append(f'  {name.ljust(25)} {str(len(lst)).rjust(5)}')
            tier_total += len(lst)
        print(f'Tier {n}: {tier_total}')
        for line in lines_to_print:
            print(line)
        print()

    print('Tier 6+:')
    print(f'  Sixes:        {len([w for w in words if len(w) == 6])}')
    print(f'  Continue 7s:  {len([w for w in words if len(w) == 7]) - 2000}')
    print(f'  Continue 8s:  {len([w for w in words if len(w) == 8]) - 2000}')

def has_jxqz(word):
    return any(c in word for c in 'JXQZ')

def has_scoring_tile(word):
    # I'm not sure exactly which tiles Will considers scoring tiles.
    # Relevant info:
    # - In other videos, he calls JXQZS the power tiles, CHMPY the hybrid tiles, and BFVWK the heavy
    #   tiles.
    # I'll just use the criterion "tiles worth 4 or more points."
    return any(c in word for c in 'FHVWYKJXQZ')

def count_vowels(word):
    return sum(1 for c in word if c in 'AEIOU')

def dummy_list(n):
    return [None for _ in range(n)]

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <path_to_words.txt>")
        sys.exit(1)
    main(sys.argv[1])
