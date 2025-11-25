def args_logger(*args, **kwargs):
    for i in range(len(args)):
        print(f"{i}. {args[i]}")
    for i in kwargs:
        print(f"* {i}:{kwargs[i]}")
