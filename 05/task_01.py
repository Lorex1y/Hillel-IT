day1_users = ["alice", "bob", "charlie", "david", "alice", "eva"]
day2_users = ["bob", "frank", "eva", "george", "charlie", "charlie"]

day1_users = set(day1_users)
day2_users = set(day2_users)

#union
print(day1_users | day2_users)
#intersection
print(day1_users & day2_users)
#difference
print(day1_users - day2_users)
