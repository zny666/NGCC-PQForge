"""Arbitrary precision model for actual XOF padding, feed-forward and squeezing."""
import re

MASK = (1 << 64)-1

def array(text, name):
    body = re.search(r"\b"+name+r"\[[^\]]+\]\s*=\s*\{(.*?)\};",text,re.S)[1]
    body = re.sub(r"//[^\n]*|/\*.*?\*/","",body,flags=re.S)
    return [int(n,0) for n in re.findall(r"0x[0-9a-fA-F]+|\b\d+\b",body)]

def rotate(x,n):
    n %= 64
    return ((x >> n) | (x << ((64-n)%64))) & MASK

class Model:
    def __init__(self, source, header):
        text = source.read_bytes().decode("latin1")
        h = header.read_bytes().decode("latin1")
        self.rot,self.pi,self.theta,self.rc = [array(text,n) for n in ("pho_rotc","pi_piln","theta_rotc","RC")]
        self.iv = array(h,"IV")
        self.capacity = int(re.search(r"#define CAPACITY_BITS (\d+)",h)[1])
        self.rate = 1600-self.capacity
        self.squeeze = int(re.search(r"#define SQUEEZE_BIT_LENGTH (\d+)",h)[1])
        self.digest_bits = int(re.search(r"#define DIGEST_BIT_LENGTH (\d+)",h)[1])
        assert len(self.rot)==len(self.pi)==25 and len(self.theta)==5 and len(self.rc)==12
        assert len(self.iv)*64==self.capacity and self.squeeze%64==self.rate%64==0

    def permutation(self, values):
        state = list(values)
        for rc in self.rc:
            state[0] ^= rc
            rotated = [rotate(v,n) for v,n in zip(state,self.rot)]
            p,q = [],[]
            for x in range(5):
                plain = weighted = 0
                for y in range(5):
                    plain ^= rotated[x+5*y]
                    weighted ^= rotate(rotated[x+5*y],self.theta[y])
                p.append(plain)
                q.append(weighted)
            linear = list(rotated)
            for x in range(5):
                e = rotate(p[x],26)^rotate(p[(x+4)%5],27)
                f = q[(x+1)%5]^rotate(q[(x+3)%5],36)
                for y in range(5):
                    linear[x+5*y] ^= e^rotate(f,self.theta[y]+26)
            shuffled = [linear[i] for i in self.pi]
            state = list(shuffled)
            for x in range(5):
                a,b,c,d,e = [shuffled[x+5*y] for y in range(5)]
                row = (d^(~b&c&~e),e^(~c&d&~a),a^(~d&e&~b),b^(~e&a&~c),c^(~a&b&~d))
                for y,v in enumerate(row): state[x+5*y]=v&MASK
        return state

    def digest(self, message, bits, requested):
        assert 0 <= bits <= len(message)*8 and 0 <= requested <= 8192
        state = list(reversed(self.iv))+[0]*(25-len(self.iv))
        def transform():
            nonlocal state
            retained = state[:len(self.iv)]
            state = self.permutation(state)
            for i,v in enumerate(retained): state[i] ^= v
        def absorb(block, terminal):
            for i in range(self.rate//64):
                state[24-i] ^= int.from_bytes(block[8*i:8*i+8],"big")
            state[0] ^= terminal
            transform()
        full,rem = divmod(bits,self.rate)
        width = self.rate//8
        for i in range(full): absorb(message[width*i:width*(i+1)],0)
        tail = "".join(f"{b:08b}" for b in message[full*width:])[:rem]
        pad = int(tail+"1"+"0"*(self.rate-1-rem),2).to_bytes(width,"big")
        absorb(pad,int(rem != self.rate-1))
        if rem==self.rate-1: absorb(bytes(width),1)
        result = ""
        while len(result)<requested:
            block = "".join(f"{v:064b}" for v in reversed(state[:self.squeeze//64]))
            result += block[:requested-len(result)]
            if len(result)<requested: transform()
        if not result: return b""
        result += "0"*((-len(result))%8)
        return int(result,2).to_bytes(len(result)//8,"big")

if __name__ == "__main__":
    import sys
    from next_pair import H,R,paths,libraries
    sys.path.insert(0,str(H.parent/"breadth-r03"))
    from parent_hash_api import API
    name = sys.argv[1]
    _,parameter,lane = paths(name)
    root = R/"vendor/ngcc/hash-33/Thunder/Implementations and Test_vector/Thunder-X86/Implementations/Reference_Implementation"/parameter
    model = Model(root/"CryptHash_AlgorithmInstance.c",root/"CryptHash_AlgorithmInstance.h")
    apis = [API(str(p)) for p in libraries(name)]
    checks = 0
    for bits in (0,1,7,8,448,model.rate-1,model.rate,model.rate+1,2*model.rate-1):
        message = bytes((i*31+bits)&255 for i in range(max(1,(bits+7)//8)))
        for requested in (0,1,7,8,model.digest_bits-1,model.digest_bits,2048):
            expected = model.digest(message,bits,requested)
            outputs = [a.call(message,bits,requested,7) for a in apis]
            assert outputs[0]==outputs[1]
            assert outputs[0][0]==0 and outputs[0][1][:len(expected)]==expected
            assert outputs[0][1][len(expected):]==b"\xa5"*(256-len(expected))
            checks+=1
    print(f"PASS {name}: {checks} paired model/API cases including nonbyte output and repeated squeezing")
