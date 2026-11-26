# # Write a Program in python/JAVA to calculate the probability of events based on sample spaces, such
# # as drawing specific cards from a deck.



# 1. fractions.Fraction (Built-in)

# Probability is best viewed as a fraction (e.g., \(1/4\) instead of \(0.25\)). Python's fractions library lets you display exact fractional probabilities automatically reduced to their lowest terms.

# 2. itertools (Built-in)

# If you need to calculate complex sample spaces—like drawing 5 specific cards from a deck of 52—you need combinations. The itertools.combinations() tool lets you find or count sample spaces instantly without writing massive manual loops.


from fractions import Fraction
import math

# Define the absolute constants of a standard deck
TOTAL_DECK = 52
CARDS_PER_SUIT = 13
SUITS_COUNT = 4
KINGS_IN_DECK = 4

print("--- Single Draw (Pure Math) ---")
# Probability of a King: Favorable / Total
prob_king = Fraction(KINGS_IN_DECK, TOTAL_DECK)
print(f"Probability of drawing a King: {prob_king} ({float(prob_king):.2%})\n")


print("--- 5-Card Hand Probability (Pure Math) ---")
# 1. Total possible 5-card hands out of 52 cards (52C5)
total_hands = math.comb(TOTAL_DECK, 5)

# 2. Let's calculate the probability of getting a "Flush" (5 cards of the same suit)
# Ways to pick 1 suit out of 4 * Ways to pick 5 cards out of that suit's 13 cards
favorable_flush_hands = math.comb(SUITS_COUNT, 1) * math.comb(CARDS_PER_SUIT, 5)

prob_flush = Fraction(favorable_flush_hands, total_hands)

print(f"Total sample space size: {total_hands} combinations")
print(f"Favorable Flush hands:   {favorable_flush_hands} combinations")
print(f"Probability of a Flush:  {prob_flush} ({float(prob_flush):.4%})")
