import csv

def more_general(h1, h2):
    for a, b in zip(h1, h2):
        if not (a == '?' or a == b):
            return False
    return True

def candidate_elimination(data):
    n_attr = len(data[0]) - 1
    S = ['?'] * n_attr
    G = ['?'] * n_attr
    
    for row in data:
        x, label = row[:-1], row[-1].strip().lower()
        
        if label == 'yes':
            if S[0] == '?' or S == list(x):
                S = list(x)
            else:
                for i, val in enumerate(x):
                    if S[i] != val:
                        S[i] = '?'
        
        newG = []
        for g in G:
            if more_general(g, S):
                newG.append(g)
            else:
                if label == 'yes':
                    for i in range(n_attr):
                        if g[i] == '?':
                            if S[i] != x[i]:
                                ng = list(g)
                                ng[i] = S[i]
                                if S[i] != '?':
                                    newG.append(tuple(ng))
        G = newG
    
    return S, G

if __name__ == '__main__':
    fname = input('CSV file path: ').strip()
    
    with open(fname) as f:
        reader = csv.reader(f)
        data = [row for row in reader if row]
        
    S, G = candidate_elimination(data)
    print('S:', S)
    print('G:', G)
