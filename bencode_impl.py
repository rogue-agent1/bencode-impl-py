def encode(obj):
    if isinstance(obj, int): return f"i{obj}e".encode()
    if isinstance(obj, bytes): return f"{len(obj)}:".encode() + obj
    if isinstance(obj, str): return encode(obj.encode())
    if isinstance(obj, list): return b"l" + b"".join(encode(x) for x in obj) + b"e"
    if isinstance(obj, dict):
        items = sorted(obj.items(), key=lambda x: x[0] if isinstance(x[0],bytes) else x[0].encode())
        return b"d" + b"".join(encode(k)+encode(v) for k,v in items) + b"e"
def decode(data, i=0):
    if data[i:i+1]==b'i':
        end=data.index(b'e',i); return int(data[i+1:end]),end+1
    if data[i:i+1]==b'l':
        items=[]; i+=1
        while data[i:i+1]!=b'e': v,i=decode(data,i); items.append(v)
        return items,i+1
    if data[i:i+1]==b'd':
        obj={}; i+=1
        while data[i:i+1]!=b'e': k,i=decode(data,i); v,i=decode(data,i); obj[k]=v
        return obj,i+1
    colon=data.index(b':',i); n=int(data[i:colon]); s=colon+1
    return data[s:s+n],s+n
if __name__ == "__main__":
    for obj in [42, b"hello", [1,b"two",3], {b"a":1,b"b":[2]}]:
        e=encode(obj); d,_=decode(e)
        assert d==obj
        print(f"OK {obj!r}")
    print("All tests passed!")
