from collections import Counter


from pathlib import Path
input_path = Path(__file__).parent / "input"

with open(input_path, encoding="utf-8") as f:
    text = f.read()
    

SEQUENCE="roygbv"

def sequence_to_int(input_lettre):
    input_lettre = input_lettre.replace("r","0")
    input_lettre = input_lettre.replace("o","1")
    input_lettre = input_lettre.replace("y","2")
    input_lettre = input_lettre.replace("g","3")
    input_lettre = input_lettre.replace("b","4")
    input_lettre = input_lettre.replace("v","5")
    return input_lettre

def distance(input_lettre):
    input_number = sequence_to_int(input_lettre)
    input_number= "0"+input_number
    distance=0
    for i in range(len(input_number)-1):
        increment=1
        while (int(input_number[i]) + increment) % 6 != int(input_number[i+1]):
            increment+=1
        distance += increment
    return distance

def rearrange (input):
    count = Counter(input)
    output=""
    for i in range(len(SEQUENCE)):
        output+= SEQUENCE[-i]* count[SEQUENCE[-i]]
    return output
    
    
    
def maxdistance(input_lettre):
    return distance(rearrange(input_lettre))
        

assert distance("roygbv")==11
assert distance("vbgyor")==30
assert distance("vvvvvv")==35

assert maxdistance("vrvbvg")==33
assert maxdistance("groovyyoyo")==55
assert maxdistance("roygbvroygbvroygbv")==103


if __name__ == "__main__":
    print(distance(text))
    print(maxdistance(text))