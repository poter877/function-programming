def zipmap(keys, values):
    if len(keys) == 0 or len(values) == 0:
        return {}
    a = zipmap(keys=keys[1:],values=values[1:])
    a[keys[0]] = values[0]
    return a 
