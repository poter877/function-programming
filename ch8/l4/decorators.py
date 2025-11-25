def markdown_to_text_decorator(func):
    def wrapper(*args, **kwargs):
        res = []
        for i in list(args):
            res.append(convert_md_to_txt(i))
        d = kwargs.items()
        d = {k: convert_md_to_txt(v) for k, v in kwargs.items()}
        return func(*res, **d)

    return wrapper


# don't touch below this line


def convert_md_to_txt(doc):
    lines = doc.split("\n")
    for i in range(len(lines)):
        line = lines[i]
        lines[i] = line.lstrip("# ")
    return "\n".join(lines)
