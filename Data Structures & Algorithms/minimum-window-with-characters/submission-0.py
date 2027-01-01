class Solution:
    def minWindow(self, s: str, t: str) -> str:
        counT={}
        window={}
        res,resLen=[-1,-1], float("infinity")

        for c in t:
            counT[c]=1+counT.get(c,0)

        have,need=0,len(counT)
        l=0
        for r in range(len(s)):
            x=s[r]
            window[x]=1+window.get(x,0)

            if x in counT and window[x]==counT[x]:
                have+=1
            
            while have==need:
                if (r-l+1)<resLen:
                    res=[l,r]
                    resLen=(r-l+1)

                window[s[l]]-=1

                if s[l] in counT and window[s[l]]<counT[s[l]]:
                    have-=1
                l+=1
        l,r=res
        return s[l:r+1] if resLen!=float("infinity") else ""
