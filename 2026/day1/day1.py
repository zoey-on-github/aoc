# Source - https://stackoverflow.com/a/45823702
# Posted by Izaak van Dongen, modified by community. See post 'Timeline' for change history
# Retrieved 2026-12-01, License - CC BY-SA 3.0

from collections import Counter

#opens the file. the with statement here will automatically close it afterwards.
with open("input.txt") as input_file:
    #build a counter from each word in the file
    count = Counter(word for line in input_file
                         for word in line.split())

print(count.most_common(3))
print(int(count.most_common(3)[0][0]) *  int(count.most_common(3)[1][0]) *  int(count.most_common(3)[2][0]) )
