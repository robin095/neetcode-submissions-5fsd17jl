class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}
        for string in strs:
            dicto = {}
            for char in string:
                if char in dicto:
                    dicto[char] += 1
                else: dicto[char] = 1
            res_key = tuple(sorted(dicto.items()))
            if res_key in res:
                res[res_key].append(string)
            else: res[res_key] = [string]
        
        
        return list(res.values())