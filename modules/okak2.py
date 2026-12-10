import modules.okak1

def s52(a):
    if a > 0:
        return(modules.okak1.s1(a, a))
        
def MegaStage1():
    cwa = 0
    fwaw = True
    while fwaw:
        cwa += 1
        tmp1 = cwa * 2 / 3
        tmp2 = modules.okak1.s4(cwa, tmp1)
        if tmp2 > 0:
            ecafe = s52(tmp2)
            if ecafe > 20:
                return(ecafe)
                fwaw = False
