def new_collection(initial_docs):
    d = initial_docs.copy()

    def f(s: str):
        d.append(s)
        return d

    return f
