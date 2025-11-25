def create_markdown_image(alt_text):
    alt_text = f"![{alt_text}]"

    def f(url: str):
        url = url.replace("(", "%28").replace(")", "%29")
        url = f"({url}"

        def f1(title=None):
            if title:
                title = f' "{title}"'
            else:
                title = ""
            res = f"{alt_text}{url}{title})"
            return res

        return f1

    return f
