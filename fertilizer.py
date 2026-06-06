def recommend_fertilizer(n,p,k):
    if n < 50:
        return "Urea"
    elif p < 40:
        return "DAP"
    else:
        return "NPK Fertilizer"