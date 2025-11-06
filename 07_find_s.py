import csv
import sys

def most_specific_hypothesis(data):
    n_attr = len(data[0]) - 1
    S = ['?'] * n_attr
    
    for row in data:
        attrs, label = row[:-1], row[-1].strip().lower()
        
        if label == 'yes':
            for i, a in enumerate(attrs):
                if S[i] == '?' or S[i] == a:
                    S[i] = a
                else:
                    S[i] = 'inconsistent'
    
    return S if '?' not in S else None  # Return hypothesis if found

if __name__ == '__main__':
    fname = input('CSV file path: ').strip()
    
    with open(fname) as f:
        reader = csv.reader(f)
        data = [row for row in reader if row]
        
    S = most_specific_hypothesis(data)
    print('Most specific hypothesis:', S)
