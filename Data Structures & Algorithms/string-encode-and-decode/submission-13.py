class Solution:

    def encode(self, strs: List[str]) -> str:
        
        # ["Hell5", "//23df"]
        # '5/Hell56///23df'
        l = []
        for i in strs:
            l.append(str(len(i)) + '/' + i)
        
        return "".join(l)


    def decode(self, s: str) -> List[str]:
        index = 0
        res = []

        while index < len(s):
            length = ""

            while s[index] != '/':
                length += s[index]
                index += 1

            num = int(length)

            index += 1          # skip '/'

            start = index
            end = start + num

            res.append(s[start:end])

            index = end

        return res

        # first read the word length

        # ignore / and read the word by the length of word

        # and append to the list we would like to return
        
        # loop until index > the global word length



        return res

        # [5,5]
        # ["Hello", "World"] [0:5], [5,10]
        #        0, 5    [0:5] 
        #1, 6    [5:11]
        #2, 7    [11:18]
        #        [18: ]