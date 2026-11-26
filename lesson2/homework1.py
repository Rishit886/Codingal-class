friends = {
    "Rishit": "9 March",
    "Ayushman": "15 July",
    "Ananya": "22 November",
    "Priya": "21 December",
    "Harry": "20 January",
}
name = input("Enter friend's name: ")
birthday = friends.get(name)
if birthday:
    print(f"{name}'s birthday is {birthday}.")
else:
    print("Friend not found")
