def longest_common_prefix(strs):

    if len(strs) ==1:
        return strs[0]

    for i , char in enumerate( strs[0]):
        if all(i<len(x) and x[i]==char for x in strs[1:]):
           pass 
        else:
            return strs[0][:i]

    return strs[0]


print(longest_common_prefix(['hi', 'hiii']))

