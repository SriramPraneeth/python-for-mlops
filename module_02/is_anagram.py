def isAnagram(s, t):
        s= s.lower().replace(" ","")
        t= t.lower().replace(" ","")
        if len(s) != len(t):
            return False
        countS, countT = {} , {}
        for i in range(len(s)):
            countS[s[i]] =1+countS.get(s[i],0)
            countT[t[i]] = 1+countT.get(t[i],0)
        return countS == countT

word1 = 'listen'
word2= 'slient'

print(f" Are words: {word1} and {word2} Anagrams ? {isAnagram(word1, word2)}")