def find_longest_word(document:str, longest_word=""):
    if document == 0:
        return longest_word
    l =  document.split(" ",1)
    first_word = l[0]
    if len(l) == 1:
        return first_word if len(first_word) > len(longest_word) else longest_word
    rest_of_string = l[1]
    if len(first_word) > len(longest_word):
        longest_word = find_longest_word(rest_of_string,first_word)
    else:
        longest_word = find_longest_word(rest_of_string,longest_word)
    return longest_word
