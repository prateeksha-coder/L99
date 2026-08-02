hearts = 13
spades = 13
diamonds = 13
clubs = 13

total = 52

prob_spade = spades / total
prob_heart_given_spade = hearts / (total - 1)

print("P(Second Heart | First Spade) =", round(prob_heart_given_spade,3))
print("Joint Probability =", round(prob_spade * prob_heart_given_spade,3))