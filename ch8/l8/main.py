def replacer(old, new):
    def replace(f):
        def wrapper(text: str):
            return f(text.replace(old, new))

        return wrapper

    return replace


# ?
# ?
# ?
# ?
@replacer("&", "&amp;")
@replacer("<", "&lt;")
@replacer(">", "&gt;")
@replacer('"', "&quot;")
@replacer("'", "&#x27;")
def tag_pre(text):
    return f"<pre>{text}</pre>"
