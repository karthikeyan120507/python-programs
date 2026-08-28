class Laptop:
    def __init__(self):
        print("constuctor is calling")
    windows_version=11
    def performance(self):
        print("Good")
    def storage(self):
        print("High")
hp=Laptop()
hp.windows_version=12
print(hp.windows_version)
hp.performance()
hp.storage()
dell=Laptop()
dell.performance()
dell.storage()
