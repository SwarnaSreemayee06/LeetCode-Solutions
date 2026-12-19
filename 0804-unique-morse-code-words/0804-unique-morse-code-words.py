class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:
          morse= [".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---", "-.-", ".-..", "--", "-.", "---", ".--.", "--.-", ".-.", "...", "-", "..-", "...-", ".--", "-..-", "-.--", "--.."]
          X=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
          D={}
          D=dict(zip(X,morse))
          S=set()
          for word in words:
            Y=''
            for ch in word:
                Y+=D[ch]
            S.add(Y)
          return len(S)
        
        