print("Algorand Interview Analyzer System")

candidate_name = input("Enter candidate name: ")
score = int(input("Enter interview score: "))

print("\nCandidate:", candidate_name)
print("Score:", score)

if score >= 70:
    print("Result: Selected")
else:
    print("Result: Rejected")
