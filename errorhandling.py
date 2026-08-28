try:
    dict={"berry":1,"cherry":2}
    print(dict["berry"])
except KeyError:
    print("Error:the key is doesn't exist")
finally:
    print("it is a finally block")