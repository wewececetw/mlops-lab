def guess(petal_length, petal_width):
    if(petal_length < 2):
        return "setosa"
    else:
        return "other"    

print(guess(1.4,0.2))