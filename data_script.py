# data_script.py - Teenon data structures ka upyog

# 1. TUPLE ( () ): Data jo badalta nahi hai.
# Maksad: Coordinates, Ya ek record jise change nahi karna hai.
user_location = (28.6, 77.2) 
# Latitude aur Longitude - yahi rahenge, isliye Tuple

print("\n--- TUPLE (Location) ---")
print(f"Latitude: {user_location[0]}")
# user_location[0] = 30.0 <-- Yeh Error dega, Kyunki Tuple change nahi hota.

# 2. SET ( {} ): Unique (anokhe) items ke liye.
# Maksad: Duplicate entries ko hatana.
user_skills = {"python", "linux", "networking", "python", "git"}

print("\n--- SET (Unique Skills) ---")
print(f"Original list mein 'python' do baar hai, Set bana toh: {user_skills}")
print(f"Skills ki sankhya: {len(user_skills)}")

# Set mein naya item jodna
user_skills.add("hacking")
print(f"Nayi skill jodi gayi: {user_skills}")


# 3. DICTIONARY ( {} ): Key-Value pairs mein data.
# Maksad: Cheezon ko naam (key) se pahchanna.
user_profile = {
    "username": "hacker_in_making",
    "level": "beginner",
    "points": 500
}

print("\n--- DICTIONARY (User Profile) ---")
print(f"User ka current level: {user_profile['level']}")

# Dictionary mein value badalna (Python ka ek bada fayda)
user_profile["points"] = user_profile["points"] + 100
user_profile["level"] = "intermediate"

# Dictionary ko loop karna
print("\n--- Updated Profile ---")
for key, value in user_profile.items():
    print(f"  {key}: {value}")
