"""Prints one part of a long text file, small enough not to be cut off: python -I part.py <file> <number from 1>"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
t=open(sys.argv[1],encoding='utf8').read();n=int(sys.argv[2]);S=28000;k=-(-len(t)//S)
print(f'--- part {n} of {k}\n'+t[(n-1)*S:n*S])
