'''
A 3-day tech workshop collected attendee registrations separately for each day. You are given three lists (day1, day2, day3) of email addresses — lists may contain duplicates (people registering multiple times) and email case may vary (Upper/Lower).
Write a Python program that:
Cleans each day's list (normalizes case, removes duplicates).
Prints the total number of unique attendees across all days.
Prints the list of attendees who attended all three days.
Prints the list of attendees who attended exactly one day.
Prints pairwise overlap counts (day1 & day2, day2 & day3, day1 & day3).
Produces a final report with counts and sorted lists for each of the above outputs.
'''
def report(day1,day2,day3):
    d1=set(day1)
    d2=set(day2)
    d3=set(day3)
    print("Day 1: ",d1)
    print("Day 2: ",d2)
    print("Day 3: ",d3)
    print(f"{len(d3|d2|d1)} Unique Attendees: ",d3|d2|d1)
    print(f"{len(d3&d2&d1)} Attended all 3 days: ",d3&d2&d1)
    print(f"{len(d3-(d2|d1))} Attended exactly one day: ",d3-(d2|d1))
    print(f"Pairwise overlap: {d1&d2},{d2&d3},{d3&d1}")

l1=input("Enter mails for Day 1: ").split()
l2=input("Enter mails for Day 2: ").split()
l3=input("Enter mails for Day 3: ").split()
report(l1,l2,l3)
