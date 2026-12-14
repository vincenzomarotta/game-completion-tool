# decrypt_save.py <user.dat> <out.json>: .NET string record -> base64 -> AES-256-ECB -> JSON (HK and Silksong)
import sys, base64
from Crypto.Cipher import AES
b = open(sys.argv[1], "rb").read()
p, n, shift = 22, 0, 0
while True:
    x = b[p]; p += 1; n |= (x & 127) << shift; shift += 7
    if not x & 128: break
raw = AES.new(b"UKu52ePUBwetZ9wNX88o54dnfKRu0T1l", AES.MODE_ECB).decrypt(base64.b64decode(b[p:p + n]))
open(sys.argv[2], "wb").write(raw[:-raw[-1]])
