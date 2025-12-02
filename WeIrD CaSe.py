'''Write a function that accepts a string, and returns the same string with all even indexed characters in each word upper cased, and all odd indexed characters in 
each word lower cased. The indexing just explained is zero based, so the zero-ith index is even, therefore that character should be upper cased and you need to start 
over for each word.

The passed in string will only consist of alphabetical characters and spaces(' '). Spaces will only be present if there are multiple words. Words will be separated by 
a single space(' ').'''

def to_weird_case(words):
    list_of_words = words.split(' ')
    output = ""
    for i in range(len(list_of_words)):
        for j in range(len(list_of_words[i])):
            output += list_of_words[i][j].upper() if j%2==0 else list_of_words[i][j].lower()
        output += " "
    output = output.strip()
    return output

print(to_weird_case("this is weird"))