import sys

visina = input("Unesite zeljenu visinu:")
pascalovTrougao(int(visina))

def pascalovTrougao(br):
    if br == 0:
        return []
    elif br == 1:
        print("[1]")
        return [[1]]
    else:
        new_row = [1]
        result = pascalovTrougao(br-1)
        last_row = result[-1]
        for i in range(len(last_row)-1):
            new_row.append(last_row[i] + last_row[i+1])
        new_row += [1]
        print(new_row)
        result.append(new_row)
    return result



