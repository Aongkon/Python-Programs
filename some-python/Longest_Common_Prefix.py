#   def longestCommonPrefix(self, strs: list[str]) -> str:
#         prifix = strs[0]
#         for word in strs[1:]: # 1: evhabe lekhate ses porjonto cholte thakbe
#             while not word.startswith(prifix): # jokhon word r prifix milbe thokon while thambe
#                 prifix = prifix[:-1] # pichon theke ekta kore bad 

#                 if prifix == "":
#                     return ""
#         return prifix