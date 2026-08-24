def asctapcvt(asc):
    return int(f"{asc:08b}"[::-1], 2)

def strincncd(sr, ar):
    prvtap = 0
    lopnum = 1
    print("PLEASE " + ar + " <- #" + str(len(sr) + 1))
    for x in sr:
        crttap = asctapcvt(ord(x))
        tapmov = prvtap - crttap + 256
        if lopnum % 4 == 0:
            print("PLEASE " + ar + " SUB #" + str(lopnum) + " <- #" + str(tapmov))
        else:
            print("DO " + ar + " SUB #" + str(lopnum) + " <- #" + str(tapmov))
        prvtap = crttap
        lopnum += 1
    prvtap += 256
    print("PLEASE " + ar + " SUB #" + str(lopnum) + " <- #" + str(prvtap))
    print("DO READ OUT " + ar)
ar = input("Give array number (with tail/hybrid): ")
sr = input("Give a String: ")
strincncd(sr, ar)
