def new_resizer(max_width, max_height):
    def f(min_width=0, min_height=0):
        if min_width > max_width or min_height > max_height:
            raise Exception("minimum size cannot exceed maximum size")

        def d(width, height):
            if width >= max_width:
                width = max_width
            elif width <= min_width:
                width = min_width
            if height >= max_height:
                height = max_height
            elif height <= min_height:
                height = min_height
            return width, height

        return d

    return f
