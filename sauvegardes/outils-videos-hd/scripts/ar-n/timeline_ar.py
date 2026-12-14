import bisect,json
o=json.load(open('/tmp/hdt/offs.json'))
G=0.15
O3n=62.22; L3=6.38+14.76+(38.3665-24.7); O4n=O3n+L3+G; A2L=35.97+2.5; O5n=O4n+A2L+G; O7n=O5n+87.17+G; TBn=O7n+24.35+G; TCn=TBn+13.1; O8n=TCn+4.8; END=O8n+21.66+0.4
O3,O4,O5,TB=o['O3'],o['O4'],o['O5'],o['TB']
NA=[(0,0),(60.0,62.0),(O3,O3n),(O3+6.38,O3n+6.38),(O3+6.46,O3n+6.48),(O3+10.98,O3n+6.38+3.28),(O3+17.29,O3n+6.38+9.61),(O3+24.7,O3n+21.14),
    (O4,O4n+0.3),(O4+1.6,O4n+2.9),(O4+4.01,O4n+5.87),(O4+10.05,O4n+11.46),(O4+15.93,O4n+16.73),(O4+19.6,O4n+20.4),(O4+24.3,O4n+24.1),(O4+25.02,O4n+24.8),(O4+28.6,O4n+30.84),(O4+32.3,O4n+34.34),
    (O5,O5n),(TB,TBn)]
A=[a for a,b in NA]; B=[b for a,b in NA]
def MA(t):
    if t>=A[-1]: return B[-1]+(t-A[-1])
    i=bisect.bisect_right(A,t)-1
    if i<0: return t
    return B[i]+(B[i+1]-B[i])*(t-A[i])/(A[i+1]-A[i])
