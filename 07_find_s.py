import csv
import sys

def most_specific_hypothesis(data):
    n_attr = len(data[0]) - 1
    S = ['?' for _ in range(n_attr)]
    for row in data:
        attrs, label = row[:-1], row[-1].strip().lower()
        if label == 'yes':
            for i,a in enumerate(attrs):
                if S[i] == '?' or S[i] == a:
                    S[i] = a
                else:
                    S[i] = 'Ø'  # inconsistent -> no hypothesis
    return S

if __name__ == "__main__":
    fname = input("CSV file path: ").strip()
    with open(fname) as f:
        reader = csv.reader(f)
        data = [row for row in reader if row]
    S = most_specific_hypothesis(data)
    print("Most specific hypothesis:", S)
