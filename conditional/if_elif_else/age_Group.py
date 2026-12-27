def age_Classification(age):
    if 0<=age<=12:
        return "child"
    elif 13<=age<=17 :
        return "teenager"
    elif 18<= age<=59 :
        return "Adult"
    else :
        return "senior"