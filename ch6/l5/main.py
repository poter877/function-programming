import copy


def css_styles(initial_styles):
    s = copy.deepcopy(initial_styles)

    def f(selector, property, value):
        if selector in s:
            s[selector][property] = value
        else:
            s[selector] = {}
            s[selector][property] = value
        return s

    return f
