class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dictA, dictB = {}, {}
        s_list = list(s)
        t_list = list(t)

        for i in s_list:
            dictA[i] = dictA.get(i, 0) + 1

        for j in t_list:
            dictB[j] = dictB.get(j, 0) + 1

        return dictA == dictB