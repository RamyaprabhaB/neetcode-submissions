class Solution:

    def encode(self, strs: List[str]) -> str:
        res=""
        for i in strs:
            res+=str(len(i))+"#"+i
        return res

     
#  5#hello4#world
    def decode(self, s: str) -> List[str]:
        res=[]
        i=0
        while i <len(s):
            j=i
            while s[j] is not "#":
                j+=1
            l=int(s[i:j])
            word=s[j+1:j+l+1]
            res.append(word)
            i=j+1+l
        return res




























   # res=""
        # for i in strs:
        #     res+= str(len(i))+"*"+i
        # return res

        



        # res=[]
        # i=0
        # while i<len(s):
        #     j=i
        #     while s[j]!="*":
        #         j+=1
        #     l=int(s[i:j])
        #     res.append(s[j+1:j+1+l])
        #     i = j + 1 + l
        # return res
