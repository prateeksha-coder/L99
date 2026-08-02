music = int(input("Music club students: "))
sports = int(input("Sports club students: "))
art = int(input("Art club students: "))

total = music + sports + art

prob_music = music / total
prob_sports_given_music = sports / (total - 1)

print("P(Second Sports | First Music) =", round(prob_sports_given_music,3))
print("Joint Probability =", round(prob_music * prob_sports_given_music,3))