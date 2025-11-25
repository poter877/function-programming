def configure_plugin_decorator(func):
    def f(*args):
        a = dict(args)
        return func(**a)

    return f
