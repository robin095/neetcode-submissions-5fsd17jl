class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        first_list = []
        for string in strs:
            dicto = {}
            for char in string:
                if char in dicto:
                    dicto[char] += 1
                else: dicto[char] = 1
            first_list.append([string, dicto])
        
        res = {}
        for item in first_list: 
            item[1] = tuple(sorted(item[1].items()))
        
        for item in first_list:
            if item[1] in res:
                res[item[1]].append(item[0])
            else: res[item[1]] = [item[0]]
        
        return list(res.values())
        

        