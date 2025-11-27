def summarize_string(input_str):
    obj = {}
    string = ''
    for ch in input_str:
        if ch in obj:
            obj[ch] += 1
        else:
            obj[ch] = 1

    for key in obj.keys():
        print(key, obj[key])
        string += key + str(obj[key]) + '/'

    return string.rstrip('/')


input_str = "acccdeee"

print(summarize_string(input_str))
