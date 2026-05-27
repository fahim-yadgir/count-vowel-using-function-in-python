def count(lst):
    vowel = 'aeoiu'
    count = 0
    for i in lst:
        if i in vowel:
            count +=1
    return count

print(count('fahimyagir'))