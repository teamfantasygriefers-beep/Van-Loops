import json
A='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'
S=json.load(open('rb_stops.json'))
NAMES=S['names']; PTS=S['pts']
LINES=open('rb_matrix.txt').read().rstrip('\n').split('\n')
def dm(i,j):
    s=LINES[i][j*4:j*4+4]
    return A.index(s[0])*64+A.index(s[1]), A.index(s[2])*64+A.index(s[3])
