def lines_with_sequence(char):
    def with_char(length):
        sequence = char * length

        def with_length(doc):
            d = doc.split("\n")
            count = 0
            for i in d:
                if sequence in i:
                    count += 1
            return count

        return with_length

    return with_char
