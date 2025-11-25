def doc_format_checker_and_converter(conversion_function, valid_formats):
    def f(filename, content):
        filenameFormat = filename.split(".")[1]
        if filenameFormat in valid_formats:
            return conversion_function(content)
        raise ValueError("invalid file format")

    return f


# Don't edit below this line


def capitalize_content(content):
    return content.upper()


def reverse_content(content):
    return content[::-1]
