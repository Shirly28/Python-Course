from collections import Counter

street_names = [
    "תירוש",
    "תירוש",
    "שדות מיכה",
    "שדות מיכה",
    "גפן",
    "גפן",
    "שקד",
    "השקד",
    "ערבה",
    "הערבה",
    "אורן",
    "האורן",
    "תאנה",
    "התאנה",
    "רימון",
    "הרימון",
    "אלה",
    "האלה",
    "צפצפה",
    "הצפצפה"
]

counter = Counter(street_names)
top_10 = counter.most_common(10)

for name, count in top_10:
    print(f"{name}: {count}")
